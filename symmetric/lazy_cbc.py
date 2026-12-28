"""
The key is also used as the IV. Send the ciphertext c0 | 00..00 | c0:
    p0 = D(c0) ^ key
    p2 = D(c0) ^ 0
    => p0 ^ p2 = key
The "Invalid plaintext" error leaks p0 and p2.
"""
from utils.remote import api
from utils.xor import xor

c0 = api(f"lazy_cbc/encrypt/{'61' * 16}")["ciphertext"][:32]
error = api(f"lazy_cbc/receive/{c0}{'0' * 32}{c0}")["error"]
plaintext = bytes.fromhex(error.split()[-1])

key = xor(plaintext[:16], plaintext[-16:]).hex()
print(bytes.fromhex(api(f"lazy_cbc/get_flag/{key}")["plaintext"]).decode())
