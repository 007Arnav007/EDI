# backend/phase6_integration/api_gateway/main.py
from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.responses import JSONResponse, PlainTextResponse
import httpx
import os
from routes import register_routes
from health import health_check

app = FastAPI(title="API Gateway (Phase 6)", version="0.1")

# Simple service discovery via env / config file
SERVICE_MAP = {
    "phase1": os.environ.get("PHASE1_URL", "http://phase1:8001"),
    "phase2": os.environ.get("PHASE2_URL", "http://phase2:8002"),
    "phase3": os.environ.get("PHASE3_URL", "http://phase3:8003"),
    "phase4": os.environ.get("PHASE4_URL", "http://phase4:8004"),
    "phase5": os.environ.get("PHASE5_URL", "http://phase5:8005"),
}

@app.on_event("startup")
async def startup_event():
    # optional: warm health checks
    health = await health_check(SERVICE_MAP)
    app.state.service_map = SERVICE_MAP
    app.state.health = health

# Register route helpers
register_routes(app, SERVICE_MAP)

@app.get("/healthz")
async def healthz():
    return JSONResponse({"status": "ok", "services": app.state.health})

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse({"error": str(exc.detail)}, status_code=exc.status_code)

# Simple root
@app.get("/")
async def root():
    return PlainTextResponse("API Gateway for AI-ARVR Marketing Generator - FastAPI Gateway")

# Transparent proxy helper (for debugging)
@app.api_route("/proxy/{service}/{path:path}", methods=["GET","POST","PUT","DELETE","PATCH"])
async def proxy(service: str, path: str, request: Request):
    base = SERVICE_MAP.get(service)
    if not base:
        raise HTTPException(status_code=404, detail="Service not found")
    url = f"{base}/{path}"
    async with httpx.AsyncClient() as client:
        try:
            body = await request.body()
            headers = {k:v for k,v in request.headers.items() if k.lower() != "host"}
            res = await client.request(request.method, url, content=body, headers=headers, params=request.query_params)
            return Response(content=res.content, status_code=res.status_code, headers=res.headers)
        except Exception as e:
            raise HTTPException(status_code=502, detail=str(e))
