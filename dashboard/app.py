import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from src.database import initialize_db, load_stock_data, load_anomalies
from src.config import TICKERS

initialize_db()

st.set_page_config(page_title="Anomaly Detection Dashboard", layout="wide")
st.title("Financial Anomaly Detection Pipeline")

ticker = st.sidebar.selectbox("Ticker", TICKERS)
atype_filter = st.sidebar.multiselect(
    "Anomaly types",
    ["isolation_forest", "zscore", "volume_spike"],
    default=["isolation_forest", "zscore", "volume_spike"]
)

prices = load_stock_data(ticker)
all_anomalies = load_anomalies()

if prices.empty:
    st.warning("No data in DB. Run `python -m src.pipeline` first.")
    st.stop()

prices["date"] = pd.to_datetime(prices["date"])
prices.sort_values("date", inplace=True)

ticker_anom = pd.DataFrame()
if not all_anomalies.empty:
    ticker_anom = all_anomalies[
        (all_anomalies["ticker"] == ticker) &
        (all_anomalies["anomaly_type"].isin(atype_filter))
    ].copy()

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=prices["date"], y=prices["close"],
    mode="lines", name="Close", line=dict(color="#00b4d8", width=1.5)
))

colors = {"isolation_forest": "#ef233c", "zscore": "#fb8500", "volume_spike": "#8338ec"}

if not ticker_anom.empty:
    ticker_anom["date"] = pd.to_datetime(ticker_anom["date"])
    merged = ticker_anom.merge(prices[["date", "close"]], on="date", how="left")
    for atype in ticker_anom["anomaly_type"].unique():
        subset = merged[merged["anomaly_type"] == atype]
        fig.add_trace(go.Scatter(
            x=subset["date"], y=subset["close"],
            mode="markers", name=atype,
            marker=dict(size=9, color=colors.get(atype, "red"), symbol="x", line=dict(width=2))
        ))

fig.update_layout(
    title=f"{ticker} — Price with Anomalies",
    xaxis_title="Date",
    yaxis_title="USD",
    template="plotly_dark",
    height=450
)
st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Volume")
    fig_vol = px.bar(prices, x="date", y="volume", template="plotly_dark")
    st.plotly_chart(fig_vol, use_container_width=True)

with col2:
    st.subheader("Detected Anomalies")
    if ticker_anom.empty:
        st.info("No anomalies for this ticker / filter.")
    else:
        display = ticker_anom[["date", "anomaly_type", "score"]].sort_values("date", ascending=False)
        st.dataframe(display, use_container_width=True)

st.subheader("All-ticker Summary")
if not all_anomalies.empty:
    summary = all_anomalies.groupby(["ticker", "anomaly_type"]).size().reset_index(name="count")
    fig_s = px.bar(summary, x="ticker", y="count", color="anomaly_type", barmode="group", template="plotly_dark")
    st.plotly_chart(fig_s, use_container_width=True)