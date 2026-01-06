from xgboost import XGBClassifier

def train_attack_classifier(X, y):
    clf = XGBClassifier(
        random_state=42,
        eval_metric="mlogloss"
    )
    clf.fit(X, y)
    return clf
