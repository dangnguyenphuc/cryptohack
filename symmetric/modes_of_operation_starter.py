from utils.remote import api

ciphertext = api("block_cipher_starter/encrypt_flag")["ciphertext"]
plaintext = api(f"block_cipher_starter/decrypt/{ciphertext}")["plaintext"]
print(bytes.fromhex(plaintext).decode())
