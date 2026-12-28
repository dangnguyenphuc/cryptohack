"""
The CTR counter never changes, so every block is XORed with the same keystream.
The first 16 bytes of a PNG file are always the same, which reveals that keystream.
https://www.nayuki.io/page/png-file-chunk-inspector
"""
from pathlib import Path

from utils.remote import api
from utils.xor import xor

PNG_HEADER = bytes.fromhex("89504e470d0a1a0a0000000d49484452")

encrypted = bytes.fromhex(api("bean_counter/encrypt")["encrypted"])
keystream = xor(PNG_HEADER, encrypted)

(Path(__file__).parent / "bean_counter.png").write_bytes(xor(encrypted, keystream))
