# anomaly-detection-pipeline

Added SQLite storage and preprocessing pipeline.

## Install

```bash
pip install -r requirements.txt
```

## Components

- `src/fetcher.py` — downloads OHLCV data from Yahoo Finance with retry logic
- `src/database.py` — stores and retrieves price data from SQLite
- `src/preprocessor.py` — cleans data, engineers features (returns, volatility, volume ratio)

## Quick start

```python
from src.fetcher import fetch_all
from src.preprocessor import clean_data, compute_features
from src.database import initialize_db, store_stock_data

initialize_db()
raw = fetch_all()
clean = clean_data(raw)
store_stock_data(clean)
features = compute_features(clean)
print(features.head())
```
