import pandas as pd
data = pd.read_csv("data/clean_logs.csv")
data["timestamp"] = pd.to_datetime(data["timestamp"])
data["throughput_change"] = data["throughput"].diff()
data["rssi_change"] = data["rssi"].diff()
data["packet_loss_change"] = data["packet_loss"].diff()
data.fillna(0, inplace=True)
data.to_csv("data/features.csv", index=False)
print("Feature engineered dataset saved!")