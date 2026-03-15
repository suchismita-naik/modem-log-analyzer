import pandas as pd
import numpy as np
num_rows = 2000
timestamps = pd.date_range(start="2025-01-01", periods=num_rows, freq="s")
rssi = np.random.normal(-70, 5, num_rows)
snr = np.random.normal(20, 3, num_rows)
throughput = np.random.normal(80, 10, num_rows)
packet_loss = np.random.normal(1, 0.5, num_rows)
anomaly_indices = np.random.choice(num_rows, 50, replace=False)
throughput[anomaly_indices] = np.random.normal(10, 5, 50)
packet_loss[anomaly_indices] = np.random.normal(20, 5, 50)
rssi[anomaly_indices] = np.random.normal(-95, 3, 50)
data = pd.DataFrame({
    "timestamp": timestamps,
    "rssi": rssi,
    "snr": snr,
    "throughput": throughput,
    "packet_loss": packet_loss
})
data.to_csv("data/raw_logs.csv", index=False)
print("Synthetic modem logs generated successfully!")