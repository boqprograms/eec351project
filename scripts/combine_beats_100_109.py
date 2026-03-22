import wfdb
import numpy as np

records = ['100', '101', '102', '103', '104', '105', '106', '107', '108', '109']
keep_labels = {'N', 'A', 'V'}
window_before = 100
window_after = 150

X = []
y = []

for rec in records:
    record = wfdb.rdrecord(f'data/{rec}')
    ann = wfdb.rdann(f'data/{rec}', 'atr')

    signal = record.p_signal[:, 0]
    samples = ann.sample
    labels = ann.symbol

    local_counts = {'N': 0, 'A': 0, 'V': 0}

    for s, lab in zip(samples, labels):
        if lab not in keep_labels:
            continue
        if s - window_before < 0 or s + window_after >= len(signal):
            continue

        beat = signal[s - window_before : s + window_after]
        X.append(beat)
        y.append(lab)
        local_counts[lab] += 1

    print(f"Record {rec}: {local_counts}")

X = np.array(X)
y = np.array(y)

print("\nCombined dataset shape:", X.shape)
print("Labels shape:", y.shape)

unique, counts = np.unique(y, return_counts=True)
print("Total label counts:")
for u, c in zip(unique, counts):
    print(f"{u}: {c}")

np.save("output/X_beats_100_109.npy", X)
np.save("output/y_beats_100_109.npy", y)
print("\nSaved output/X_beats_100_109.npy and output/y_beats_100_109.npy")