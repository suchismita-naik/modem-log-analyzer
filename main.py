import subprocess

print("Step 1: Generating synthetic modem logs...")
subprocess.run(["python", "src/generate_logs.py"])

print("Step 2: Preprocessing logs...")
subprocess.run(["python", "src/preprocess.py"])

print("Step 3: Feature engineering...")
subprocess.run(["python", "src/feature_engineering.py"])

print("Step 4: Detecting anomalies...")
subprocess.run(["python", "src/anomaly_detection.py"])

print("Step 5: Creating visualizations and report...")
subprocess.run(["python", "src/visualisation.py"])

print("Pipeline completed successfully!")