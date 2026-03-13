# anomaly-detection-pipeline

A lightweight real-time anomaly detection pipeline for financial time series data.

It pulls OHLCV prices from Yahoo Finance, stores them in SQLite, engineers statistical features,
flags anomalies with three complementary methods, and renders everything in a Streamlit dashboard.

## Architecture

```
Yahoo Finance API
      |
  fetcher.py          <- OHLCV download with retry logic
      |
  preprocessor.py     <- cleaning, deduplication, feature engineering
      |
  database.py         <- SQLite persistence (stock_prices + anomalies tables)
      |
  detector.py         <- IsolationForest + Z-score + volume spike detection
      |
  alerting.py         <- anomaly reporting
      |
  dashboard/app.py    <- Streamlit interactive visualization
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Run the full pipeline once to fetch data, compute features, and populate the database:

```bash
python -m src.pipeline
```

Start the periodic scheduler (optional, for automated refreshes):

```bash
python r_sched.py
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

Make sure the pipeline has been run at least once so the SQLite database contains data before starting the dashboard.

## Detection Methods

| Method            | Type        | Trigger                                                                 |
|-------------------|-------------|-------------------------------------------------------------------------|
| Isolation Forest  | Multivariate| Unusual combinations of returns, volatility, volume ratio, price range |
| Z-score           | Univariate  | Daily returns > 2.5 standard deviations from the mean                  |
| Volume spike      | Threshold   | Volume > 2.5× the 10-day moving average                                |

Isolation Forest is used as the primary method because it handles multivariate feature spaces
without assuming an underlying distribution, which is important for non-stationary financial data.
Z-score and volume spike detection are kept as complementary methods because they are fast,
interpretable, and catch edge cases the unsupervised model might miss with low contamination settings.

## Monitored Tickers

AAPL, TSLA, MSFT, AMZN, GOOGL — configurable in `src/config.py`.

## Stack

Python · Pandas · NumPy · SQLite · scikit-learn · Streamlit · Plotly · yfinance

