import wfdb
import matplotlib.pyplot as plt

record = wfdb.rdrecord('data/100')
ann = wfdb.rdann('data/100', 'atr')

plt.plot(record.p_signal[:2000, 0])
plt.title("ECG Record 100")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.show()