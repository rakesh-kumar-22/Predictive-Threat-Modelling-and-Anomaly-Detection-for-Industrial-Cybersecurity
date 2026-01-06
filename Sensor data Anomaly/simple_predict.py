import sys
import pandas as pd
sys.path.append('src')
from src.predict import predict_anomaly

# Input data
data = pd.DataFrame({
    'timestamp': ['2025-02-01 00:00:00'],
    'temperature': [76.198389],
    'pressure': [2.777697],
    'flow_rate': [125.268143],
    'vibration_level': [0.028],
    'valve_position': [76.66],
    'motor_speed': [1500.97],
    'chemical_concentration': [137.90]
})

# Predict
result = predict_anomaly(data)
print(f"Result: {'Anomaly' if result[0] else 'Normal'}")
