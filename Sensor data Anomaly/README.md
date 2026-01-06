# Sensor Data Anomaly Detection
## Problem Statement

The goal of this project is to detect anomalies in industrial plant sensor data
using machine learning. Anomalies may indicate equipment failure, unsafe
operating conditions, or cyber-physical attacks.

Key challenge:
- Anomalies are rare
- Labels may be noisy
- Missing an anomaly is far more costly than a false alarm

Therefore, the primary objective is to **maximize recall**, not accuracy.

## Key Challenges

### 1. Dataset Quality (Primary Challenge)
- Real-world sensor data is noisy and non-stationary
- Sensor distributions drift over time
- Anomaly labels may not fully capture all abnormal behavior

### 2. Extreme Class Imbalance
- Normal data heavily dominates anomaly samples
- Standard ML models tend to bias toward majority class
- Accuracy becomes misleading

### 3. Feature Representation
- Raw sensor readings may not fully capture abnormal patterns
- Temporal context is missing in point-wise data

### 4. Evaluation Metric Selection
- Accuracy is not meaningful
- Recall is critical because false negatives are costly in industrial systems
## Future Improvements (High-Level)

- Use deep learning models to automatically learn complex patterns from sensor data that traditional models may miss.

- Apply time-series models like ARIMA for sensors where behavior depends strongly on past values.

- Combine machine learning and time-series approaches to improve early detection of abnormal trends.

- Continuously improve the system as more data becomes available over time.
