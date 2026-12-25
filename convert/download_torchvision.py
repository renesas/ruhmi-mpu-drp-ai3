import os
import inspect
import argparse
from os.path import join

import torch
import torchvision


class OutputWrapper(torch.nn.Module):
    """Wrapper to make the model output a single plain tensor.

    torchvision segmentation models (DeepLabv3 / FCN) return a dict
    {"out": ..., "aux": ...}. Only "out" is needed for inference, so the
    aux output is dropped. (Sorting the keys and returning all of them would
    put "aux" before "out" and add an unwanted second output to the ONNX.)
    """

    def __init__(self, model):
        super().__init__()
        self.model = model

    def forward(self, inp):
        out = self.model(inp)
        if isinstance(out, dict):
            return out["out"]
        if isinstance(out, (tuple, list)):
            # e.g. (logits, aux_logits) -> keep the main output only
            return out[0]
        return out


def build_model(model_type, model_name):
    """Get a pretrained model from the torchvision zoo."""
    if model_type == "classification":
        kwargs = {}
        if model_name == "googlenet":
            # Do not embed the input normalization inside the model.
            kwargs["transform_input"] = False
        return getattr(torchvision.models, model_name)(weights="DEFAULT", **kwargs)
    if model_type == "segmentation":
        return getattr(torchvision.models.segmentation, model_name)(weights="DEFAULT")
    raise ValueError(f"Unknown model type: {model_type}")


def export_onnx(model, dummy_input, onnx_path, opset):
    """Export to a single .onnx file (no external .data), batch fixed to 1."""
    kwargs = dict(
        opset_version=opset,
        input_names=["input"],
        output_names=["output"],
        do_constant_folding=True,
    )
    # Newer torch (>=2.5) defaults to the dynamo exporter, which can write
    # external .data files. Force the legacy exporter when the option exists.
    if "dynamo" in inspect.signature(torch.onnx.export).parameters:
        kwargs["dynamo"] = False
    with torch.no_grad():
        torch.onnx.export(model, dummy_input, onnx_path, **kwargs)


def simplify_onnx(src, dst):
    import onnx
    from onnxsim import simplify

    simplified, ok = simplify(onnx.load(src))
    if not ok:
        raise RuntimeError("onnxsim could not validate the simplified model")
    onnx.save(simplified, dst)


def check_onnx(model, dummy_input, onnx_path):
    """Compare PyTorch and onnxruntime outputs."""
    import onnxruntime as ort

    with torch.no_grad():
        ref = model(dummy_input).numpy()
    sess = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])
    got = sess.run(None, {sess.get_inputs()[0].name: dummy_input.numpy()})[0]
    diff = abs(ref - got).max()
    print(f"[check] {onnx_path}: output shape={got.shape}, max abs diff={diff:.2e}")


def save_onnx():
    """Main function for downloading torchvision models and saving as ONNX."""
    parser = argparse.ArgumentParser(description="Download torchvision model and save it as ONNX.")
    parser.add_argument("-t", "--model_type", dest="model_type", required=True,
                        help="User specified model type (classification / segmentation)")
    parser.add_argument("-s", "--input_shape", dest="input_shape", required=True,
                        help="User specified input shape, e.g. 1,3,224,224")
    parser.add_argument("-n", "--model_name", dest="model_name", required=True,
                        help="User specified model name")
    parser.add_argument("--opset", type=int, default=13, help="ONNX opset version (default: 13)")
    parser.add_argument("--simplify", action="store_true",
                        help="Run onnxsim and also save <name>_simpl.onnx")
    parser.add_argument("--check", action="store_true",
                        help="Compare PyTorch and onnxruntime outputs")

    args = parser.parse_args()
    model_name = args.model_name
    input_shape = tuple(map(int, args.input_shape.split(",")))

    # Output dir (same layout as before).
    output_dir = join("output", f"{model_name}_torchvision_pytorch")
    os.makedirs(output_dir, exist_ok=True)
    onnx_path = join(output_dir, f"{model_name}.onnx")

    try:
        model = OutputWrapper(build_model(args.model_type, model_name))
        model.eval()

        # Dummy data for tracing.
        dummy_input = torch.randn(*input_shape)

        export_onnx(model, dummy_input, onnx_path, args.opset)
        print(f"{model_name} saved: {onnx_path}")

        final_path = onnx_path
        if args.simplify:
            final_path = join(output_dir, f"{model_name}_simpl.onnx")
            simplify_onnx(onnx_path, final_path)
            print(f"{model_name} simplified: {final_path}")

        if args.check:
            check_onnx(model, dummy_input, final_path)

    except Exception as e:
        print(f"Failed to save model: {e}")
        return


if __name__ == "__main__":
    save_onnx()
