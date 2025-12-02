# backend/phase3_webpage_generator/builder/map_json_to_ui.py
def map_spec_to_ui(product_spec: dict):
    """
    Converts ProductSpec fields into UI metadata.
    Expand this later to fully customize UI generation.
    """
    return {
        "title": product_spec.get("product_type","Product"),
        "environment": product_spec.get("environment","studio"),
        "features": product_spec.get("marketing_features",[])
    }
 
