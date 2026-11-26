PULSECORE
A signal-quality-aware, low-power ECG inference accelerator
PULSECORE is a six-month VLSI minor-project concept focused on designing and prototyping specialised digital hardware for ECG signal classification. The main engineering work is the hardware: fixed-point datapaths, MAC units, control logic, memory/buffering, RTL verification and FPGA implementation. Signal-quality checks and selective higher-precision reprocessing are proposed features to investigate and evaluate.

> **Project status:** Early development. MIT-BIH Record 100 has been loaded and visualised in Python using WFDB. The remaining modules below are planned work, not completed features.

1. System overview
```text
MIT-BIH ECG recordings + annotations
                |
                v
       Data loading / inspection
                |
                v
      Preprocessing and segmentation
                |
                v
       Software ECG model (baseline)
                |
                v
       Fixed-point / quantization study
                |
                v
       SystemVerilog RTL accelerator
          |                 |
          v                 v
   Signal-quality unit   CNN compute engine
          |                 |
          +--------+--------+
                   v
        Adaptive computation controller
                   |
                   v
       Classification / quality status
                   |
          FPGA validation (ZedBoard)
                   |
          ASIC synthesis and PPA study
```

2. Modules and responsibilities
M1 — Dataset loading and inspection
Read MIT-BIH records and their metadata with the WFDB Python package.
Understand the `.dat` signal, `.hea` header and `.atr` annotation files.
Inspect sampling frequency, channel names, signal units and annotation symbols.
Plot ECG waveforms and annotation locations.
Output: verified signal records, annotation tables and exploratory plots.
M2 — ECG preprocessing and segmentation
Explore baseline-wander and noise filtering; document filter choices and their effects.
Select the lead/channel and define fixed-length or heartbeat-centred windows.
Align each segment with its reference annotation.
Split data by subject/recording where appropriate to reduce data leakage.
Output: reproducible, labelled ECG segments ready for model development.
M3 — Software AI baseline
Train or adapt a lightweight 1D CNN for ECG classification.
Begin with a manageable normal-versus-abnormal experiment; consider multiple beat classes only after the baseline works.
Evaluate using sensitivity, specificity, F1-score and a confusion matrix, not accuracy alone.
Output: trained model, evaluation results and reference predictions.
M4 — Fixed-point and quantization
Convert model inputs, weights and intermediate values from floating point to fixed-point representations.
Test candidate formats such as INT8 and INT16.
Define scaling, rounding, saturation and overflow behaviour.
Compare quantized predictions against the floating-point baseline.
Output: fixed-point numerical specification, quantized weights and test vectors.
M5 — RTL compute building blocks
Develop and verify arithmetic modules: multiplier, adder, accumulator and MAC.
Implement activation and pooling operations required by the selected model.
Develop registers, buffers, memory interfaces and finite-state-machine control.
Compare sequential, pipelined or parallel designs where practical.
Output: synthesizable SystemVerilog modules with testbenches.
M6 — ECG inference accelerator
Integrate the compute blocks into a controller-driven 1D-CNN inference datapath.
Store model weights and intermediate feature data in local memory/buffers.
Define the data format, layer schedule, handshaking and output protocol.
Compare RTL results with the software reference using identical inputs.
Output: verified, synthesizable accelerator RTL.
M7 — Signal-quality assessment
Investigate hardware-friendly checks such as flatline detection, clipping detection, amplitude limits and simple noise indicators.
Produce a quality status for each input window.
Validate these checks against deliberately altered test signals; do not treat them as medical-grade signal-quality measurements.
Output: RTL quality-assessment block and documented test results.
M8 — Adaptive computation controller
Combine signal-quality status with a defined model-uncertainty or confidence measure.
Proposed behaviour: flag poor-quality input; accept sufficiently confident results; otherwise re-evaluate using a higher-precision or more expensive path.
Calibrate thresholds on validation data and compare against fixed-precision and uncertainty-only baselines.
Output: controller RTL and comparative evaluation. This feature is a research direction to test, not a proven improvement.
M9 — FPGA validation
Integrate the RTL in Vivado and map the design to the ZedBoard's programmable logic.
Load ECG windows and model weights; capture predictions and timing/resource results.
Compare hardware outputs with the Python reference, accounting for fixed-point rounding.
Output: FPGA demonstration, bitstream, validation logs and resource reports.
M10 — ASIC synthesis and PPA exploration
Synthesize the RTL with an open-source flow (for example, Yosys and an appropriate open PDK flow such as SKY130/OpenLane, subject to tool compatibility).
Inspect timing, cell area and estimated power; physical design may be attempted if time and tool setup permit.
Clearly distinguish synthesis estimates from measured silicon results.
Output: synthesis/timing reports and, if completed, a placed-and-routed layout/GDS.

