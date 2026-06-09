import numpy as np
import matplotlib.pyplot as plt

# Generate noisy signal
np.random.seed(0)
data = np.random.normal(0, 0.5, 200)

# Add target peaks
data[50] += 3
data[120] += 4
data[170] += 3.5

# CFAR parameters
window = 10
guard = 2
threshold_factor = 2

cfar = np.zeros(len(data))
threshold = np.zeros(len(data))

# CFAR algorithm
for i in range(window, len(data)-window):

    noise_left = data[i-window:i-guard]
    noise_right = data[i+guard:i+window]

    noise_cells = np.concatenate((noise_left, noise_right))
    noise_level = np.mean(np.abs(noise_cells))

    thresh = threshold_factor * noise_level
    threshold[i] = thresh

    # Detect only peaks
    if data[i] > thresh and data[i] > data[i-1] and data[i] > data[i+1]:
        cfar[i] = 1

# Plot
plt.plot(data, label="Signal")
plt.plot(threshold, '--', label="CFAR Threshold")

plt.scatter(np.where(cfar==1), data[cfar==1],
            color='red', s=80, label="Detected Targets")

plt.title("CFAR Target Detection")
plt.legend()
plt.show()