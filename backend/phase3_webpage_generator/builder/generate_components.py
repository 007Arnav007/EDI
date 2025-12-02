# backend/phase3_webpage_generator/builder/generate_components.py
import os
from templates.viewer_template import VIEWER_TEMPLATE
from templates.ui_panel_template import UI_PANEL_TEMPLATE
from templates.env_selector_template import ENV_SELECTOR_TEMPLATE

COMPONENTS_DIR = "../../frontend/nextjs-app/components/generated"

def generate_react_components(page_id: str, product_spec: dict, model_assets: dict):
    os.makedirs(COMPONENTS_DIR, exist_ok=True)

    viewer_file = f"Viewer_{page_id}.jsx"
    ui_file = f"UIPanel_{page_id}.jsx"
    env_file = f"EnvSelector_{page_id}.jsx"

    # Render Viewer component
    viewer_content = VIEWER_TEMPLATE.format(
        MODEL_PATH=model_assets.get("model_glb","/models/default.glb")
    )
    with open(os.path.join(COMPONENTS_DIR, viewer_file), "w") as f:
        f.write(viewer_content)

    # Render UI Panel
    ui_panel_content = UI_PANEL_TEMPLATE.format(
        PRODUCT_NAME=product_spec.get("product_type","Product"),
        FEATURES=", ".join(product_spec.get("marketing_features",[]))
    )
    with open(os.path.join(COMPONENTS_DIR, ui_file), "w") as f:
        f.write(ui_panel_content)

    # Render environment selector
    env_selector_content = ENV_SELECTOR_TEMPLATE
    with open(os.path.join(COMPONENTS_DIR, env_file), "w") as f:
        f.write(env_selector_content)

    return {
        "viewer_component": viewer_file,
        "ui_panel_component": ui_file,
        "env_selector_component": env_file
    }
 
