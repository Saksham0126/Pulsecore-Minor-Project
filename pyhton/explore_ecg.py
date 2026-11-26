import wfdb
from pathlib import Path

# Change this to the folder containing 100.dat and 100.hea
DATA_DIR = Path(r"dataset")

record_name = "100"

# Load the ECG signal
record = wfdb.rdrecord(str(DATA_DIR / record_name))

# Load heartbeat annotations
annotation = wfdb.rdann(
    str(DATA_DIR / record_name),
    "atr"
)

print("Sampling Frequency:", record.fs)
print("Number of Channels:", record.n_sig)
print("Channel Names:", record.sig_name)
print("Signal Units:", record.units)

print("\nFirst 10 ECG samples:")
print(record.p_signal[:10])

print("\nFirst 10 annotation symbols:")
print(annotation.symbol[:10])