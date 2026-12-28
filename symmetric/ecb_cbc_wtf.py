"""
CBC encryption: c_i = E(t_i ^ c_(i-1)), with c_0 = IV
CBC decryption: t_i = D(c_i) ^ c_(i-1)
ECB decryption: t'_i = D(c_i)

They only differ by an XOR, so t_i = t'_i ^ c_(i-1).
"""
from utils.remote import api
from utils.xor import xor

ciphertext = api("ecbcbcwtf/encrypt_flag")["ciphertext"]  # IV + blocks
decrypted = api(f"ecbcbcwtf/decrypt/{ciphertext[32:]}")["plaintext"]

print(xor(bytes.fromhex(decrypted), bytes.fromhex(ciphertext)).decode())
