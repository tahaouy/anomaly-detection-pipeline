import yfinance as yf
import pandas as pd
from src.config import TICKERS, PERIOD, INTERVAL


def fetch_stock_data(ticker):
    stock = yf.Ticker(ticker)
    df = stock.history(period=PERIOD, interval=INTERVAL)
    df.reset_index(inplace=True)
    df["ticker"] = ticker
    return df


def fetch_all():
    results = {}
    for ticker in TICKERS:
        data = fetch_stock_data(ticker)
        results[ticker] = data
    return results
