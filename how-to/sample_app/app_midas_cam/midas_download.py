
# Reference URL:
# https://pytorch.org/hub/intelisl_midas_v2/

import torch
import onnx
from onnxsim import simplify

# donwload model from torch hub
model_type = "MiDaS_small"  # MiDaS v2.1 - Small  
midas = torch.hub.load("intel-isl/MiDaS", model_type)
device =torch.device("cpu")
midas.to(device)
midas.eval()

# Define dummy input shape
ICH=3
DIN_H=256
DIN_W=256
tsr_din = torch.ones(1, ICH, DIN_H, DIN_W)

# Export to onnx model
model_name = "./midas_small_256x256.onnx"
torch.onnx.export(midas, tsr_din, model_name, input_names=["input"])

# Remove unnecessary nodes & Simplify the model.
model_simple =  "./midas_small_256x256_simple.onnx"
input_names = ['input']
output_names = ['/output_conv/output_conv.5/Relu_output_0']
onnx.utils.extract_model(model_name, model_simple, input_names, output_names)
model_onnx= onnx.load(model_simple)
model_simp, check = simplify(model_onnx)
onnx.save(model_simp, model_simple)
