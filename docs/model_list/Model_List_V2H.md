# Model list for RZ/V2H

---

Below is a list of AI models that Renesas has verified for conversion with the RUHMI and actual operation on an evaluation board.

**[NOTE]** This benchmark shows the results when only AI inference is running. When system operations such as camera input and display output are performed simultaneously, they may affect the inference time.   

## **Representative models**

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Task | Params<br>(M) |
|:--|--:|--:|--:|:--|--:|
|[YOLOv5s](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|73.2|13.7|Object Detection|7.3|
|[YOLOv5m](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|38.6|25.9|Object Detection|21.4|
|[YOLOv8n](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|87.2|11.5|Object Detection|3.1|
|[YOLOv8s](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|58.1|17.2|Object Detection|11.2|
|[YOLOv8m](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|28.4|35.2|Object Detection|25.9|
|[YOLO11n](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|78.7|12.7|Object Detection|2.6|
|[YOLO11s](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|50.9|19.7|Object Detection|9.4|
|[YOLO11m](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|25.2|39.7|Object Detection|20.1|
|[YOLO26n](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|71.8|13.9|Object Detection|2.4|
|[YOLO26s](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|46.4|21.5|Object Detection|9.5|
|[YOLO26m](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|24.0|41.7|Object Detection|20.4|
|[YOLOX_s](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|67.5|14.8|Object Detection|9.0|
|[YOLOX_m](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|32.1|31.2|Object Detection|25.3|
|[MobileNetV2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|833.3|1.2|Classification|3.5|
|[ResNet50-v1](./how_to_convert/How_to_download_ONNX_models.md)|224,224|242.1|4.1|Classification|25.6|
|[HRNet](./how_to_convert/How_to_convert_hrnet_onnx_model.md)|256,192|131.8|7.6|Pose Estimation|28.5|
|[YOLOv8n-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|85.2|11.7|Multi Person Pose Estimation|3.3|
|[YOLOv8s-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|56.0|17.9|Multi Person Pose Estimation|11.6|
|[YOLOv8m-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|27.7|36.0|Multi Person Pose Estimation|26.4|
|[YOLOv8n-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|71.7|14.0|Instance Segmentation|3.4|
|[YOLOv8s-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|47.1|21.2|Instance Segmentation|11.8|
|[YOLOv8m-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|23.2|43.1|Instance Segmentation|27.3|
|[face_landmark](./how_to_convert/How_to_download_ONNX_models.md)|192,192|625.0|1.6|Face Landmark Detection|0.6|
|[hand_landmark](./how_to_convert/How_to_download_ONNX_models.md)|256,256|369.0|2.7|Hand Landmark Detection|2.0|
|[MiDaS v2.1 Small](./how_to_convert/How_to_convert_MiDaS_onnx_models.md)|256,256|125.2|8.0|Depth Estimation|16.6|

---
## **List of models for each task**

Please click on a task name to view its performance

<details><summary><u>Object Detection</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[EdgeYOLO_Tiny](./how_to_convert/How_to_convert_edgeyolo_models_onnx.md)|640,640|45.4|22.0|5.5|
|[EdgeYOLO_S](./how_to_convert/How_to_convert_edgeyolo_models_onnx.md)|640,640|36.1|27.7|9.3|
|[EdgeYOLO_M](./how_to_convert/How_to_convert_edgeyolo_models_onnx.md)|640,640|29.1|34.4|17.8|
|[YOLOv2](./how_to_convert/How_to_download_ONNX_models.md)|416,416|72.3|13.8|51.0|
|[YOLOv3](./how_to_convert/How_to_convert_yolov3_onnx_model.md)|416,416|40.5|24.7|61.9|
|[YOLOv5s](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|73.2|13.7|7.3|
|[YOLOv5m](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|38.6|25.9|21.4|
|[YOLOv5l](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|25.7|38.9|47.0|
|[YOLOv5x](./how_to_convert/How_to_convert_yolov5_onnx_models.md)|640,640|13.6|73.4|87.7|
|[YOLOv6n](./how_to_convert/How_to_convert_yolov6_onnx_models.md)|640,640|120.8|8.3|4.7|
|[YOLOv6s](./how_to_convert/How_to_convert_yolov6_onnx_models.md)|640,640|70.5|14.2|18.5|
|[YOLOv6m](./how_to_convert/How_to_convert_yolov6_onnx_models.md)|640,640|32.5|30.8|34.9|
|[YOLOv6l](./how_to_convert/How_to_convert_yolov6_onnx_models.md)|640,640|23.1|43.4|59.6|
|[YOLOv7](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|23.4|42.8|36.9|
|[YOLOv7-w6](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|26.8|37.3|70.4|
|[YOLOv7x](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|15.3|65.3|71.3|
|[YOLOv7-e6](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|17.3|57.8|97.2|
|[YOLOv7-d6](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|14.1|70.9|133.8|
|[YOLOv7-e6e](./how_to_convert/How_to_convert_yolov7_onnx_models.md)|640,640|11.3|88.6|151.7|
|[YOLOv8n](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|87.2|11.5|3.1|
|[YOLOv8s](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|58.1|17.2|11.2|
|[YOLOv8m](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|28.4|35.2|25.9|
|[YOLOv8l](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|19.2|52.1|43.7|
|[YOLOv8x](./how_to_convert/How_to_convert_yolov8_onnx_models.md)|640,640|12.7|79.0|68.2|
|[YOLOv9-t](./how_to_convert/How_to_convert_yolov9_onnx_models.md)|640,640|73.0|13.7|2.0|
|[YOLOv9-s](./how_to_convert/How_to_convert_yolov9_onnx_models.md)|640,640|51.3|19.5|7.1|
|[YOLOv9-m](./how_to_convert/How_to_convert_yolov9_onnx_models.md)|640,640|24.2|41.4|20.0|
|[YOLOv10n](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|79.0|12.7|2.3|
|[YOLOv10s](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|52.3|19.1|7.2|
|[YOLOv10m](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|27.8|36.0|15.4|
|[YOLOv10b](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|23.0|43.4|19.1|
|[YOLOv10l](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|19.5|51.3|24.4|
|[YOLOv10x](./how_to_convert/How_to_convert_yolov10_onnx_models.md)|640,640|12.6|79.1|29.5|
|[YOLO11n](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|78.7|12.7|2.6|
|[YOLO11s](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|50.9|19.7|9.4|
|[YOLO11m](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|25.2|39.7|20.1|
|[YOLO11l](./how_to_convert/How_to_convert_yolov11_onnx_models.md)|640,640|20.2|49.5|25.3|
|[YOLO26n](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|71.8|13.9|2.4|
|[YOLO26s](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|46.4|21.5|9.5|
|[YOLO26m](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|24.0|41.7|20.4|
|[YOLO26l](./how_to_convert/How_to_convert_yolo26_o2m_onnx_models.md)|640,640|19.5|51.2|24.8|
|[YOLOX_s](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|67.5|14.8|9.0|
|[YOLOX_m](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|32.1|31.2|25.3|
|[YOLOX_l](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|22.3|44.8|54.2|
|[YOLOX_x](./how_to_convert/How_to_convert_yolox_onnx_models.md)|640,640|12.0|83.2|99.0|

</details>

<details><summary><u>Classification</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[DenseNet9](./how_to_convert/How_to_download_ONNX_models.md)|224,224|157.0|6.4|8.2|
|[MobileNetV2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|833.3|1.2|3.5|
|[ResNet18-v1](./how_to_convert/How_to_download_ONNX_models.md)|224,224|444.4|2.3|11.7|
|[ResNet34-v1](./how_to_convert/How_to_download_ONNX_models.md)|224,224|276.2|3.6|21.8|
|[ResNet50-v1](./how_to_convert/How_to_download_ONNX_models.md)|224,224|242.1|4.1|25.6|
|[ResNet101-v1](./how_to_convert/How_to_download_ONNX_models.md)|224,224|153.6|6.5|44.7|
|[ResNet18-v2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|409.8|2.4|11.7|
|[ResNet34-v2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|261.8|3.8|21.8|
|[ResNet50-v2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|159.7|6.3|25.6|
|[ResNet101-v2](./how_to_convert/How_to_download_ONNX_models.md)|224,224|99.1|10.1|44.6|
|[SqueezeNet1.1-7](./how_to_convert/How_to_download_ONNX_models.md)|224,224|729.9|1.4|1.2|
|[DenseNet-121](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|189.8|5.3|8.0|
|[DenseNet-161](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|47.7|21.0|28.7|
|[GoogleNet](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|384.6|2.6|6.6|
|[MnasNet0_5](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|1041.7|1.0|2.2|
|[ResNeXt-50-32x4d](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|85.3|11.7|25.0|
|[SqueezeNet1_1](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|729.9|1.4|1.2|

</details>

<details><summary><u>Pose Estimation</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[HRNet](./how_to_convert/How_to_convert_hrnet_onnx_model.md)|256,192|131.8|7.6|28.5|

</details>

<details><summary><u>Multi Person Pose Estimation</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[YOLOv8n-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|85.2|11.7|3.3|
|[YOLOv8s-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|56.0|17.9|11.6|
|[YOLOv8m-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|27.7|36.0|26.4|
|[YOLOv8l-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|22.2|45.1|33.3|
|[YOLOv8x-pose](./how_to_convert/How_to_convert_yolov8pose_onnx_models.md)|640,640|14.7|68.2|52.0|
|[Yolo11n-Pose](./how_to_convert/How_to_convert_yolo11pose_onnx_models.md)|640,640|75.5|13.2|2.9|
|[Yolo11s-Pose](./how_to_convert/How_to_convert_yolo11pose_onnx_models.md)|640,640|49.0|20.4|9.9|
|[Yolo11m-Pose](./how_to_convert/How_to_convert_yolo11pose_onnx_models.md)|640,640|24.5|40.9|20.9|
|[Yolo11l-Pose](./how_to_convert/How_to_convert_yolo11pose_onnx_models.md)|640,640|19.7|50.8|26.1|
|[YoloX_s-Pose](./how_to_convert/Translator_models.md)|640,640|59.0|17.0|10.8|

</details>

<details><summary><u>Instance Segmentation</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[YOLOv8n-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|71.7|14.0|3.4|
|[YOLOv8s-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|47.1|21.2|11.8|
|[YOLOv8m-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|23.2|43.1|27.3|
|[YOLOv8l-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|16.1|62.2|46.0|
|[YOLOv8x-seg](./how_to_convert/How_to_convert_yolov8-seg_onnx_models.md)|640,640|10.7|93.9|71.8|

</details>

<details><summary><u>Semantic Segmentation</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[UNET-mobilenetV2](./how_to_convert/How_to_convert_UNET_onnx_models.md)|256,256|133.0|7.5|6.6|
|[DeepLabv3-resnet50](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|57.6|17.4|42.0|
|[DeepLabv3-resnet101](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|46.1|21.7|61.0|
|[FCN_resnet101](./how_to_convert/How_to_convert_torchvision_models.md)|224,224|52.5|19.1|54.3|

</details>

<details><summary><u>Face Landmark Detection</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[face_landmark](./how_to_convert/How_to_download_ONNX_models.md)|192,192|625.0|1.6|0.6|

</details>

<details><summary><u>Face Recognition</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[InceptionResnetV1_vggface2](./how_to_convert/How_to_convert_facenet_pytorch_onnx_models.md)|160,160|229.9|4.3|23.5|

</details>

<details><summary><u>Hand Landmark Detection</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[hand_landmark](./how_to_convert/How_to_download_ONNX_models.md)|256,256|369.0|2.7|2.0|

</details>

<details><summary><u>Depth Estimation</u></summary>

| AI model | Input Shape | Inferences/s | Inference time<br>(ms) | Params<br>(M) |
|:--|--:|--:|--:|--:|
|[MiDaS v2.1 Small](./how_to_convert/How_to_convert_MiDaS_onnx_models.md)|256,256|125.2|8.0|16.6|

</details>

:information_source:　The evaluation of this model list was performed by extending the DRP-AI memory area.
Please refer to the [guide](./how_to_expand_drpai_memory.md) for instructions on how to extend the DRP-AI memory area.
