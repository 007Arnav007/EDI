# backend/phase3_webpage_generator/builder/generate_page.py
import os
import uuid
from templates.next_page_template import NEXT_PAGE_TEMPLATE

FRONTEND_PAGES_DIR = "../../frontend/nextjs-app/pages"

def generate_page_structure(product_spec: dict, model_assets: dict):
    """
    Creates a Next.js page dynamically using templates.
    """
    page_id = str(uuid.uuid4())[:8]
    filename = f"product_{page_id}.js"
    target_path = os.path.join(FRONTEND_PAGES_DIR, filename)

    os.makedirs(os.path.dirname(target_path), exist_ok=True)

    rendered = NEXT_PAGE_TEMPLATE.format(
        PAGE_ID=page_id,
        PRODUCT_TITLE=product_spec.get("product_type","Product"),
        MODEL_PATH=model_assets.get("model_glb","/models/default.glb"),
        ENV_DEFAULT=product_spec.get("environment","studio")
    )

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(rendered)

    return page_id, target_path

