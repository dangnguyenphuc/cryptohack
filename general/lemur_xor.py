"""Both images were XORed with the same key, so XORing them together removes it."""
from pathlib import Path

from PIL import Image

from utils.xor import xor

HERE = Path(__file__).parent

flag = Image.open(HERE / "flag.png").convert("RGB")
lemur = Image.open(HERE / "lemur.png").convert("RGB")

result = Image.frombytes("RGB", flag.size, xor(flag.tobytes(), lemur.tobytes()))
result.save(HERE / "lemur_xor_result.png")
