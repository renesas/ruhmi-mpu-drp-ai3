# System Stabilization Guide for VLP or BSP Plus

## Index
 1. [Overview](#1-overview)<br>
 2. [How to lower the DRP-AI frequency](#2-how-to-lower-the-drp-ai-frequency)<br>
 2.1 [Relationship between the Run() argument and the DRP-AI frequency](#21-relationship-between-the-run-argument-and-the-drp-ai-frequency)<br>
 2.2 [Example implementation in a sample program using the RUHMI API](#22-example-implementation-in-a-sample-program-using-the-ruhmi-api)<br>
 3. [Impact on AI inference time](#3-impact-on-ai-inference-time)<br>
 4. [Differences between RZ/V2H and RZ/V2N](#4-differences-between-rzv2h-and-rzv2n)<br>


## 1. Overview

- Target Products:
  - [RZ/V2H](https://www.renesas.com/products/rz-v2h)
  - [RZ/V2N](https://www.renesas.com/products/rz-v2n)
- Software Environment:
  - [RZ MPU Verified Linux Package v5.0.1](https://www.renesas.com/software-tool/rz-mpu-verified-linux-package-612-cip) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver)
  - [RZ Linux BSP Plus for Kernel 6.12](https://renesas-rz.github.io/rz_linux_bsp_plus/) with [DRP-AI Driver](https://github.com/renesas-rz/rzv_drp-ai_driver)

If you are using AI SDK, refer to [System Stabilization Guide for AI SDK](../system_stabilization_method/README.md) instead.

This document is intended for AI system developers who aim to improve "system operation" performance, even at the cost of some reduction in AI performance. In this document, "system operation" refers to processing other than AI inference that involves DDR memory access, such as data input and output via external interfaces (for example, MIPI, USB, and Ethernet) and data encoding and decoding.

If "system operation" performance is insufficient while DRP-AI is running, lower the DRP-AI operating frequency as described in [Section 2](#2-how-to-lower-the-drp-ai-frequency). Lowering the DRP-AI frequency reduces the load that DRP-AI processing places on the system, which helps to maintain "system operation" performance.

The impact of DRP-AI execution on "system operation" differs between RZ/V2H and RZ/V2N. For details, refer to [Section 4](#4-differences-between-rzv2h-and-rzv2n).

Support Policy:<br>
- This procedure can be applied to the customer board.
  The application to the customer board should be performed by the customer, after sufficient evaluation in the customer's environment.

## 2. How to lower the DRP-AI frequency
To reduce the DRP-AI frequency, use [the Run() method](../../../docs/Runtime_Wrap.md) described in the Runtime Wrapper documentation of RUHMI (Robust Unified Heterogeneous Model Integration).

### 2.1 Relationship between the Run() argument and the DRP-AI frequency
The relationship between the Run() method argument n (1 ≤ n ≤ 127) and the DRP-AI operating frequency is shown below.<br>

| Run() method <br>argument n | DRP-AI<br> operating frequency [MHz] |
| ---- | ---- |
| None | 1000 |
| 1 | 1000 |
| 2 | 1000 |
| 3 |  630 |
| 4 |  420 |
| 5 |  315 |
| 6 |  252 |
| 7 |  210 |
| ... |  ... |
| n (3 ≤ n ≤ 127) |  1260 / (n - 1) |
| ... |  ... |
| 127 |  10 |
<br>

Start with a moderate reduction (for example, n = 3 or 4), and increase n step by step until the required "system operation" performance is achieved.

### 2.2 Example implementation in a sample program using the RUHMI API
When applying the Run() method to an application, refer to [sample app (app_resnet50_cam)](../../../how-to/sample_app/app_resnet50_cam/) as an example.
In this application, the user can configure the DRP-AI frequency via a command-line argument (the second argument). The second argument is passed directly to the Run() method as its argument. The first argument must be set to 2. An example of running sample app with the DRP-AI frequency set to 315 MHz is shown below.

```
# ./app_resnet50_cam 2 5
```

## 3. Impact on AI inference time
Reducing the DRP-AI frequency increases the AI inference time.
There is no impact on AI accuracy.

The AI inference time does not increase in proportion to the degree of reduction in the DRP-AI frequency; for example, halving the DRP-AI frequency does not result in a doubling of the AI inference time.
Additionally, the impact of the DRP-AI frequency on AI inference time varies depending on the AI model.
Therefore, evaluate the AI inference time and "system operation" performance in the customer's environment, and select a DRP-AI frequency that satisfies both requirements.

## 4. Differences between RZ/V2H and RZ/V2N
The device performance differs between RZ/V2H and RZ/V2N, with RZ/V2H providing higher performance.
The differences in device specifications related to "system operation" and DRP-AI control are summarized in the table below.

| Device | Number of DDR channels |
| ---- | ---- |
| RZ/V2H | 2 |
| RZ/V2N | 1 |
<br>

Considering this difference in specifications, the DDR channels are used as follows.

| Device | DDR0 Usage | DDR1 Usage |
| ---- | ---- | ---- |
| RZ/V2H | Control other than DRP-AI<sup>*</sup> | DRP-AI Control |
| RZ/V2N | All | None |

<small>*: Deployment and execution of software for CPU operation (including the Linux OS), and data buffers for various drivers, such as high-speed interface drivers</small>
<br>

On RZ/V2H, memory accesses by DRP-AI and memory accesses for "system operation" are distributed across separate DDR channels.<br>
On RZ/V2N, DRP-AI shares the same DDR channel with "system operation".

As a result, the impact of DRP-AI execution on "system operation" is relatively larger for RZ/V2N compared to RZ/V2H. Therefore, on RZ/V2N, it is more likely that the DRP-AI frequency needs to be lowered as described in [Section 2](#2-how-to-lower-the-drp-ai-frequency) to maintain "system operation" performance.