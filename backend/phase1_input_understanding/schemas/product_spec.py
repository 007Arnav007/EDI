# backend/phase1_input_understanding/schemas/product_spec.py
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class ProductSpecRequest(BaseModel):
    prompt: str = Field(..., description="Client natural-language prompt describing the product and goals")
    domain: Optional[str] = Field(None, description="Domain: eCommerce / Medical / Education / Automobile / Industrial / etc.")
    image_urls: Optional[List[str]] = Field(None, description="Optional remote image URLs")
    image_summaries: Optional[List[Dict[str, Any]]] = Field(None, description="Optional precomputed image analysis summaries")


class DetectedObject(BaseModel):
    label: str
    confidence: float


class ShapeProperties(BaseModel):
    bounding_box: Optional[List[int]] = None
    aspect_ratio: Optional[float] = None
    estimated_dimensions: Optional[List[float]] = None  # approximate x,y,z in meters if available


class ImageAnalysisSummary(BaseModel):
    file_id: Optional[str] = None
    detected_objects: List[DetectedObject] = []
    dominant_colors: List[str] = []
    materials: List[str] = []
    shape_properties: Optional[ShapeProperties] = None
    viewpoint_quality: Optional[str] = None  # low/medium/high


class ProductSpecBuilder:
    """Builder class for constructing product specifications."""
    def __init__(self):
        pass

    def build(self, request: ProductSpecRequest) -> Dict[str, Any]:
        """Build a product spec from a request."""
        return {
            "prompt": request.prompt,
            "domain": request.domain,
            "image_urls": request.image_urls,
            "image_summaries": request.image_summaries,
        }


class ProductSpecResponse(BaseModel):
    product_type: str
    sub_type: Optional[str]
    materials: List[str] = []
    colors: List[str] = []
    domain: Optional[str]
    marketing_features: List[str] = []
    required_3d_method: Optional[str]
    interactions: List[str] = []
    animations: List[str] = []
    environment: Optional[str]
    lighting: Optional[str]
    image_summaries: List[ImageAnalysisSummary] = []
    metadata: Dict[str, Any] = {}
 
