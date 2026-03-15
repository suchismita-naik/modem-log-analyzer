# Modem Log Analyzer – Network Anomaly Detection using Machine Learning


**Keywords:** Machine Learning, Anomaly Detection, Network Monitoring, Isolation Forest, Data Analysis, Python

**Project Status:** Completed as a learning project to understand anomaly detection in network log data.

**Technologies Used**

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Jupyter Notebook


## Overview

Modern communication networks generate large amounts of operational logs from routers, modems, and base stations. These logs contain important parameters such as signal strength, throughput, packet loss, and signal-to-noise ratio. Monitoring these parameters continuously helps detect abnormal network behaviour like connectivity issues, signal degradation, or sudden performance drops.

This project implements a simple machine learning pipeline to simulate modem network logs and automatically detect anomalies in network performance. The goal is to understand how data-driven monitoring systems can help engineers identify potential network failures.

The project generates synthetic modem logs, preprocesses the data, performs exploratory data analysis (EDA), engineers useful features, and then detects anomalies using the Isolation Forest algorithm.

This type of approach is commonly used in network monitoring systems where abnormal patterns in logs may indicate network congestion, hardware faults, or environmental interference.

---

## Objectives of the Project

The main objectives of this project are:

* Simulate realistic modem network log data.
* Perform data preprocessing and exploratory data analysis.
* Apply feature engineering to prepare the dataset for machine learning.
* Detect abnormal network behaviour using an unsupervised anomaly detection algorithm.
* Visualize anomalies in network performance metrics.
* Generate a simple automated anomaly report.

---

## Key Network Parameters Used

The simulated modem logs include the following parameters:

| Parameter   | Description                                       |
| ----------- | ------------------------------------------------- |
| Timestamp   | Time at which the log entry was recorded          |
| RSSI        | Received Signal Strength Indicator (signal power) |
| SNR         | Signal-to-Noise Ratio indicating signal quality   |
| Throughput  | Data transfer speed in Mbps                       |
| Packet Loss | Percentage of lost packets during transmission    |

Abnormal values in these parameters can indicate degraded network performance.

---

## Machine Learning Method Used

The project uses **Isolation Forest**, an unsupervised anomaly detection algorithm.

Isolation Forest works by randomly partitioning data points. Normal observations require many partitions to isolate, while anomalous observations are isolated quickly. This makes it effective for detecting unusual patterns in large datasets.

The algorithm is applied using the following input features:

* RSSI
* SNR
* Throughput
* Packet Loss

The model labels each data point as:

* **1 → Normal behaviour**
* **-1 → Anomaly**

---

## Project Workflow

The pipeline follows these steps:

1. Generate synthetic modem logs.
2. Preprocess and clean the dataset.
3. Perform exploratory data analysis (EDA).
4. Apply feature engineering.
5. Detect anomalies using Isolation Forest.
6. Visualize abnormal network behaviour.
7. Generate an anomaly summary report.

---

## Project Structure

```
modem-log-analyzer

data/
    raw_logs.csv
    clean_logs.csv
    features.csv
    anomaly_results.csv

notebooks/
    eda.ipynb

src/
    generate_logs.py
    preprocess.py
    feature_engineering.py
    anomaly_detection.py
    visualisation.py

results/
    plots/
    anomaly_report.csv

main.py
requirements.txt
README.md
```

---

## How to Run the Project

### Step 1 – Install Dependencies

Install the required Python libraries:

```
pip install -r requirements.txt
```

### Step 2 – Run the Pipeline

Execute the main pipeline:

```
python main.py
```

This will automatically run all stages of the project.

---

## Output

After execution, the project generates:

* Network performance plots highlighting anomalies
* Feature-space visualization of detected anomalies
* A simple network monitoring dashboard
* An anomaly summary report

All outputs are stored inside the `results` folder.

---

## Learning Outcomes

Through this project I explored:

* Building a structured machine learning pipeline
* Working with time-series network data
* Performing exploratory data analysis
* Implementing anomaly detection using Isolation Forest
* Visualizing abnormal behaviour in datasets
* Organizing an ML project in a modular structure

---

## Future Improvements

Some possible extensions to this project include:

* Using real modem or network log datasets
* Applying deep learning–based anomaly detection methods
* Building a real-time monitoring dashboard
* Integrating alert systems for detected anomalies


---

## Author

Student project developed to explore anomaly detection in network monitoring systems using Python and machine learning.

---

## Example Outputs

### Throughput Anomaly Detection

<p align="center">
  <img src="results/plots/anomaly_plot.png" width="700">
</p>

### Feature Space Anomaly Visualization

<p align="center">
  <img src="results/plots/feature_space_anomalies.png" width="700">
</p>

### Network Monitoring Dashboard

<p align="center">
  <img src="results/plots/network_monitoring_dashboard.png" width="700">
</p>

