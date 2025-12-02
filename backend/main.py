from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import phase routers
from backend.phase1_input_understanding.router import router as phase1_router
from backend.phase2_model_generation.router import router as phase2_router
from backend.phase3_webpage_generator.router import router as phase3_router
from backend.phase4_interaction_engine.router import router as phase4_router
from backend.phase5_analytics_engine.router import router as phase5_router

app = FastAPI(
    title="AI AR/VR Marketing Generator Backend",
    version="1.0.0",
    description="Unified backend for all modules"
)

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For now allow all, later restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend is running successfully 🚀"}

@app.get("/health")
def health():
    return {
        "status": "All phases operational",
        "phases": [
            "Phase 1 - Input Understanding",
            "Phase 2 - 3D Model Generation",
            "Phase 3 - Webpage Generator",
            "Phase 4 - Interaction Engine",
            "Phase 5 - Analytics Engine"
        ]
    }

# Register phase routes
app.include_router(phase1_router, prefix="/phase1", tags=["Phase 1"])
app.include_router(phase2_router, prefix="/phase2", tags=["Phase 2"])
app.include_router(phase3_router, prefix="/phase3", tags=["Phase 3"])
app.include_router(phase4_router, prefix="/phase4", tags=["Phase 4"])
app.include_router(phase5_router, prefix="/phase5", tags=["Phase 5"])
