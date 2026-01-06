import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    df.drop(columns=['timestamp'], inplace=True)
    return df
