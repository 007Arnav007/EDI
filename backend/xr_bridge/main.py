from fastapi import FastAPI
from xr_mappings import XR_SUPPORTED_DEVICES, map_device

app = FastAPI(title="XR Bridge Service")


@app.get("/xr/devices")
def get_supported_devices():
    return {"supported": XR_SUPPORTED_DEVICES}


@app.get("/xr/map/{device_name}")
def map_to_mode(device_name: str):
    result = map_device(device_name)
    return result