3. Tools and resources
Area	Initial tools / resources
Dataset	MIT-BIH Arrhythmia Database from PhysioNet
Signal processing	Python, WFDB, NumPy, SciPy, Matplotlib, Pandas
Model development	PyTorch (or another suitable Python ML framework)
RTL design and simulation	SystemVerilog, Vivado Simulator or Verilator/Icarus Verilog, GTKWave
FPGA prototype	Xilinx ZedBoard and Vivado
ASIC exploration	Yosys, OpenSTA and an open PDK flow such as OpenLane/SKY130

Install the initial Python dependencies:
```bash
python -m pip install wfdb numpy scipy pandas matplotlib
```
Model-development packages can be installed when the software-baseline stage begins.

4. Suggested repository structure
```text
PULSECORE/
├── dataset/                 # Original MIT-BIH files (keep unchanged)
├── python/
│   ├── data_inspection/     # WFDB loading, plots, annotation analysis
│   ├── preprocessing/       # Filtering and segmentation
│   ├── models/              # Software model and evaluation
│   └── quantization/        # Fixed-point conversion and test vectors
├── rtl/
│   ├── arithmetic/          # Multiplier, adder, MAC
│   ├── compute/             # Convolution, activation, pooling
│   ├── control/             # FSM and adaptive controller
│   ├── signal_quality/      # Quality checks
│   ├── memory/              # Buffers and weight storage
│   └── top/                 # Integrated accelerator
├── testbench/               # RTL testbenches and reference comparisons
├── fpga/                    # Vivado project and board integration
├── asic/                    # Synthesis and physical-design scripts/reports
├── results/                 # Plots, metrics and experiment logs
└── README.md
```

5. Development milestones
Period	Focus	Main outcome
Month 1	Dataset exploration, preprocessing and software baseline	Reproducible ECG inputs and baseline model
Month 2	Quantization and architecture definition	Fixed-point specification and accelerator plan
Month 3	RTL arithmetic and compute blocks	Verified MAC/datapath modules
Month 4	Accelerator integration, quality checks and controller	End-to-end RTL simulation
Month 5	Verification and ZedBoard implementation	FPGA prototype and comparison results
Month 6	ASIC synthesis, PPA analysis and documentation	Hardware evaluation and final report

6. Evaluation plan
Compare at least these configurations where feasible:
Fixed higher-precision inference baseline.
Fixed lower-precision inference.
PULSECORE selective/adaptive computation.
Track:
Classification: sensitivity, specificity, F1-score and confusion matrix.
Hardware: LUTs, flip-flops, DSPs and BRAM on FPGA; standard-cell area for ASIC synthesis.
Performance: latency per window, throughput and maximum clock frequency.
Efficiency: estimated power and energy per inference, with the estimation method stated.
Robustness: performance on clean, noisy and invalid/corrupted input windows.
Use subject-independent data splitting where possible. Avoid splitting individual beats from the same patient across training and test sets, as this can produce overly optimistic results.

7. Current progress and next step
[x] Python WFDB environment installed and used to read a record.
[x] MIT-BIH Record 100 ECG waveform visualised for a 10-second interval.
[ ] Inspect the complete annotation distribution for Record 100.
[ ] Confirm matching `.dat`, `.hea` and `.atr` files for the selected records.
[ ] Build and document the preprocessing pipeline.

Immediate next task: run annotation inspection on Record 100, verify the annotation symbols and counts, and save the results before beginning preprocessing.
References
MIT-BIH Arrhythmia Database: https://physionet.org/content/mitdb/1.0.0/
WFDB Python package: https://wfdb.readthedocs.io/
PhysioNet: https://physionet.org/