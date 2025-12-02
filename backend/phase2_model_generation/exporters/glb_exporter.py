# backend/phase2_model_generation/exporters/glb_exporter.py
from typing import Dict, Any
import subprocess
import os

def compress_glb(input_path: str, output_path: str, draco_level: int = 7) -> Dict[str, Any]:
    """
    Compress GLB using gltf-pipeline (node) or other tools.
    This function expects gltf-pipeline to be installed or available in PATH.
    """
    # Example using gltf-pipeline:
    # gltf-pipeline -i input.glb -o output.glb -d
    try:
        cmd = ["gltf-pipeline", "-i", input_path, "-o", output_path, "-d"]
        subprocess.run(cmd, check=True)
        return {"status": "ok", "output": output_path}
    except Exception as e:
        return {"status": "error", "error": str(e)}
 
