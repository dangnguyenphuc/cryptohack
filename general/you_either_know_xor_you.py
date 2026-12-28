"""Known plaintext: the flag starts with "crypto{", so cipher ^ "crypto{" reveals the key."""
from utils.xor import xor

cipher = bytes.fromhex("0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104")

print(xor(cipher[:7], b"crypto{"))  # b'myXORke' -> the key is "myXORkey"
print(xor(cipher, b"myXORkey").decode())
