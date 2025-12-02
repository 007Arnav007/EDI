# backend/phase5_analytics_engine/server/websocket_server.py
from starlette.applications import Starlette
from starlette.websockets import WebSocket
from starlette.routing import WebSocketRoute
import json
from models import RawEventStore

clients = set()

async def ws_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.add(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                payload = json.loads(data)
            except:
                payload = {"raw": data}
            # payload expected: { type: "event" | "batch", ... }
            if payload.get("type") == "event":
                RawEventStore.store(payload.get("event"))
            elif payload.get("type") == "batch":
                for e in payload.get("events", []):
                    RawEventStore.store(e)
            # optional: broadcast or ack
            await websocket.send_text(json.dumps({"status":"ok"}))
    except Exception:
        pass
    finally:
        clients.discard(websocket)

websocket_app = Starlette(routes=[WebSocketRoute("/", ws_endpoint)])
 
