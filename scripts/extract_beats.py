import wfdb
import numpy as np

record = wfdb.rdrecord('data/100')
ann = wfdb.rdann('data/100', 'atr')

signal = record.p_signal[:, 0]
samples = ann.sample
labels = ann.symbol

keep_labels = {'N', 'A', 'V'}
window_before = 100
window_after = 150

X = []
y = []

for s, lab in zip(samples, labels):
    if lab not in keep_labels:
        continue
    if s - window_before < 0 or s + window_after >= len(signal):
        continue

    beat = signal[s - window_before : s + window_after]
    X.append(beat)
    y.append(lab)

X = np.array(X)
y = np.array(y)

print("Extracted beats shape:", X.shape)
print("Labels shape:", y.shape)

unique, counts = np.unique(y, return_counts=True)
print("Label counts:")
for u, c in zip(unique, counts):
    print(f"{u}: {c}")

np.save("output/X_beats_100.npy", X)
np.save("output/y_beats_100.npy", y)
print("Saved output/X_beats_100.npy and output/y_beats_100.npy")