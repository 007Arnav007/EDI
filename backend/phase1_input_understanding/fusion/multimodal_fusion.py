# backend/phase1_input_understanding/fusion/multimodal_fusion.py
from typing import Dict, Any
from schemas.product_spec import ProductSpecResponse, ImageAnalysisSummary, DetectedObject, ShapeProperties
import copy

class MultimodalFusion:
    def __init__(self):
        pass

    def fuse(self, nlp_output: Dict[str,Any], image_summary: Dict[str,Any], domain: str = None) -> Dict[str,Any]:
        """
        Combine NLP & image outputs into ProductSpec JSON.
        This is a safe, deterministic fusion algorithm that can be replaced with learned fusion later.
        """
        product_type = nlp_output.get("product_type", "generic_product")
        marketing_features = nlp_output.get("requested_features", [])
        colors = nlp_output.get("prominent_attributes_from_text", {}).get("colors", [])
        materials = []
        interactions = []
        animations = []
        environment = "studio"
        lighting = "three_point_soft"
        required_3d_method = "nerf"  # default suggestion

        # If image data provided, augment
        image_summaries = []
        if image_summary.get("image_summaries"):
            for s in image_summary["image_summaries"]:
                # map to schema
                ia = ImageAnalysisSummary(
                    file_id = s.get("file_id"),
                    detected_objects = [DetectedObject(label=d.get("label","unknown"), confidence=d.get("confidence",0.0)) for d in s.get("detected_objects", [])],
                    dominant_colors = s.get("dominant_colors", []),
                    materials = s.get("materials", []),
                    shape_properties = ShapeProperties(**(s.get("shape_properties") or {})),
                    viewpoint_quality = s.get("viewpoint_quality")
                )
                image_summaries.append(ia.dict())
                # aggregate colors/materials
                for c in s.get("dominant_colors", []):
                    if c not in colors:
                        colors.append(c)
                for m in s.get("materials", []):
                    if m not in materials:
                        materials.append(m)

        # If domain suggests eCommerce or try-on, set methods and interactions
        if domain and domain.lower() in ["ecommerce", "e-commerce", "retail"]:
            interactions.extend(["rotate", "zoom", "add_to_cart_cta"])
            required_3d_method = required_3d_method or "nerf"
        if "try-on" in marketing_features or product_type in ["shoe", "glasses", "watch"]:
            interactions.append("try-on")
            required_3d_method = "single_image_mesh" if len(image_summaries) < 4 else "nerf"
        if "exploded_view" in marketing_features:
            animations.append("exploded_view")

        # default interactions if none
        if not interactions:
            interactions = marketing_features if marketing_features else ["rotate", "zoom"]

        # Package metadata
        metadata = {
            "nlp_raw": nlp_output,
            "image_summary_note": "image_summaries included" if image_summaries else "no images analyzed"
        }

        spec = {
            "product_type": product_type,
            "sub_type": nlp_output.get("sub_type"),
            "materials": materials,
            "colors": colors,
            "domain": domain,
            "marketing_features": marketing_features,
            "required_3d_method": required_3d_method,
            "interactions": interactions,
            "animations": animations,
            "environment": environment,
            "lighting": lighting,
            "image_summaries": image_summaries,
            "metadata": metadata
        }

        # Validate via Pydantic schema by attempting parse
        return ProductSpecResponse.parse_obj(spec).dict()
 
