# backend/phase5_analytics_engine/server/models.py
import os
import json
from typing import Dict, Any
from datetime import datetime

MONGO_URI = os.environ.get("MONGODB_URI")
RAW_EVENTS_FILE = os.environ.get("RAW_EVENTS_FILE", "/storage/analytics/raw_events.ndjson")

class RawEventStore:
    @staticmethod
    def store(event: Dict[str, Any]):
        # Attempt MongoDB if available
        if MONGO_URI:
            try:
                from pymongo import MongoClient
                client = MongoClient(MONGO_URI)
                db = client.get_default_database()
                db.raw_events.insert_one(event)
                client.close()
                return
            except Exception as e:
                # fallback to file
                pass
        # Fallback: append to NDJSON file
        os.makedirs(os.path.dirname(RAW_EVENTS_FILE), exist_ok=True)
        with open(RAW_EVENTS_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(event) + "\n")

# Placeholder functions for aggregated write to Postgres (ETL writes there)
def write_aggregate_to_postgres(row: Dict[str,Any]):
    # TODO: use psycopg2 / SQLAlchemy to upsert aggregates
    return
