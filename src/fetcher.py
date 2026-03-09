import yfinance as yf
import pandas as pd
import time
from src.config import TICKERS, PERIOD, INTERVAL


def fetch_stock_data(ticker, retries=3):
    for attempt in range(retries):
        try:
            stock = yf.Ticker(ticker)
            df = stock.history(period=PERIOD, interval=INTERVAL)
            if df.empty:
                raise ValueError(f"Empty response for {ticker}")
            df.reset_index(inplace=True)
            df["ticker"] = ticker
            return df
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(2)
            else:
                print(f"Could not fetch {ticker}: {e}")
                return pd.DataFrame()
    return pd.DataFrame()


def fetch_all():
    frames = []
    for ticker in TICKERS:
        df = fetch_stock_data(ticker)
        if not df.empty:
            frames.append(df)
    if frames:
        return pd.concat(frames, ignore_index=True)
    return pd.DataFrame()
