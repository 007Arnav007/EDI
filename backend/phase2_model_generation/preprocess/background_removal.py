# backend/phase2_model_generation/preprocess/background_removal.py
from PIL import Image
import io
import numpy as np

def naive_background_remove(image_bytes: bytes, threshold: int = 240) -> bytes:
    """
    Very naive background removal: convert to RGBA and make near-white transparent.
    Not a replacement for SAM. Returns PNG bytes.
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGBA")
    data = np.array(img)
    r,g,b,a = data.T
    # white-ish mask
    white_areas = (r > threshold) & (g > threshold) & (b > threshold)
    data[...,3][white_areas.T] = 0
    out = Image.fromarray(data)
    buf = io.BytesIO()
    out.save(buf, format="PNG")
    return buf.getvalue()
 
