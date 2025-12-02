# backend/phase2_model_generation/preprocess/quality_check.py
import cv2
import numpy as np
from typing import Dict, Any
from PIL import Image
import io

class ImageQualityChecker:
    def __init__(self, blur_thresh: float = 100.0):
        self.blur_thresh = blur_thresh

    def score_image(self, image_bytes: bytes) -> Dict[str, Any]:
        """
        Returns: { blur_score, brightness, contrast, recommend_retake (bool) }
        """
        try:
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            np_img = np.array(img)
            gray = cv2.cvtColor(np_img, cv2.COLOR_RGB2GRAY)
            fm = cv2.Laplacian(gray, cv2.CV_64F).var()
            blur_score = float(fm)
            brightness = float(np.mean(np_img))
            contrast = float(np.std(np_img))
            recommend = blur_score < self.blur_thresh or brightness < 30 or brightness > 230
            return {"blur_score": blur_score, "brightness": brightness, "contrast": contrast, "recommend_retake": recommend}
        except Exception as e:
            return {"error": str(e), "recommend_retake": True}
 
