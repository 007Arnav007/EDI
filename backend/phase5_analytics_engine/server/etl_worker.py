# backend/phase5_analytics_engine/server/etl_worker.py
import time
import os
import json
from models import RAW_EVENTS_FILE, RawEventStore, write_aggregate_to_postgres
from ml.insights_engine import InsightsEngine

POLL_INTERVAL = int(os.environ.get("ETL_POLL_INTERVAL", "10"))

def process_event(e):
    # minimal example: aggregate counts by event_type per product/session
    # In production implement session stitching, deduplication, enrichment
    event_type = e.get("event_type", "unknown")
    product_id = e.get("extra", {}).get("product_id") or e.get("product_id") or "unknown"
    # write aggregate (stub)
    write_aggregate_to_postgres({"product_id": product_id, "event_type": event_type, "count": 1})

def worker_loop():
    print("ETL worker started. Polling for raw events...")
    while True:
        # If using NDJSON file:
        if os.path.exists(RAW_EVENTS_FILE):
            with open(RAW_EVENTS_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
            if lines:
                # process and truncate file
                for line in lines:
                    try:
                        e = json.loads(line)
                        process_event(e)
                    except:
                        continue
                # clear file after processing
                open(RAW_EVENTS_FILE, "w").close()
        # TODO: process from Mongo if configured
        # Run ML insights periodically
        InsightsEngine.run_periodic_insights()
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    worker_loop()

