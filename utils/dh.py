import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad


def decrypt_flag(shared_secret: int, iv: str, ciphertext: str) -> str:
    """CryptoHack's decrypt.py: AES-CBC with key = SHA1(shared_secret)[:16]."""
    key = hashlib.sha1(str(shared_secret).encode()).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
    return unpad(cipher.decrypt(bytes.fromhex(ciphertext)), 16).decode()
