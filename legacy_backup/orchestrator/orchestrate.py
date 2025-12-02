# backend/phase6_integration/orchestrator/orchestrate.py
import requests
import time
import os

GATEWAY = os.environ.get("API_GATEWAY_URL", "http://api-gateway:8000")

def run_full_pipeline(prompt, domain=None, image_urls=None):
    # 1. create product spec
    payload = {"prompt": prompt, "domain": domain, "image_urls": image_urls}
    r1 = requests.post(f"{GATEWAY}/api/product/create", json=payload)
    if r1.status_code != 200:
        raise Exception("Phase1 failed: " + r1.text)
    product_spec = r1.json()
    # 2. request 3D generation
    req2 = {"product_spec": product_spec, "image_urls": image_urls}
    r2 = requests.post(f"{GATEWAY}/api/model/generate", json=req2)
    if r2.status_code != 200:
        raise Exception("Phase2 generation failed: " + r2.text)
    job = r2.json()
    job_id = job.get("job_id")
    # Poll job status (gateway can forward to phase2 status)
    status = {"status": "queued"}
    timeout = time.time() + 60*20
    while time.time() < timeout:
        s = requests.get(f"{GATEWAY}/proxy/phase2/3d/status/{job_id}")
        if s.status_code == 200 and s.json().get("status") == "finished":
            status = s.json()
            break
        time.sleep(2)
    # 3. build webpage
    assets = status.get("detail", {})
    r3 = requests.post(f"{GATEWAY}/api/webpage/build", json={"product_spec": product_spec, "model_assets": assets})
    if r3.status_code != 200:
        raise Exception("Phase3 failed: " + r3.text)
    page_info = r3.json()
    return {"product_spec": product_spec, "assets": assets, "page_info": page_info}
