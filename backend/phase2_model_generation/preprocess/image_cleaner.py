# backend/phase2_model_generation/preprocess/image_cleaner.py
from typing import Tuple
from PIL import Image, ImageOps
import io

def auto_exposure_correct(image_bytes: bytes) -> bytes:
    """
    Apply histogram equalization/CLAHE style exposure correction using Pillow.
    Return corrected image bytes (JPEG).
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    # Simple auto-contrast + equalize
    img = ImageOps.autocontrast(img)
    img = ImageOps.equalize(img)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=92)
    return buf.getvalue()
 
