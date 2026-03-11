import pandas as pd
from datetime import datetime, timedelta
from src.database import load_anomalies


def get_recent_anomalies(hours=24):
    df = load_anomalies()
    if df.empty:
        return df
    df["detected_at"] = pd.to_datetime(df["detected_at"])
    cutoff = datetime.now() - timedelta(hours=hours)
    return df[df["detected_at"] >= cutoff]


def print_alerts(hours=24):
    recent = get_recent_anomalies(hours)
    if recent.empty:
        print(f"No anomalies in the last {hours}h.")
        return
    print(f"\n--- Anomaly Report ({len(recent)} events) ---")
    for _, row in recent.iterrows():
        atype = row["anomaly_type"].upper()
        print(f"[{atype}] {row['ticker']} | {row['date']} | score={row['score']:.4f}")


def get_summary():
    df = load_anomalies()
    if df.empty:
        return pd.DataFrame()
    return df.groupby(["ticker", "anomaly_type"]).size().reset_index(name="count")
