"""
Only x(QA) is sent, so recover y from y^2 = x^3 + 497x + 1768.

If a = y^2 is a quadratic residue, a^((p-1)/2) = 1 mod p, so a^((p+1)/2) = a mod p.
As p = 3 mod 4, (p+1)/4 is an integer and y = a^((p+1)/4) mod p.

Both roots work: y and p - y give the points QA and -QA, and [nB](-QA) = -[nB]QA has the
same x-coordinate, which is the shared secret.
"""
from utils.dh import decrypt_flag
from utils.ecc import A, B, P, scalar_mult

x = 4726
nB = 6534
iv = "cd9da9f1c60925922377ea952afc212c"
encrypted_flag = "febcbe3a3414a730b125931dccf912d2239f3e969c4334d95ed0ec86f6449ad8"

y = pow(x**3 + A * x + B, (P + 1) // 4, P)
shared_secret, _ = scalar_mult(nB, (x, y))
print(decrypt_flag(shared_secret, iv, encrypted_flag))
