from src.fetcher import fetch_all
from src.preprocessor import clean_data, compute_features
from src.database import initialize_db, store_stock_data
from src.detector import run_detection
from src.alerting import print_alerts


def run_pipeline():
    print("[pipeline] initializing db...")
    initialize_db()

    print("[pipeline] fetching data...")
    raw = fetch_all()
    if raw.empty:
        print("[pipeline] no data returned, aborting.")
        return

    print(f"[pipeline] {len(raw)} rows fetched. cleaning...")
    clean = clean_data(raw)

    print("[pipeline] storing to db...")
    store_stock_data(clean)

    print("[pipeline] computing features...")
    features = compute_features(clean)
    if features.empty:
        print("[pipeline] not enough data for features.")
        return

    print("[pipeline] running detection...")
    anomalies = run_detection(features)
    print(f"[pipeline] done. {len(anomalies)} anomalies flagged.")
    print_alerts()


if __name__ == "__main__":
    run_pipeline()
