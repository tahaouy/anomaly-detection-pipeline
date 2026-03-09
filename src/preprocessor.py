import pandas as pd
import numpy as np


def clean_data(df):
    if df.empty:
        return df
    df = df.copy()
    df.dropna(subset=["Close", "Volume"], inplace=True)
    df["Date"] = pd.to_datetime(df["Date"])
    df.sort_values(["ticker", "Date"], inplace=True)
    df.drop_duplicates(subset=["ticker", "Date"], inplace=True)
    return df


def compute_features(df):
    result = []
    for ticker in df["ticker"].unique():
        sub = df[df["ticker"] == ticker].copy()
        sub["returns"] = sub["Close"].pct_change()
        sub["volatility"] = sub["returns"].rolling(5).std()
        sub["volume_ma"] = sub["Volume"].rolling(10).mean()
        sub["volume_ratio"] = sub["Volume"] / sub["volume_ma"]
        sub["price_range"] = (sub["High"] - sub["Low"]) / sub["Close"]
        sub.dropna(inplace=True)
        result.append(sub)
    if result:
        return pd.concat(result, ignore_index=True)
    return pd.DataFrame()
