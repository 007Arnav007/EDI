# backend/phase6_integration/api_gateway/middleware.py
from fastapi import Request
import time
from starlette.middleware.base import BaseHTTPMiddleware

class SimpleLoggerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        elapsed = (time.time() - start) * 1000
        print(f"{request.method} {request.url.path} -> {response.status_code} ({elapsed:.1f}ms)")
        return response
