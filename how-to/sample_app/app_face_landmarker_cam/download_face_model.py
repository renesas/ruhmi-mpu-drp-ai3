import subprocess
import onnx

url = "https://github.com/renesas-rz/rzv_drp-ai_tvm/releases/download/Release-2025-12-26/face_landmark_192.onnx"
org_model_path = "./face_landmark_192.onnx"

subprocess.run(
    ["wget", "-O", org_model_path, url],
    check=True,
)

output_path = org_model_path.replace(".onnx","_cut.onnx") # Set output onnx file name
input_names = ['input']
output_names = ["/Sigmoid_output_0",
                "/backbone2a/backbone2a.6/Conv_output_0"]
onnx.utils.extract_model(org_model_path, output_path, input_names, output_names)