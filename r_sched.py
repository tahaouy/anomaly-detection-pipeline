import time
import schedule
from src.pipeline import run_pipeline
from src.config import FETCH_INTERVAL_SECONDS

def job():
    print("[scheduler] starting pipeline run...")
    run_pipeline()

schedule.every(FETCH_INTERVAL_SECONDS).seconds.do(job)
print(f"[scheduler] will run every {FETCH_INTERVAL_SECONDS}s. Starting first run now.")
job()

while True:
    schedule.run_pending()
    time.sleep(60)