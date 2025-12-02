# backend/phase6_integration/api_gateway/health.py
import asyncio
import httpx

async def health_check(service_map: dict):
    results = {}
    async with httpx.AsyncClient(timeout=2.0) as client:
        for name, base in service_map.items():
            try:
                r = await client.get(f"{base}/healthz")
                results[name] = {"status": "ok", "code": r.status_code}
            except Exception as e:
                results[name] = {"status": "down", "error": str(e)}
    return results
