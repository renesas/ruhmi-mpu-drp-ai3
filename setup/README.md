# Installation

## Requirements

Requirements are listed below.

- OS : Ubuntu 22.04  
- Python : 3.10
- Common Packages : git, wget, unzip
- Additional Packages for Docker installation : docker
- Evaluation Board:  RZ/V2H EVK or RZ/V2N EVK
- Related Software Version:
  - DRP-AI Translator
    - RZ/V2H or RZ/V2N
      - [DRP-AI_Translator_i8 v1.11 or later](https://www.renesas.com/software-tool/drp-ai-translator-i8)
      - DRP-AI_Translator_i8-v1.11-Linux-x86_64-Install
  - SDK (use one of the following)
    - AI SDK
      - RZ/V2H
        - [RZ/V2H AI SDK v8.00](https://www.renesas.com/software-tool/rzv2h-ai-software-development-kit)
        - RTK0EF0180F08000SJ.zip
      - RZ/V2N
        - [RZ/V2N AI SDK v8.00](https://www.renesas.com/software-tool/rzv2n-ai-software-development-kit)
        - RTK0EF0189F08000SJ.zip
    - [RZ MPU Verified Linux Package v5.0.1](https://www.renesas.com/software-tool/rz-mpu-verified-linux-package-612-cip) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver)
    - [RZ Linux BSP Plus for Kernel 6.12](https://renesas-rz.github.io/rz_linux_bsp_plus/) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver)

You can install RUHMI MPU DRP-AI3 either [directly on your host system](#installing-ruhmi-mpu-drp-ai3) or [using Docker](#installing-ruhmi-mpu-drp-ai3-with-docker).

## Installing RUHMI MPU DRP-AI3

This section describes how to install RUHMI MPU DRP-AI3 directly on your host system without using Docker.

### 1. Preparation

Before installing RUHMI MPU DRP-AI3, please follow the instructions below to install the software listed in [Requirements](#requirements).

#### Install Required Packages

```bash
# Update package list and install required packages
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-pip unzip
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y software-properties-common
sudo apt install -y ca-certificates gpg wget lsb-release
sudo add-apt-repository ppa:ubuntu-toolchain-r/test

# Add Kitware repository for CMake
wget -O - https://apt.kitware.com/keys/kitware-archive-latest.asc | sudo gpg --dearmor > /tmp/kitware-archive-keyring.gpg
sudo cp /tmp/kitware-archive-keyring.gpg /usr/share/keyrings/kitware-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/kitware-archive-keyring.gpg] https://apt.kitware.com/ubuntu/ jammy main" | sudo tee /etc/apt/sources.list.d/kitware.list

# Update package list again and install development tools
sudo DEBIAN_FRONTEND=noninteractive apt-get update --fix-missing
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y build-essential 'cmake-data=3.28.1-*' 'cmake=3.28.1-*'
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y libgl1 libjpeg-dev
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y git vim file g++-13 gcc-13

# Set Python alternatives
sudo update-alternatives --install /usr/bin/python python /usr/bin/python3 1
sudo update-alternatives --config python
```

#### Install DRP-AI Translator

Install the DRP-AI Translator that you have downloaded from the Renesas website:

```bash
# Set product type (V2H: RZ/V2H, V2N: RZ/V2N)
export PRODUCT=V2H  # Use V2N for RZ/V2N

# Install DRP-AI Translator
# $path_to_translator_file: Directory that contains the DRP-AI Translator installer
chmod +x $path_to_translator_file/DRP-AI_Translator_i8-*-Install
cd /opt
sudo $path_to_translator_file/DRP-AI_Translator_i8-*-Install
sudo chown -R $(id -u):$(id -g) /opt/DRP-AI_Translator_i8
```

#### Install SDK for RZ/V

1. Prepare the SDK toolchain installer (`*toolchain*.sh`) for your board using one of the following:
   - AI SDK: The toolchain installer is included in the downloaded AI SDK package (ZIP file).
     - RZ/V2H: [RZ/V2H AI SDK v8.00](https://www.renesas.com/software-tool/rzv2h-ai-software-development-kit)
     - RZ/V2N: [RZ/V2N AI SDK v8.00](https://www.renesas.com/software-tool/rzv2n-ai-software-development-kit)
   - [RZ MPU Verified Linux Package v5.0.1](https://www.renesas.com/software-tool/rz-mpu-verified-linux-package-612-cip) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver): Build the SDK according to the Start-up Guide included in the package.
   - [RZ Linux BSP Plus for Kernel 6.12](https://renesas-rz.github.io/rz_linux_bsp_plus/) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver): Build the SDK according to [How To Build Linux BSP Plus](https://renesas-rz.github.io/rz_linux_bsp_plus/RZV/how_to_build_linux_bsp_plus/).

   > **Note:** When you build the SDK for RZ MPU Verified Linux Package v5.0.1 or RZ Linux BSP Plus, add the following line to `conf/local.conf` in your Yocto build directory before building the SDK. By default, the SDK does not include the static library packages (`*-staticdev`), and without them CMake fails at `find_package(OpenCV)` when building the sample applications. This setting is not required for AI SDK.
   >
   > ```
   > SDKIMAGE_FEATURES:append = " staticdev-pkgs"
   > ```

2. Install the SDK:

```bash
# Move to the directory that contains the toolchain installer prepared in step 1
# $path_to_toolchain_installer_dir: Directory that contains the SDK (toolchain) installer
cd $path_to_toolchain_installer_dir
TOOLCHAIN_SCRIPT=$(find ./ -name "*toolchain*.sh" | head -n 1)

chmod +x ${TOOLCHAIN_SCRIPT}

# Install SDK
sudo ${TOOLCHAIN_SCRIPT}
```

### 2. Clone the Repository

```bash
# Set REPO_ROOT directory
export REPO_ROOT=${HOME}/ruhmi-mpu-drp-ai3

# Clone the repository
git clone https://github.com/renesas/ruhmi-mpu-drp-ai3 ${REPO_ROOT}
```

### 3. Set Environment Variables

```bash
# Set SDK path
echo 'export SDK="'$(find /opt/ -name "sysroots" -prune 2>/dev/null)/../'"' >> ~/.bashrc

# Set DRP-AI Translator paths
echo 'export TRANSLATOR="/opt/DRP-AI_Translator_i8/translator/"' >> ~/.bashrc

# Set QUANTIZER for RZ/V2H or RZ/V2N only
echo 'export PYTHONPATH="/opt/DRP-AI_Translator_i8/drpAI_Quantizer/"' >> ~/.bashrc
echo 'export QUANTIZER="/opt/DRP-AI_Translator_i8/drpAI_Quantizer/"' >> ~/.bashrc
echo 'export PRODUCT="V2H"' >> ~/.bashrc  # Use "V2N" for RZ/V2N
echo 'export REPO_ROOT="${HOME}/ruhmi-mpu-drp-ai3"' >> ~/.bashrc

# Apply changes to current shell
source ~/.bashrc
```

### 4. Setup RUHMI MPU DRP-AI3 Environment

```bash
# Clone additional dependencies
git clone https://github.com/gabime/spdlog.git ${REPO_ROOT}/3rdparty/spdlog

```

### 5. Verify Installation

After completing the installation steps, you can verify the installation by running the sample applications provided in the tutorials directory: [tutorials/README.md](../tutorials/README.md).

## Installing RUHMI MPU DRP-AI3 with Docker
### 1. Preparation for Docker

Before installing RUHMI RUHMI MPU DRP-AI3 with Docker, please ensure you have Docker installed and running on your Ubuntu 22.04 system.

```sh
# Install required packages if not already installed
sudo apt update
sudo apt install -y wget unzip
```

### 2. Prepare Required Files

Before proceeding, ensure you have the following files in your working directory:

1. DRP-AI Translator installer (appropriate version for your board)
   - For RZ/V2H or RZ/V2N: Download from [DRP-AI Translator i8 page](https://www.renesas.com/software-tool/drp-ai-translator-i8)
2. SDK toolchain installer (`*toolchain*.sh`, appropriate version for your board). Use one of the following:
   - AI SDK: The toolchain installer is included in the downloaded AI SDK package (ZIP file).
     - For RZ/V2H: Download from [RZ/V2H AI SDK page](https://www.renesas.com/software-tool/rzv2h-ai-software-development-kit)
     - For RZ/V2N: Download from [RZ/V2N AI SDK page](https://www.renesas.com/software-tool/rzv2n-ai-software-development-kit)
   - RZ MPU Verified Linux Package v5.0.1 with DRP-AI Driver: Build the SDK according to the Start-up Guide included in the package, which is available from [RZ MPU Verified Linux Package page](https://www.renesas.com/software-tool/rz-mpu-verified-linux-package-612-cip)
   - RZ Linux BSP Plus for Kernel 6.12 with DRP-AI Driver: Build the SDK according to [How To Build Linux BSP Plus](https://renesas-rz.github.io/rz_linux_bsp_plus/RZV/how_to_build_linux_bsp_plus/) on [RZ Linux BSP Plus site](https://renesas-rz.github.io/rz_linux_bsp_plus/)

   > **Note:** When you build the SDK for RZ MPU Verified Linux Package v5.0.1 or RZ Linux BSP Plus, add the following line to `conf/local.conf` in your Yocto build directory before building the SDK. By default, the SDK does not include the static library packages (`*-staticdev`), and without them CMake fails at `find_package(OpenCV)` when building the sample applications. This setting is not required for AI SDK.
   >
   > ```
   > SDKIMAGE_FEATURES:append = " staticdev-pkgs"
   > ```

3. Dockerfile for your board

You can download the Dockerfile from the official repository:

```sh
# Download Dockerfile
wget https://raw.githubusercontent.com/renesas/ruhmi-mpu-drp-ai3/main/Dockerfile -O Dockerfile
```

### 3. Prepare SDK Files

Set the path to the toolchain installer prepared in [2. Prepare Required Files](#2-prepare-required-files).

```sh
# Specify the directory that contains the toolchain installer (*toolchain*.sh)
TOOLCHAIN_DIR="path_to_toolchain_installer_dir"

TOOLCHAIN_SCRIPT=$(find ${TOOLCHAIN_DIR} -type f -name "*toolchain*.sh" | head -n 1)
```

### 4. Prepare Build Directory

To avoid copying unnecessary files during Docker build, create a separate build directory:

```sh
# Create build directory
mkdir -p docker_build

# Determine DRP-AI Translator filename based on product
TRANSLATOR_FILE="DRP-AI_Translator_i8-v1.12-Linux-x86_64-Install"

# Copy only required files to build directory
cp Dockerfile docker_build/
cp ${TRANSLATOR_FILE} docker_build/
cp ${TOOLCHAIN_SCRIPT} docker_build/
```

### 5. Build Docker Image

```sh
cd docker_build
# Required File Check
# The following are examples of files required for V2H.
tree .
.
├── DRP-AI_Translator_i8-v1.12-Linux-x86_64-Install
├── Dockerfile
└── rz-vlp-glibc-x86_64-core-image-weston-cortexa55-rzv2h-evk-toolchain-5.0.11.sh
# Build Docker image
docker build -t ruhmi_mpu_drp_ai3_image_${USER} -f Dockerfile .
```

**Tip:** If you encounter an error like "404 Not Found," try adding the `--no-cache` option with "`docker build`".

### 6. Run Docker Container

```sh
docker run -it --name ruhmi_mpu_drp_ai3_container_${USER} ruhmi_mpu_drp_ai3_image_${USER}
```
