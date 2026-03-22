import wfdb

record = wfdb.rdrecord('data/100')
ann = wfdb.rdann('data/100', 'atr')

print("shape:", record.p_signal.shape)
print("fs:", record.fs)
print("first 10 labels:", ann.symbol[:10])
