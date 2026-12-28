"""
The server checks primality with Miller-Rabin on the fixed bases b < 64. Build a strong
pseudoprime n = p1 * p2 * p3 (600-900 bits) for all of them, with pi = ki*(p1 - 1) + 1.

- Pick p1 mod 4b so that every base b is a non-residue modulo p1, p2 and p3.
- Pick p1 mod k2 and k3 so that n - 1 is compatible with the three factors.
- Combine the conditions with the CRT, then search that arithmetic progression.

Sending a factor of n as the base makes a^(n-1) mod n != 1, which leaks the whole flag.
"""
from itertools import product

from Crypto.Util.number import isPrime

from utils.number_theory import crt, legendre, miller_rabin, primes_below
from utils.remote import Remote

BASES = primes_below(64)
K2, K3 = 998244353, 233


def allowed_residues(b):
    """Residues of p1 mod 4b for which b is a non-residue modulo all three factors."""
    m = 4 * b
    non_residue = {p % m for p in primes_below(200 * b)[1:] if legendre(b, p) == p - 1}
    allowed = set(non_residue)
    for k in (K2, K3):
        k_inv = pow(k, -1, m)
        shifted = {k_inv * (r + k - 1) % m for r in non_residue}
        allowed &= {r for r in shifted if r % 4 == 3}
    return allowed


def strong_pseudoprime():
    """Return (n, a factor of n)."""
    for residues in product(*map(allowed_residues, BASES)):
        solution = crt(
            [*residues, -pow(K3, -1, K2), -pow(K2, -1, K3)],
            [*(4 * b for b in BASES), K2, K3],
        )
        if solution is None:
            continue
        x, m = solution
        p1 = 2**73 * m + x
        for _ in range(100000):
            if isPrime(p1):
                p2, p3 = K2 * (p1 - 1) + 1, K3 * (p1 - 1) + 1
                n = p1 * p2 * p3
                if 600 < n.bit_length() <= 900 and miller_rabin(n, BASES):
                    return n, p3
            p1 += m
    raise ValueError("no pseudoprime found")


n, factor = strong_pseudoprime()
server = Remote(13385)
server.send({"prime": n, "base": factor})
print(server.recv())
