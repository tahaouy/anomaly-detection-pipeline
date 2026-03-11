import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from src.config import ANOMALY_THRESHOLD, VOLUME_SPIKE_FACTOR
from src.database import store_anomaly

FEATURES = ["returns", "volatility", "volume_ratio", "price_range"]


def detect_isolation_forest(df):
    anomalies = []
    for ticker in df["ticker"].unique():
        sub = df[df["ticker"] == ticker].copy()
        if len(sub) < 20:
            continue
        X = sub[FEATURES].values
        clf = IsolationForest(contamination=ANOMALY_THRESHOLD, random_state=42)
        sub["if_score"] = clf.fit_predict(X)
        sub["if_raw"] = clf.score_samples(X)
        flagged = sub[sub["if_score"] == -1]
        for _, row in flagged.iterrows():
            anomalies.append({
                "ticker": ticker,
                "date": str(row["Date"]),
                "anomaly_type": "isolation_forest",
                "score": float(row["if_raw"])
            })
    return anomalies


def detect_zscore(df):
    anomalies = []
    for ticker in df["ticker"].unique():
        sub = df[df["ticker"] == ticker].copy()
        if len(sub) < 10:
            continue
        mu = sub["returns"].mean()
        sigma = sub["returns"].std()
        sub["z"] = (sub["returns"] - mu) / sigma
        flagged = sub[sub["z"].abs() > 2.5]
        for _, row in flagged.iterrows():
            anomalies.append({
                "ticker": ticker,
                "date": str(row["Date"]),
                "anomaly_type": "zscore",
                "score": float(abs(row["z"]))
            })
    return anomalies


def detect_volume_spikes(df):
    anomalies = []
    for ticker in df["ticker"].unique():
        sub = df[df["ticker"] == ticker].copy()
        flagged = sub[sub["volume_ratio"] > VOLUME_SPIKE_FACTOR]
        for _, row in flagged.iterrows():
            anomalies.append({
                "ticker": ticker,
                "date": str(row["Date"]),
                "anomaly_type": "volume_spike",
                "score": float(row["volume_ratio"])
            })
    return anomalies


def run_detection(df):
    all_anomalies = (
        detect_isolation_forest(df)
        + detect_zscore(df)
        + detect_volume_spikes(df)
    )
    for a in all_anomalies:
        store_anomaly(a["ticker"], a["date"], a["anomaly_type"], a["score"])
    return all_anomalies
