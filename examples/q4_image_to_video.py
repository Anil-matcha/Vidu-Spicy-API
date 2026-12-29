import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from vidu_spicy_api import ViduSpicyAPI

result = ViduSpicyAPI().generate(
    "vidu-q4-spicy-image-to-video",
    image_url="https://example.com/first-frame.png",  # replace with your image
    prompt="The model turns to camera as neon light sweeps across the frame.",
    resolution="720p",
    duration=5,
    audio=True,
)
print(result["outputs"][0])
