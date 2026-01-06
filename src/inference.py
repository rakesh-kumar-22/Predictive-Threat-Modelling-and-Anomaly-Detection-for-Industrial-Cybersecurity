import pandas as pd
from preprocessing.process_features import create_features
from utils.model_io import load_model

FEATURE_DROP_COLS = [
    'timestamp', 'processId', 'parentProcessId',
    'userId', 'hostName', 'args', 'sus', 'evil'
]

def predict_new_data(df):
    """
    df: pandas DataFrame containing raw syscall data
    """
    # Load models
    anomaly_model = load_model("isolation_forest.pkl")
    attack_model = load_model("attack_classifier_xgb.pkl")

    # Feature engineering
    df = create_features(df)

    # ---------- Anomaly Detection ----------
    X = df.drop(columns=[c for c in FEATURE_DROP_COLS if c in df.columns])

    preds = anomaly_model.predict(X)
    df["anomaly"] = [0 if i == 1 else 1 for i in preds]

    # ---------- Attack Classification ----------
    df["attack_type"] = "normal"

    anomalous = df[df["anomaly"] == 1]

    if not anomalous.empty:
        attack_drop_cols = FEATURE_DROP_COLS + ["anomaly", "attack_type"]
        X_attack = anomalous.drop(
            columns=[c for c in attack_drop_cols if c in anomalous.columns]
        )

        df.loc[anomalous.index, "attack_type"] = (
            attack_model.predict(X_attack)
        )

    return df
