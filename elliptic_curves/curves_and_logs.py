"""
Elliptic curve Diffie-Hellman:
    Alice sends QA = [nA]G, Bob sends QB = [nB]G
    Shared secret: S = [nA]QB = [nB]QA
The flag is the SHA1 of the x-coordinate of S.
"""
import hashlib

from utils.ecc import scalar_mult

QA = (815, 3190)
nB = 1829

x, _ = scalar_mult(nB, QA)
print(hashlib.sha1(str(x).encode()).hexdigest())
