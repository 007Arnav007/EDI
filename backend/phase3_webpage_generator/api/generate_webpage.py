# backend/phase3_webpage_generator/api/generate_webpage.py
from builder.generate_page import generate_page_structure
from builder.generate_components import generate_react_components

def generate_full_page(product_spec: dict, model_assets: dict):
    """
    Main orchestrator:
    1) Map ProductSpec -> UI config
    2) Generate Next.js page file
    3) Generate R3F viewer + UI Panel components
    4) Return paths for frontend to pick up
    """
    page_id, page_path = generate_page_structure(product_spec, model_assets)
    components = generate_react_components(page_id, product_spec, model_assets)
    return {
        "page_id": page_id,
        "page_path": page_path,
        "components": components,
        "status": "ok"
    }
 
