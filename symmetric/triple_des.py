"""
With a weak DES key, encryption and decryption are the same function, so encrypting the
encrypted flag gives the flag back.
https://security.stackexchange.com/questions/6510/is-tdea-tripledes-invulnerable-to-the-weak-keys-of-des
"""
from utils.remote import api

key = "0000000000000000ffffffffffffffff0000000000000000"

ciphertext = api(f"triple_des/encrypt_flag/{key}")["ciphertext"]
print(bytes.fromhex(api(f"triple_des/encrypt/{key}/{ciphertext}")["ciphertext"]))
