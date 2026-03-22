import numpy as np

X = np.load('output/X_beats_100_103.npy')
y = np.load('output/y_beats_100_103.npy')

print("X shape:", X.shape)
print("y shape:", y.shape)

print("\nFirst 3 beat windows:")
print(X[:3])

print("\nFirst 50 labels:")
print(y[:50])
