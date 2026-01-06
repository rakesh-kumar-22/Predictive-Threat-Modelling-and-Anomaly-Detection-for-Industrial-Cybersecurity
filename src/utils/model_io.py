import joblib
import os

def save_model(model, model_name, directory="models_store"):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, model_name)
    joblib.dump(model, path)
    print(f"Model saved at: {path}")

def load_model(model_name, directory="models_store"):
    # Handle relative path from notebooks directory
    if not os.path.exists(directory):
        directory = os.path.join("..", directory)
    path = os.path.join(directory, model_name)
    return joblib.load(path)
