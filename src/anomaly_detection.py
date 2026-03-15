import pandas as pd
from sklearn.ensemble import IsolationForest
data = pd.read_csv("data/features.csv")
features = data[["rssi", "snr", "throughput", "packet_loss"]]

model = IsolationForest(
    n_estimators=100,
    contamination=0.03,
    random_state=42
)

model.fit(features)
data["anomaly"] = model.predict(features)
print(data["anomaly"].value_counts())

data.to_csv("data/anomaly_results.csv", index=False)
print("Anomaly detection completed!")