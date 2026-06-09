import numpy as np
import matplotlib.pyplot as plt

# Constants
c = 3e8
fs = 1000
t = np.linspace(0, 1, fs)

# Transmitted signal
tx_signal = np.sin(2 * np.pi * 5 * t)

# Simulate delay
delay_samples = 80
rx_signal = np.zeros_like(tx_signal)
rx_signal[delay_samples:] = tx_signal[:-delay_samples]

# Add small noise
noise = np.random.normal(0, 0.2, fs)
rx_signal = rx_signal + noise

# Correlation to find delay
correlation = np.correlate(rx_signal, tx_signal, mode='full')
delay_index = np.argmax(correlation) - len(tx_signal) + 1

# Convert to time
time_delay = delay_index / fs
 
# Distance calculation
distance = (c * time_delay) / 2

print("Estimated Distance:", distance, "meters")

# Plot
plt.plot(tx_signal, label="Transmitted Signal")
plt.plot(rx_signal, label="Received Signal")
plt.title("Radar Range Detection")
plt.legend()
plt.show()
