# backend/phase5_analytics_engine/server/ingestion_api.py
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict, Any
import datetime
import os
import json
from models import RawEventStore

router = APIRouter()

class TrackEvent(BaseModel):
    session_id: str = None
    event_type: str
    part: str = None
    value: float = None
    timestamp: str = None
    extra: Dict[str, Any] = None

@router.post("/track")
async def track(evt: TrackEvent):
    e = evt.dict()
    if not e.get("timestamp"):
        e["timestamp"] = datetime.datetime.utcnow().isoformat()
    RawEventStore.store(e)
    return JSONResponse({"ok": True})

@router.post("/track/batch")
async def track_batch(request: Request):
    payload = await request.json()
    if not isinstance(payload, list):
        raise HTTPException(status_code=400, detail="Expected list of events")
    for e in payload:
        if "timestamp" not in e:
            e["timestamp"] = datetime.datetime.utcnow().isoformat()
        RawEventStore.store(e)
    return JSONResponse({"ok": True, "received": len(payload)})
 
