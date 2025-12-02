# backend/phase1_input_understanding/utils/helpers.py
import base64
from typing import Tuple
from PIL import Image
import io

def bytes_to_pil(image_bytes: bytes) -> Image.Image:
    return Image.open(io.BytesIO(image_bytes)).convert("RGB")

def pil_to_base64(img: Image.Image, fmt: str = "PNG") -> str:
    buff = io.BytesIO()
    img.save(buff, format=fmt)
    b64 = base64.b64encode(buff.getvalue()).decode("utf-8")
    return f"data:image/{fmt.lower()};base64,{b64}"

