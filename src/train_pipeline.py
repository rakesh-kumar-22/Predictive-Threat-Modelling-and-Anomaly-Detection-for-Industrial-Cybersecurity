from preprocessing.load_data import load_raw_data
from preprocessing.process_features import create_features
from models.anomaly_model import train_anomaly_model, predict_anomaly
from models.attack_classifier import train_attack_classifier
from evaluation.metrics import evaluate
from sklearn.model_selection import train_test_split
from utils.model_io import save_model
import pandas as pd

DATA_PATH = "data/raw/labelled_2021may-ip-10-100-1-105.csv"

df = load_raw_data(DATA_PATH)
evil_1_df = df[df["evil"] == 1].sample(n=100, random_state=42)
evil_0_df = df[df["evil"] == 0].sample(n=200, random_state=42)

testing_df = pd.concat([evil_1_df, evil_0_df]).sample(frac=1, random_state=42)

testing_df.to_csv("data/raw/testing.csv", index=False)

print("testing.csv created with 100 evil=1 and 200 evil=0 samples")


df = df.drop(index=testing_df.index).reset_index(drop=True)

print(f"Training dataframe shape after removal: {df.shape}")


df = create_features(df)

# ---------- Anomaly Detection ----------
X = df.drop(columns=['timestamp','processId','parentProcessId',
                     'userId','hostName','args','sus','evil'])
y = df['sus']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

iso_model = train_anomaly_model(X_train)
y_pred = predict_anomaly(iso_model, X_test)

print(evaluate(y_test, y_pred))

# ---------- Attack Classification ----------
attack_df = df[df['sus'] == 1]

X_a = attack_df.drop(columns=['timestamp','processId','parentProcessId',
                              'userId','hostName','args','sus','evil'])
y_a = attack_df['evil']

X_tr, X_te, y_tr, y_te = train_test_split(
    X_a, y_a, test_size=0.2, random_state=42
)

clf = train_attack_classifier(X_tr, y_tr)
y_pred_attack = clf.predict(X_te)

print(evaluate(y_te, y_pred_attack))

# Save trained models
save_model(iso_model, "isolation_forest.pkl")
save_model(clf, "attack_classifier_xgb.pkl")
