from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.phase1_input_understanding.router import router


app = FastAPI(
    title="Phase 1 - Input Understanding",
    version="1.0.0",
    description="Phase 1 service"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the router
app.include_router(router, prefix="/api")

@app.get("/")
def home():
    return {"status": "Phase 1 - Input Understanding running 🚀"}
