from .event_process_flags import process_flags, event_flags
import pandas as pd

def create_features(df):
    df["is_root"] = (df["userId"] == 0).astype(int)

    proc_flags = df["processName"].apply(process_flags)
    df = pd.concat([df, proc_flags], axis=1)
    df.drop(columns=["processName"], inplace=True)

    evt_flags = df["eventName"].apply(event_flags)
    df = pd.concat([df, evt_flags], axis=1)
    df.drop(columns=["eventName"], inplace=True)

    df["is_success"] = (df["returnValue"] >= 0).astype(int)
    df.drop(columns=["returnValue"], inplace=True)

    return df
