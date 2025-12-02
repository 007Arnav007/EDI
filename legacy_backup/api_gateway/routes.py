# backend/phase6_integration/api_gateway/routes.py
from fastapi import FastAPI, Request, HTTPException
import httpx
import json
from fastapi.responses import JSONResponse

def register_routes(app: FastAPI, service_map: dict):
    @app.post("/api/product/create")
    async def create_product(req: Request):
        payload = await req.json()
        # forward to Phase1 generate_product_spec
        dest = f"{service_map['phase1']}/generate_product_spec"
        async with httpx.AsyncClient() as client:
            r = await client.post(dest, json=payload)
            return JSONResponse(status_code=r.status_code, content=r.json())

    @app.post("/api/model/generate")
    async def generate_model(req: Request):
        payload = await req.json()
        # forward to Phase2 /3d/generate
        dest = f"{service_map['phase2']}/3d/generate"
        async with httpx.AsyncClient() as client:
            r = await client.post(dest, json=payload)
            return JSONResponse(status_code=r.status_code, content=r.json())

    @app.post("/api/webpage/build")
    async def build_webpage(req: Request):
        payload = await req.json()
        dest = f"{service_map['phase3']}/webpage/generate"
        async with httpx.AsyncClient() as client:
            r = await client.post(dest, json=payload)
            return JSONResponse(status_code=r.status_code, content=r.json())

    @app.post("/api/interaction/register")
    async def interaction_register(req: Request):
        payload = await req.json()
        dest = f"{service_map['phase4']}/interaction/register"
        async with httpx.AsyncClient() as client:
            # if service doesn't expose register, forward to Phase4 API (optional)
            try:
                r = await client.post(dest, json=payload)
                return JSONResponse(status_code=r.status_code, content=r.json())
            except Exception:
                # fallback: store locally or proxy to analytics
                return JSONResponse({"ok": True, "note": "forwarding failed; fallback accepted"})

    @app.get("/api/analytics/summary/{product_id}")
    async def analytics_summary(product_id: str):
        dest = f"{service_map['phase5']}/analytics/summary/{product_id}"
        async with httpx.AsyncClient() as client:
            try:
                r = await client.get(dest)
                return JSONResponse(status_code=r.status_code, content=r.json())
            except Exception as e:
                return JSONResponse({"error": "analytics service unreachable", "detail": str(e)}, status_code=502)
