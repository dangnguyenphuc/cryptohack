"""Single-byte XOR key: try all 256 values."""
from utils.xor import xor

cipher = bytes.fromhex("73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d")

for key in range(256):
    plain = xor(cipher, bytes([key]))
    if plain.startswith(b"crypto"):
        print(plain.decode())
