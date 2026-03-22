import wfdb
import matplotlib.pyplot as plt

record = wfdb.rdrecord('data/100')
ann = wfdb.rdann('data/100', 'atr')

signal = record.p_signal[:, 0]

start = 0
end = 2000

plt.figure(figsize=(12, 4))
plt.plot(range(start, end), signal[start:end], label='ECG')

for s, lab in zip(ann.sample, ann.symbol):
    if start <= s < end and lab in {'N', 'A', 'V'}:
        plt.axvline(s, linestyle='--', alpha=0.6)
        plt.text(s, signal[s] + 0.05, lab, rotation=90, fontsize=8)

plt.title('ECG Record 100 with Beat Labels')
plt.xlabel('Sample')
plt.ylabel('Amplitude')
plt.tight_layout()
plt.savefig('output/ecg_with_labels_100.png', dpi=200, bbox_inches='tight')
print("Saved output/ecg_with_labels_100.png")