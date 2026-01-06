import joblib
import pandas as pd

def predict_anomaly(data):
    """
    Predict anomalies for sensor data
    Args:
        data: pandas DataFrame with sensor readings (including timestamp)
    Returns:
        numpy array: 0 for normal, 1 for anomaly
    """
    # Load model and scaler
    model = joblib.load("models/isolation_forest.pkl")
    scaler = joblib.load("models/scaler.pkl")
    
    # Remove timestamp if present
    if 'timestamp' in data.columns:
        data = data.drop('timestamp', axis=1)
    
    # Scale the data
    data_scaled = scaler.transform(data)
    
    # Make predictions
    preds = model.predict(data_scaled)
    
    # Convert to 0/1 format (0=normal, 1=anomaly)
    return (preds == -1).astype(int)
