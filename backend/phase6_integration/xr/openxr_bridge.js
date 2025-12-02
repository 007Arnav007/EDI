# backend/phase6_integration/xr/openxr_bridge.py
import json
import os

HEADSET_MAP_FILE = os.path.join(os.path.dirname(__file__), "headset_mappings.json")

def get_headset_mappings():
    with open(HEADSET_MAP_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_openxr_hint(scene_metadata: dict, target_headset: str = "meta_quest"):
    """
    Returns a JSON hint file describing:
    - controller mappings
    - preferred interaction handlers
    - recommended asset LOD and recommended AR distance
    """
    mappings = get_headset_mappings().get(target_headset, {})
    hint = {
        "target_headset": target_headset,
        "mappings": mappings,
        "scene_recommendations": {
            "recommended_ar_distance": scene_metadata.get("recommended_ar_distance", 1.2),
            "max_polycount": scene_metadata.get("polycount", 50000)
        }
    }
    return hint
 
