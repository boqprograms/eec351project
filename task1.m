[signal, Fs, tm] = rdsamp('100');
ann = rdann('100', 'atr');

disp(size(signal))
disp(Fs)
disp(ann(1:10))