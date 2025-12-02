# backend/phase5_analytics_engine/server/main.py
from fastapi import FastAPI
import uvicorn
from ingestion_api import router as ingestion_router
from websocket_server import websocket_app

app = FastAPI(title="Phase5 - Analytics Engine", version="0.1")
app.include_router(ingestion_router, prefix="/analytics")

# Mount websocket via ASGI
# websocket_app is a Starlette app from websocket_server
app.mount("/ws", websocket_app)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8005, reload=True)

