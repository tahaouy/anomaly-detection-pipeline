# anomaly-detection-pipeline

Setting up project structure and basic data fetching module.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```python
from src.fetcher import fetch_all

data = fetch_all()
print(data["AAPL"].head())
```
