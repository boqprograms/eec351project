import numpy as np
import matplotlib.pyplot as plt

X = np.load('output/X_beats_100_103.npy')
y = np.load('output/y_beats_100_103.npy')

for i in range(3):
    plt.figure(figsize=(8,3))
    plt.plot(X[i])
    plt.title(f"Beat {i}, label = {y[i]}")
    plt.xlabel("Sample in window")
    plt.ylabel("Amplitude")
    plt.tight_layout()
    plt.savefig(f"output/beat_{i}_{y[i]}.png", dpi=200, bbox_inches='tight')
    plt.close()
    print(f"Saved output/beat_{i}_{y[i]}.png")
