import pandas as pd

# Load raw dataset
data = pd.read_csv("data/raw_logs.csv")
print("Data loaded successfully")

# Convert timestamp to datetime format
data["timestamp"] = pd.to_datetime(data["timestamp"])

# Sort dataset by time
data = data.sort_values(by="timestamp")

# Reset index
data = data.reset_index(drop=True)

# Save cleaned dataset
data.to_csv("data/clean_logs.csv", index=False)
print("Preprocessing completed successfully")