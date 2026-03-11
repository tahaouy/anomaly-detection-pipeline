# anomaly-detection-pipeline

Added multi-method anomaly detection: Isolation Forest, Z-score, volume spikes.

## Install

```bash
pip install -r requirements.txt
```

## Detection methods

**Isolation Forest** — trained on 4 features (returns, volatility, volume_ratio, price_range).
Handles multivariate outliers without distribution assumptions.

**Z-score** — flags days where |z| > 2.5 on daily returns. Fast, interpretable.

**Volume spikes** — triggers when volume exceeds 2.5x the 10-day moving average.

## Usage

```python
from src.database import initialize_db, load_stock_data
from src.preprocessor import clean_data, compute_features
from src.detector import run_detection
from src.alerting import print_alerts

initialize_db()
data = load_stock_data()
features = compute_features(data)
run_detection(features)
print_alerts()
```
