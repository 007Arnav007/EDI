# backend/phase5_analytics_engine/server/ml/clustering.py
from sklearn.cluster import KMeans
import numpy as np
import os
import json

RAW_EVENTS_FILE = os.environ.get("RAW_EVENTS_FILE", "/storage/analytics/raw_events.ndjson")

def _load_features_from_raw(n=500):
    # crude synthetic features: event counts per minute per session (placeholder)
    if not os.path.exists(RAW_EVENTS_FILE):
        return np.random.rand(50, 3)
    rows = []
    with open(RAW_EVENTS_FILE, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i >= n: break
            try:
                e = json.loads(line)
                # Example features: length of event_type, has_part, random value
                a = len(e.get("event_type",""))
                b = 1 if e.get("part") else 0
                c = len(str(e.get("session_id") or "")) % 5
                rows.append([a,b,c])
            except:
                continue
    if not rows:
        return np.random.rand(50,3)
    return np.array(rows)

def simple_cluster(k=3):
    X = _load_features_from_raw()
    k = min(k, max(2, X.shape[0]//5))
    model = KMeans(n_clusters=k, random_state=0)
    labels = model.fit_predict(X)
    hist = {str(i): int((labels==i).sum()) for i in range(len(set(labels)))}
    return {"k": k, "counts": hist}
    
def detect_anomalies():
    # tiny placeholder: return empty or random anomalies
    return []
 
