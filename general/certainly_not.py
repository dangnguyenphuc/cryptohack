from pathlib import Path

from Crypto.PublicKey import RSA

key = RSA.import_key((Path(__file__).parent / "2048b-rsa-example-cert.der").read_bytes())
print(key.n)
