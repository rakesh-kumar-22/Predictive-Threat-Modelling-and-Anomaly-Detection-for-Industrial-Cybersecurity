from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE

def scale_data(x_train, x_test):
    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    x_test_scaled = scaler.transform(x_test)
    return x_train_scaled, x_test_scaled, scaler

def apply_smote(x, y):
    smote = SMOTE(random_state=42)
    return smote.fit_resample(x, y)
