"""The key is the MD5 of a dictionary word: try them all offline."""
import hashlib

from Crypto.Cipher import AES

ciphertext = bytes.fromhex("c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66")

with open("/usr/share/dict/words") as f:
    for word in f:
        key = hashlib.md5(word.strip().encode()).digest()
        plaintext = AES.new(key, AES.MODE_ECB).decrypt(ciphertext)
        if plaintext.startswith(b"crypto{"):
            print(plaintext)
            break
