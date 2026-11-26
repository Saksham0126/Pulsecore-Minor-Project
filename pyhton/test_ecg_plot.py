import wfdb
from pathlib import Path

DATA_DIR = Path(r"dataset")
record_name = "100"

# Read first 10 seconds
record = wfdb.rdrecord(
    str(DATA_DIR / record_name),
    sampfrom=0,
    sampto=3600
)

# Read corresponding annotations
annotation = wfdb.rdann(
    str(DATA_DIR / record_name),
    "atr",
    sampfrom=0,
    sampto=3600
)

# Plot ECG with heartbeat annotations
wfdb.plot_wfdb(
    record=record,
    annotation=annotation,
    plot_sym=True,
    time_units="seconds",
    title="PULSECORE - ECG Signal Visualization"
)