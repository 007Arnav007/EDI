# backend/phase5_analytics_engine/server/utils.py
import uuid
def make_session_id():
    return str(uuid.uuid4())
