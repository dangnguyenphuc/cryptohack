"""To convert the key by hand: ssh-keygen -f bruce_rsa.pub -e -m pem > bruce_rsa.pem"""
from pathlib import Path

from Crypto.PublicKey import RSA

key = RSA.import_key((Path(__file__).parent / "bruce_rsa.pub").read_bytes())
print(key.n)
