from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

from router import SERVICE_MAP

app = FastAPI(title="AI AR/VR Gateway", version="1.0.0")


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "running", "services": list(SERVICE_MAP.keys())}


@app.post("/pipeline/run")
async def run_pipeline(payload: dict):
    """
    Orchestrates:
    Phase1 → Phase2 → Phase3 → Phase4 prep
    """

    async with httpx.AsyncClient(timeout=120) as client:

        # ---- Phase 1 ----
        phase1 = await client.post(
            f"{SERVICE_MAP['phase1']}/process", json=payload
        )

        if phase1.status_code != 200:
            raise HTTPException(500, "Phase1 failed")

        # ---- Phase 2 ----
        phase2 = await client.post(
            f"{SERVICE_MAP['phase2']}/generate-model",
            json=phase1.json()
        )

        if phase2.status_code != 200:
            raise HTTPException(500, "Phase2 failed")

        # ---- Phase 3 ----
        phase3 = await client.post(
            f"{SERVICE_MAP['phase3']}/build-page",
            json=phase2.json()
        )

        if phase3.status_code != 200:
            raise HTTPException(500, "Phase3 failed")

    return {
        "success": True,
        "product_url": phase3.json().get("page_url"),
        "result": phase3.json()
    }
