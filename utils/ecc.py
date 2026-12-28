"""Point arithmetic on E: Y^2 = X^3 + 497 X + 1768 mod 9739, the curve of the ECC starters."""

A = 497
B = 1768
P = 9739
O = (0, 0)  # point at infinity


def point_add(p, q):
    """
    (a) If P = O, then P + Q = Q.
    (b) Otherwise, if Q = O, then P + Q = P.
    (c) Otherwise, write P = (x1, y1) and Q = (x2, y2).
    (d) If x1 = x2 and y1 = -y2, then P + Q = O.
    (e) Otherwise:
      (e1) if P != Q: lam = (y2 - y1) / (x2 - x1)
      (e2) if P = Q:  lam = (3*x1^2 + a) / (2*y1)
    (f) x3 = lam^2 - x1 - x2,  y3 = lam*(x1 - x3) - y1
    (g) P + Q = (x3, y3)
    """
    if p == O:
        return q
    if q == O:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and (y1 + y2) % P == 0:
        return O
    if p != q:
        lam = (y2 - y1) * pow(x2 - x1, -1, P)
    else:
        lam = (3 * x1**2 + A) * pow(2 * y1, -1, P)
    x3 = (lam**2 - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return x3, y3


def scalar_mult(n, p):
    """Double-and-add: return [n]P."""
    result = O
    while n > 0:
        if n & 1:
            result = point_add(result, p)
        p = point_add(p, p)
        n >>= 1
    return result
