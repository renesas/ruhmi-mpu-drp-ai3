
# How to use DRP-AI Runtime Wrapper

## List of functions

| Function name                                    | Note                                                        |
| ----------------------------------------- | ----------------------------------------------------------- |
| [GetInputDataType](#getinputdatatype) | Return input data type                                    |
| [GetNumOutput](#getnumoutput)         | Get the number of outputs from the graph.                   |
| [GetOutput](#getoutput)               | Returns inference result                                        |
| [LoadModel](#loadmodel)               | Deploy the DRP-AI model       |
| [ProfileRun](#profilerun)             | Run AI model graph with profile                                  |
| [Run](#run)                           | Run AI model graph                                                   |
| [SetInput](#setinput)                 | Copy data to the input layer                                |

----
## GetInputDataType
 - Return input data type
### Format
```c++
#include "DrpAiRuntimeWrapper.h"

InOutDataType DrpAiRuntimeWrapper::GetInputDataType(int index);
```
### Note
 - **GetInputDataType()** method returns the data type of the input layer specified by the argument index.
### Return   
  - Input data type (`InOutDataType`)
   - FLOAT32 : 32-bit float
   - FLOAT16 : 16-bit float
   - INT32 : 32-bit signed integer
   - INT64 : 64-bit signed integer
   - OTHER : Not supported type 


----
## GetNumOutput
 - Get the number of outputs from the graph.

### Format
```c++
#include "DrpAiRuntimeWrapper.h"

int DrpAiRuntimeWrapper::GetNumOutput(void);
```
### Note
 - **GetNumOutput()** method returns the number of output layers of the inference model deployed to the DrpAiRuntimeWrapper object.

### Return
 - The number of output nodes. A non-zero positive integer. A value of 0 or negative indicates that a problem occurred during the processing of this function.

----
## GetOutput
 - Returns inference result.

### Format
```c++
#include "DrpAiRuntimeWrapper.h"

std::tuple<InOutDataType, void*, int64_t> DrpAiRuntimeWrapper::GetOutput(int index);
```
### Note
 - **GetOutput()**  method returns the inference result as a tuple type object. Also, specify the index of the output layer as an argument.

### Return   
  - Inference results. The data type depends on the AI model graph and is one of the `InOutDataType` values (see [GetInputDataType](#getinputdatatype)). 

----
## LoadModel
 - Deploy the DRP-AI model specified in the DrpAiRuntimeWrapper class object.

### Format
```c++
#include "DrpAiRuntimeWrapper.h"

bool DrpAiRuntimeWrapper::LoadModel(const std::string& model_dir, 
                                      uint64_t start_address);
```
### Note

- Expand the runtime model data into the memory for the DRP-AI device. The directory where inference models and their weights are stored is specified by the argument `model_dir`. The memory address for the DRP-AI device is specified by the argument `start_address`.

### Return

- true : Success.
- false : Failure.

----
## ProfileRun
 - Run AI model graph with profile 

### Format

```c++
#include "DrpAiRuntimeWrapper.h"

void DrpAiRuntimeWrapper::ProfileRun(const std::string& profile_table, 
                                       const std::string& profile_csv);
void DrpAiRuntimeWrapper::ProfileRun(const std::string& profile_table,
                                       const std::string& profile_csv, 
                                       int freq_index); // Works only on the RZ/V2H and RZ/V2N.
```

### Note

- Call `ProfileRun` after `LoadModel` succeeds and after setting the input with `SetInput`.
- Each call runs the whole model once. It does not warm up or average multiple runs. Use it in place of `Run` when profiling; it performs an additional inference and updates the model output.
- The two-argument overload uses `freq_index = 1`. The three-argument overload clamps `freq_index` to the same range as `Run(int)`, from 1 through 127.
- `Duration (us)` uses a monotonic clock. Measurement starts immediately before calling the internal `Run` and ends immediately after it returns. It excludes model loading, input/output transfers, and profile-file writing.
- Each output contains one whole-model record with `Name`, `Input Shapes`, `Output Shapes`, `Duration (us)`, and `Frequency index`. Input/output names are omitted; shapes and data types follow the order in `prepost_*.yaml`.
- `profile_table` and `profile_csv` are used as the exact output paths. Existing files are overwritten; no suffix or extension is added. TXT contains a UTC `Timestamp` header; CSV contains the record columns without a timestamp.
- `Timestamp` comes from the board's system clock. It advances while Linux is running without Ethernet, but accuracy depends on the system clock being set, for example by an RTC or time synchronization.
- The API returns `void`; errors are reported in the wrapper's error log. `ProfileRun` does not inspect the inference result and writes its profile after `Run` returns even when `Run` logged an error. In that case, the duration ends at the early return and does not represent a completed inference.
- If CPU fallback and subgraph profiling are added in the future, `Device` (`DRP_AI3` or `CPU`) and `Profile record count` are intended as per-record list items. They are not emitted by the current whole-model profile.

### Return

- None

----

## Run

- Run AI model graph.

### Format

```c++
#include "DrpAiRuntimeWrapper.h"

void DrpAiRuntimeWrapper::Run(void);
void DrpAiRuntimeWrapper::Run(int freq_index); // Works only on the RZ/V2H and RZ/V2N.
```

### Note

- **Run()** method performs inference.
  - In the case of RZ/V2H, you can specify the `freq_index` argument to lower the operating frequency of the DRP-AI hardware. For example, setting `freq_index` to **5** will operate the DRP-AI at 315MHz.

### Return

- None

----

## SetInput

- Copy data to the input layer.

### Format
```c++
#include "DrpAiRuntimeWrapper.h"

void DrpAiRuntimeWrapper::SetInput(int input_index, const float* data_ptr);
void DrpAiRuntimeWrapper::SetInput(int input_index, const uint16_t* data_ptr);
```
### Note
 - **SetInput()** method copies the value specified by *data_ptr* to the input layer specified by the argument index. Two overloads are provided for *data_ptr*: `const float*` (32-bit float) and `const uint16_t*` (16-bit floating point).

### Return   
 - None

