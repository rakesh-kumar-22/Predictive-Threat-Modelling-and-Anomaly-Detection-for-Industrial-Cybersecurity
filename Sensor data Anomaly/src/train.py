from sklearn.ensemble import IsolationForest
import joblib
import os

MODEL_PATH = "models/isolation_forest.pkl"

def train_model(x_train):
    os.makedirs("models", exist_ok=True)

    model = IsolationForest(
        random_state=42,
        bootstrap=True,
        contamination=0.3491,
        max_features=0.5279,
        max_samples=0.7896,
        n_estimators=782
    )

    model.fit(x_train)
    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved!")
    return model
