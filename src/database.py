import sqlite3
import pandas as pd
from datetime import datetime
from src.config import DB_PATH


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "CREATE TABLE IF NOT EXISTS stock_prices "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, ticker TEXT NOT NULL, "
        "date TEXT NOT NULL, open REAL, high REAL, low REAL, close REAL, "
        "volume INTEGER, UNIQUE(ticker, date))"
    )
    c.execute(
        "CREATE TABLE IF NOT EXISTS anomalies "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, ticker TEXT NOT NULL, "
        "date TEXT NOT NULL, anomaly_type TEXT, score REAL, detected_at TEXT)"
    )
    conn.commit()
    conn.close()


def store_stock_data(df):
    if df.empty:
        return
    conn = get_connection()
    for _, row in df.iterrows():
        try:
            conn.execute(
                "INSERT OR IGNORE INTO stock_prices "
                "(ticker, date, open, high, low, close, volume) VALUES (?,?,?,?,?,?,?)",
                (row["ticker"], str(row["Date"]), row["Open"], row["High"],
                 row["Low"], row["Close"], row["Volume"])
            )
        except Exception as e:
            print(f"Insert error: {e}")
    conn.commit()
    conn.close()


def load_stock_data(ticker=None):
    conn = get_connection()
    if ticker:
        df = pd.read_sql_query(
            "SELECT * FROM stock_prices WHERE ticker = ?", conn, params=(ticker,)
        )
    else:
        df = pd.read_sql_query("SELECT * FROM stock_prices", conn)
    conn.close()
    return df


def store_anomaly(ticker, date, anomaly_type, score):
    conn = get_connection()
    conn.execute(
        "INSERT INTO anomalies (ticker, date, anomaly_type, score, detected_at) VALUES (?,?,?,?,?)",
        (ticker, date, anomaly_type, score, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def load_anomalies():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM anomalies ORDER BY detected_at DESC", conn)
    conn.close()
    return df
