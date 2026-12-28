"""OFB mode XORs the plaintext with a keystream, so encrypting twice with one IV decrypts."""
from utils.remote import api

response = api("symmetry/encrypt_flag")["ciphertext"]
iv, ciphertext = response[:32], response[32:]

flag = api(f"symmetry/encrypt/{ciphertext}/{iv}")["ciphertext"]
print(bytes.fromhex(flag).decode())
