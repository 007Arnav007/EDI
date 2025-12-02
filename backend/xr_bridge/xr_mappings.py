XR_SUPPORTED_DEVICES = {
    "meta_quest": "WebXR",
    "pico_neo": "WebXR",
    "hololens": "OpenXR",
    "vive": "OpenXR",
    "vision_pro": "WebXR",
    "mobile_ar": "WebXR-ARCore/ARKit"
}


def map_device(device):
    if device in XR_SUPPORTED_DEVICES:
        return {
            "device": device,
            "interface": XR_SUPPORTED_DEVICES[device],
            "status": "supported"
        }

    return {
        "device": device,
        "interface": None,
        "status": "unsupported"
    }
