from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, Optional, List

from backend.phase1_input_understanding.nlp.intent_classifier import NLPClassifier
from backend.phase1_input_understanding.vision.image_analyzer import ImageAnalyzer
from backend.phase1_input_understanding.schemas.product_spec import ProductSpecBuilder

router = APIRouter()

# Initialize services
nlp_classifier = NLPClassifier
image_analyzer = ImageAnalyzer()
spec_builder = ProductSpecBuilder()


class Phase1Request(BaseModel):
    prompt: str
    domain: Optional[str] = None
    image_urls: Optional[List[str]] = None


@router.post("/analyze")
async def analyze_input(request: Phase1Request):
    """
    Phase 1: Analyze user input and extract product specifications.
    """
    try:
        # Classify intent
        intent_result = nlp_classifier(request.prompt)
        
        # Build product spec
        spec = spec_builder.build({
            "prompt": request.prompt,
            "domain": request.domain or intent_result.get("intent"),
            "image_urls": request.image_urls
        })
        
        return {
            "status": "success",
            "intent": intent_result,
            "product_spec": spec
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


@router.get("/health")
async def health():
    """Health check endpoint for Phase 1."""
    return {"status": "Phase 1 - Input Understanding is running"}
