"""
The first block decrypts to t1 = D(c1) ^ IV, and we control the IV:
    new_IV = IV ^ "admin=False;expi" ^ "admin=True;00000"
    => D(c1) ^ new_IV = "admin=True;00000"
"""
from utils.remote import api
from utils.xor import xor

cookie = api("flipping_cookie/get_cookie")["cookie"]
iv, ciphertext = cookie[:32], cookie[32:]

new_iv = xor(bytes.fromhex(iv), xor(b"admin=False;expi", b"admin=True;00000")).hex()
print(api(f"flipping_cookie/check_admin/{ciphertext}/{new_iv}"))
