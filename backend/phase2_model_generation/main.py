# backend/phase2_model_generation/main.py
import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
from preprocess.quality_check import ImageQualityChecker
from reconstruction.single_image_reconstruction import generate_from_single_image
from reconstruction.colmap_pipeline import run_colmap_pipeline
from text_to_3d.shap_e_wrapper import generate_text_to_3d

app = FastAPI(title="Phase2 - 3D Model Generation Service", version="0.1")

qc = ImageQualityChecker()

# In-memory job store for this stub
JOB_STORE: Dict[str, Dict[str, Any]] = {}

class GenerateRequest(BaseModel):
    product_spec: Dict[str, Any]
    image_urls: Optional[List[str]] = None
    mode: Optional[str] = None  # "auto" | "nerf" | "single" | "text_to_3d"
    options: Optional[Dict[str, Any]] = None

@app.post("/3d/generate")
async def generate_3d(req: GenerateRequest, background_tasks: BackgroundTasks):
    """
    Kick off 3D generation job (async worker simulated).
    """
    job_id = str(uuid.uuid4())
    JOB_STORE[job_id] = {"status": "queued", "detail": None}
    # In a real service we would enqueue a job to GPU worker; here run synchronously in background
    background_tasks.add_task(_process_job, job_id, req.dict())
    return {"job_id": job_id, "status": "accepted"}

@app.get("/3d/status/{job_id}")
async def get_status(job_id: str):
    job = JOB_STORE.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

def _process_job(job_id: str, payload: Dict[str, Any]):
    try:
        JOB_STORE[job_id]["status"] = "running"
        spec = payload.get("product_spec", {})
        mode = payload.get("mode") or spec.get("required_3d_method") or "auto"
        image_urls = payload.get("image_urls") or []
        # Placeholder strategy selection
        if mode == "nerf" or (mode == "auto" and len(image_urls) >= 6):
            # In production: call COLMAP -> Nerf -> mesh extraction
            out = run_colmap_pipeline(image_urls=image_urls, product_spec=spec)
        elif mode == "single" or (mode == "auto" and len(image_urls) <= 3):
            # single-image pipeline
            out = generate_from_single_image(image_urls=image_urls, product_spec=spec)
        elif mode == "text_to_3d":
            out = generate_text_to_3d(prompt=spec.get("metadata", {}).get("nlp_raw", {}).get("prompt", ""), product_spec=spec)
        else:
            # fallback: single image or text
            out = generate_from_single_image(image_urls=image_urls, product_spec=spec)

        JOB_STORE[job_id]["status"] = "finished"
        JOB_STORE[job_id]["detail"] = out
    except Exception as e:
        JOB_STORE[job_id]["status"] = "failed"
        JOB_STORE[job_id]["detail"] = {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8002, reload=True)
 
