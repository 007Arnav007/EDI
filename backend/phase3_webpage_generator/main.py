# backend/phase3_webpage_generator/main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import uvicorn
from api.generate_webpage import generate_full_page
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(title="Phase3 - Webpage Generator", version="0.1")

class PageGenRequest(BaseModel):
    product_spec: Dict[str, Any]
    model_assets: Dict[str, Any]  # paths to GLB/USDZ/LOD/thumbnail


@app.post("/webpage/generate")
async def generate_webpage(req: PageGenRequest):
    try:
        page_info = generate_full_page(req.product_spec, req.model_assets)
        return JSONResponse(content=page_info)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8003, reload=True)
