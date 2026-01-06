import os
import pandas as pd
from sklearn.model_selection import train_test_split
from data_loader import load_data
from preprocess import scale_data
from train import train_model
import joblib

def run_training_pipeline():
    """End-to-end training pipeline for sensor anomaly detection"""
    
    # Create models directory
    os.makedirs("models", exist_ok=True)
    
    # Load data
    print("Loading data...")
    data_path = "data/raw/plant_sensor_data.csv"
    df = load_data(data_path)
    
    # Prepare features (assuming all columns except target are features)
    # Adjust column names based on your actual data
    if 'anomaly_label' in df.columns:
        X = df.drop('anomaly_label', axis=1)
        y = df['anomaly_label']
    elif 'anomaly' in df.columns:
        X = df.drop('anomaly', axis=1)
        y = df['anomaly']
    else:
        # If no target column, use all data for unsupervised learning
        X = df
        y = None
    
    # Split data
    print("Splitting data...")
    if y is not None:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    else:
        X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)
    
    # Scale data
    print("Scaling data...")
    X_train_scaled, X_test_scaled, scaler = scale_data(X_train, X_test)
    
    # Train model
    print("Training model...")
    model = train_model(X_train_scaled)
    
    # Save scaler
    print("Saving scaler...")
    joblib.dump(scaler, "models/scaler.pkl")
    
    print("Training pipeline completed!")
    print(f"Model saved: models/isolation_forest.pkl")
    print(f"Scaler saved: models/scaler.pkl")
    
    return model, scaler

if __name__ == "__main__":
    run_training_pipeline()