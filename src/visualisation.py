import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("data/anomaly_results.csv")
data["timestamp"] = pd.to_datetime(data["timestamp"])
normal = data[data["anomaly"] == 1]
anomalies = data[data["anomaly"] == -1]

plt.figure(figsize=(12,6))
plt.scatter(normal["timestamp"], normal["throughput"], label="Normal", alpha=0.6)
plt.scatter(anomalies["timestamp"], anomalies["throughput"], label="Anomaly", color="red")
plt.xlabel("Time")
plt.ylabel("Throughput (Mbps)")
plt.title("Network Throughput with Detected Anomalies")
plt.legend()
plt.savefig("results/plots/anomaly_plot.png")
plt.show()
print("Anomaly visualization saved!")


plt.figure(figsize=(8,6))
plt.scatter(normal["rssi"], normal["throughput"], label="Normal", alpha=0.6)
plt.scatter(anomalies["rssi"], anomalies["throughput"], color="red", label="Anomaly")
plt.xlabel("RSSI (Signal Strength)")
plt.ylabel("Throughput (Mbps)")
plt.title("Anomalies in Feature Space")
plt.legend()
plt.savefig("results/plots/feature_space_anomalies.png")
plt.show()


plt.figure(figsize=(12,6))
# plot throughput curve
plt.plot(data["timestamp"], data["throughput"], label="Throughput", alpha=0.7)
# highlight anomalies
plt.scatter(anomalies["timestamp"], anomalies["throughput"], color="red", label="Anomaly")
plt.xlabel("Time")
plt.ylabel("Throughput (Mbps)")
plt.title("Network Throughput Monitoring with Anomaly Detection")
plt.legend()
plt.savefig("results/plots/network_monitoring_dashboard.png")
plt.show()



# -------------------------------
# Automatic Anomaly Report
# -------------------------------

total_rows = len(data)
total_anomalies = len(anomalies)

avg_rssi = anomalies["rssi"].mean()
avg_throughput = anomalies["throughput"].mean()
avg_packet_loss = anomalies["packet_loss"].mean()

worst_throughput = anomalies["throughput"].min()

anomaly_percentage = (total_anomalies / total_rows) * 100

print("\n===== Network Anomaly Report =====\n")

print("Total log entries:", total_rows)
print("Total anomalies detected:", total_anomalies)

print("\nAverage RSSI during anomaly:", round(avg_rssi,2), "dBm")
print("Average throughput during anomaly:", round(avg_throughput,2), "Mbps")
print("Average packet loss during anomaly:", round(avg_packet_loss,2), "%")

print("\nWorst throughput observed:", round(worst_throughput,2), "Mbps")

print("\nAnomaly percentage:", round(anomaly_percentage,2), "%")



report = {
    "total_logs": total_rows,
    "total_anomalies": total_anomalies,
    "avg_rssi_anomaly": avg_rssi,
    "avg_throughput_anomaly": avg_throughput,
    "avg_packet_loss_anomaly": avg_packet_loss,
    "anomaly_percentage": anomaly_percentage
}

report_df = pd.DataFrame([report])

report_df.to_csv("results/anomaly_report.csv", index=False)