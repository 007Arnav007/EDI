# backend/phase5_analytics_engine/server/ml/insights_engine.py
import os
import json
from clustering import simple_cluster, detect_anomalies

INSIGHTS_FILE = os.environ.get("INSIGHTS_FILE", "/storage/analytics/insights.json")

class InsightsEngine:
    @staticmethod
    def run_periodic_insights():
        # In production: query aggregates from Postgres, run models, update dashboard artifacts
        # Placeholder: run simple synthetic clustering over recent events file if available
        try:
            clusters = simple_cluster()  # returns dict
            anomalies = detect_anomalies()
            insights = {
                "clusters": clusters,
                "anomalies": anomalies,
                "generated_at": __import__("datetime").datetime.utcnow().isoformat()
            }
            os.makedirs(os.path.dirname(INSIGHTS_FILE), exist_ok=True)
            with open(INSIGHTS_FILE, "w", encoding="utf-8") as f:
                f.write(json.dumps(insights, indent=2))
            print("Insights written to", INSIGHTS_FILE)
            return insights
        except Exception as e:
            print("Insights engine error:", e)
            return {}
 
