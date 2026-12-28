from pathlib import Path

from Crypto.PublicKey import RSA

key = RSA.import_key((Path(__file__).parent / "privacy_enhanced_mail.pem").read_bytes())
print(key.d)
