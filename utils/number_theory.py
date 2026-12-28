from math import gcd


def xgcd(a, b):
    """Extended Euclid: return (g, u, v) such that a*u + b*v = g = gcd(a, b)."""
    u, next_u = 1, 0
    v, next_v = 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        u, next_u = next_u, u - q * next_u
        v, next_v = next_v, v - q * next_v
    return a, u, v


def crt(residues, moduli):
    """Chinese Remainder Theorem, moduli need not be coprime.

    Return (x, lcm(moduli)), or None if there is no solution.
    """
    x, m = 0, 1
    for r, n in zip(residues, moduli):
        g = gcd(m, n)
        if (r - x) % g:
            return None
        x += m * ((r - x) // g * pow(m // g, -1, n // g) % (n // g))
        m *= n // g
        x %= m
    return x, m


def legendre(a, p):
    """1 if a is a quadratic residue mod p, p-1 if it is not, 0 if p divides a."""
    return pow(a, (p - 1) // 2, p)


def tonelli_shanks(a, p):
    """Return r such that r^2 = a mod p."""
    assert legendre(a, p) == 1
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)

    # p - 1 = q * 2^s with q odd
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1

    z = next(z for z in range(2, p) if legendre(z, p) == p - 1)
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        # smallest i such that t^(2^i) = 1
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r


def primes_below(n):
    """Sieve of Eratosthenes."""
    sieve = [True] * n
    for i in range(3, int(n**0.5) + 1, 2):
        if sieve[i]:
            sieve[i * i::2 * i] = [False] * ((n - i * i - 1) // (2 * i) + 1)
    return [2] + [i for i in range(3, n, 2) if sieve[i]]


def miller_rabin(n, bases):
    """Miller-Rabin primality test of n > 3 against the given bases."""
    if n % 2 == 0:
        return False
    r, s = 0, n - 1
    while s % 2 == 0:
        r += 1
        s //= 2
    for b in bases:
        x = pow(b, s, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True
