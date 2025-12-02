# backend/phase1_input_understanding/vision/image_analyzer.py
from typing import List, Dict, Any
from PIL import Image
import io
import numpy as np
import cv2

# NOTE: this file provides placeholder image analysis functions.
# Replace internals with CLIP/BLIP-2/SAM/MiDaS pipelines for production.

class ImageAnalyzer:
    def __init__(self):
        pass

    def analyze_single(self, image_bytes: bytes) -> Dict[str, Any]:
        """
        Basic analysis pipeline:
         - compute dominant color
         - basic contour/shape info using OpenCV
         - placeholder object detections (empty)
        """
        try:
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            np_img = np.array(img)
            h, w = np_img.shape[:2]
            dominant_color = self._dominant_colors(np_img, k=3)
            contour_info = self._shape_analysis(np_img)
            return {
                "detected_objects": [],  # placeholder, integrate YOLO/CLIP later
                "dominant_colors": dominant_color,
                "materials": [],  # placeholder: integrate material classifier
                "shape_properties": {
                    "width": w,
                    "height": h,
                    "contour_summary": contour_info
                },
                "viewpoint_quality": "medium"
            }
        except Exception as ex:
            return {"error": str(ex)}

    def analyze_images(self, images_bytes: List[bytes]) -> Dict[str, Any]:
        summaries = []
        for idx, b in enumerate(images_bytes):
            s = self.analyze_single(b)
            s["file_id"] = f"image_{idx}"
            summaries.append(s)
        # simple fusion: aggregate dominant colors
        all_colors = []
        for s in summaries:
            for c in s.get("dominant_colors", []):
                if c not in all_colors:
                    all_colors.append(c)
        return {
            "image_summaries": summaries,
            "dominant_colors_agg": all_colors,
            "viewpoint_coverage_quality": "medium"
        }

    def _dominant_colors(self, np_img: np.ndarray, k: int = 3):
        # resize small for kmeans
        img_small = cv2.resize(np_img, (100, 100)).reshape(-1, 3)
        img_small = np.float32(img_small)
        # kmeans
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
        _, labels, centers = cv2.kmeans(img_small, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
        centers = np.uint8(centers)
        # convert to hex
        hex_colors = [f"#{c[0]:02x}{c[1]:02x}{c[2]:02x}" for c in centers.tolist()]
        return hex_colors

    def _shape_analysis(self, np_img: np.ndarray):
        gray = cv2.cvtColor(np_img, cv2.COLOR_RGB2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edged = cv2.Canny(blurred, 50, 150)
        contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        # return basic stats
        areas = [int(cv2.contourArea(c)) for c in contours]
        areas_sorted = sorted(areas, reverse=True)[:5]
        return {"num_contours": len(contours), "top_contour_areas": areas_sorted}
 
