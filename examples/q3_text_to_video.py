import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from vidu_spicy_api import ViduSpicyAPI

result = ViduSpicyAPI().generate(
    "vidu-q3-turbo-spicy-text-to-video",
    prompt="A dancer performs under neon light, slow camera orbit.",
    resolution="720p",
    duration=5,
    aspect_ratio="9:16",
    audio=True,
)
print(result["outputs"][0])
