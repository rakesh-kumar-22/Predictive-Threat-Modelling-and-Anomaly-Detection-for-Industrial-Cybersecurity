from sklearn.ensemble import IsolationForest

def train_anomaly_model(X):
    model = IsolationForest(bootstrap=True,
        contamination=0.26220157086409485,
        max_features=0.9765359235119766,
        max_samples=0.46460024373641096,
        n_estimators=351,
        random_state=42
        )
    
    model.fit(X)
    return model

def predict_anomaly(model, X):
    preds = model.predict(X)
    return [0 if i == 1 else 1 for i in preds]
