import wfdb
import matplotlib.pyplot as plt

record = wfdb.rdrecord('data/100')
ann = wfdb.rdann('data/100', 'atr')

signal = record.p_signal[:, 0]
samples = ann.sample
labels = ann.symbol

window_before = 100
window_after = 150

targets = ['N', 'A', 'V']
found = {}

for s, lab in zip(samples, labels):
    if lab in targets and lab not in found:
        if s - window_before >= 0 and s + window_after < len(signal):
            found[lab] = signal[s - window_before : s + window_after]

for lab in targets:
    if lab in found:
        plt.figure(figsize=(8,3))
        plt.plot(found[lab])
        plt.title(f"Example beat: {lab}")
        plt.xlabel("Sample in window")
        plt.ylabel("Amplitude")
        plt.tight_layout()
        plt.show()
    else:
        print(f"No {lab} beat found in record 100")
