# Pose Estimation: YOLOX Pose

## Build the application

1. Please refer to [Application Example for RZ/V2H and RZ/V2N](./../../../apps/README.md#how-to-build-the-application).  An example of command execution is shown below.

   ```bash
   cd $REPO_ROOT/how-to/sample_app/app_yolox_pose_cam/src
   cp $REPO_ROOT/how-to/sample_app/app_deeplabv3_cam/src/CMakeLists.txt CMakeLists.txt
   mkdir build
   cd build
   
   cmake -DCMAKE_TOOLCHAIN_FILE=$REPO_ROOT/apps/toolchain/runtime.cmake -DAPP_NAME=app_yolox_pose_cam ..
   #sed -i -e 's/INPUT_CAM_TYPE 0/INPUT_CAM_TYPE 1/g' ../define.h # Not executed when using a USB camera.
   make -j$(nproc)
   ```

2. The `app_yolox_pose_cam` application binary is generated.

## AI models

This sample only uses [yolox_pose](https://github.com/open-mmlab/mmpose/tree/main/projects/yolox_pose).

The following commands can be applied for both MIPI and USB cameras.  

```bash
cd ${REPO_ROOT}/tutorials
git checkout compile_onnx_model_quant.py
cp compile_onnx_model_quant.py compile_yolox-pose.py
sed -i -e 's/256/640/g' compile_yolox-pose.py
sed -i -e 's/ 224/ 640/g' compile_yolox-pose.py
sed -i -e 's/FORMAT.BGR/FORMAT.YUYV_422/g' compile_yolox-pose.py
sed -i -e 's/480, 640, 3/640, 640, 2/g'  compile_yolox-pose.py # for USB camera setting
#sed -i -e 's/480, 640, 3/1920, 1920, 2/g' compile_yolox-pose.py # for MIPI setting
```

### Run compile_yolox-pose.py

```bash
python3 compile_yolox-pose.py \
$TRANSLATOR/../onnx_models/yolox-pose_s_sample.onnx \
 -o yolox_pose_cam \
 -t $SDK \
 -d $TRANSLATOR \
 -c $QUANTIZER \
 -s 1,3,640,640 \
 --norm_mean "[0.0,0.0,0.0]" --norm_std "[0.003922,0.003922,0.003922]" \
 --images $TRANSLATOR/../GettingStarted/how-to/pose_estimation/mmpose_yolox-pose/calib_sample_pose/
```

## Setup the Execution Environment  

### 1. Copy and archive files

```bash
cd $REPO_ROOT/../
mkdir sample_yolox_pose_cam
cp $REPO_ROOT/how-to/sample_app/app_yolox_pose_cam/src/build/app_yolox_pose_cam sample_yolox_pose_cam/
cp -r $REPO_ROOT/tutorials/yolox_pose_cam sample_yolox_pose_cam/
tar cvfz sample_yolox_pose.tar.gz sample_yolox_pose_cam/
```

## Run the application

### 1. Connecting Camera and Display

- Camera:
  - Use a MIPI camera:
    - Please refer to the [e-con Systems product page](https://www.e-consystems.com/renesas/sony-starvis-imx462-ultra-low-light-camera-for-renesas-rz-v2h.asp) for information on obtaining e-CAM22_CURZH
    - Please connect e-con Systems e-CAM22_CURZH to the MIPI connector (CN7) on the EVK board  
    <img src=../../img/connect_e-cam22_curzh_to_rzv2h_evk.png width=700>
  - Use a USB camera:
    - Please connect USB camera as shown below on the EVK board
      <table>
        <tr>
          <th>RZ/V2H EVK</th>
          <th>RZ/V2N EVK</th>
        </tr>
        <tr>
          <td><img src=../../img/hw_conf_v2h.png width=600></td>
          <td><img src=../../img/hw_conf_v2n.png width=600></td>
        </tr>
      </table>
- Display: Please connect to the HDMI port on the EVK board

### 2. **(On RZ/V Board)** Copy and Try it

For example, as follows.
  ```sh
  scp <yourhost>:sample_yolox_pose.tar.gz .
  tar xvfz sample_yolox_pose.tar.gz
  cd sample_yolox_pose_cam/
  #su
  #/root/gstreamer_cam_test_CAM0_CN7.sh 1920x1080 # Execute only when using MIPI camera
  chmod +x ./app_yolox_pose_cam
  ./app_yolox_pose_cam
  exit  # After terminating the application.
  ```

  > **Note1:** For RZ/V2H and RZ/V2N AI SDK v6.00 and later, you need to switch to the root user with the `su` command when running an application.  
  This is because when you run an application from a weston-terminal, you are switched to the "weston" user, which does not have permission to run the `/dev/xxx` device used in the application.
  
  > **Note2:** The chmod +x <filename> command is necessary if the *.tar.gz file or the application file does not have execution permission.

### 3. Following window shows up on HDMI screen

<img src=./img/application_result_on_hdmi_yolox_pose.jpg width=480>

On application window, following information is displayed.

- Camera capture
- Object Detection result (Bounding boxes, class name and score.)  
- Processing times
  - Total AI Time: Processing time taken for AI inference and its pre/post-processes. \[msec\]
  - Inference: Processing time taken for AI inference. \[msec\]
  - PreProcess: Processing time taken for AI pre-processes. \[msec\]
  - PostProcess: Processing time taken for AI post-processes. \[msec\]

### 4. How Terminate Application

To terminate the application, press `Super(Window) + Tab` keys to display the Linux console terminal of RZ/V2H or RZ/V2N Evaluation Board Kit and press `Enter` key on there.

### 5. Logs

The `<timestamp>_app_yolox_pose_cam.log` file is to be generated under the `logs` folder and is to be recorded the text logs of AI inference results and AI processing time and rate.

```txt
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] ************************************************
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   RZ/V2H DRP-AI Sample Application
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   Model : mmpose Detection YOLOX Pose | yolox_pose_cam
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   Input : XXXX Camera
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] ************************************************
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] [START] Start DRP-AI inference...
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] Inference ----------- No. 1
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]  Bounding Box Number : 1
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]  Bounding Box        : (X, Y, W, H) = (118, 223, 175, 420)
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 0: (162, 228): 72.2%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 1: (166, 225): 71.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 2: (158, 224): 72.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 3: (171, 228): 59.5%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 4: (149, 226): 71.5%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ...
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 14: (134, 368): 73.4%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 15: (155, 418): 72.5%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 16: (128, 416): 72.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]  Bounding Box Number : 5
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]  Bounding Box        : (X, Y, W, H) = (377, 208, 427, 434)
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 0: (405, 226): 72.6%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 1: (409, 222): 72.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 2: (402, 221): 72.6%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 3: (417, 226): 71.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 4: (397, 222): 62.3%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ...
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 14: (387, 373): 71.7%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 15: (421, 425): 72.8%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]   ID 16: (384, 423): 70.2%
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info]  Bounding Box Count  : 2
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] Total AI Time  : xx.x [ms]
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] PreProcess     : xx.x [ms]
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] Inference      : xx.x [ms]
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] PostProcess: x.x [ms]
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] [START] Start DRP-AI Inference...
[XXXX-XX-XX XX:XX:XX.XXX] [logger] [info] Inference ----------- No. 2
```
