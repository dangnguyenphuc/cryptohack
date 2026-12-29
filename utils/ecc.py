"""Point arithmetic on E: Y^2 = X^3 + 497 X + 1768 mod 9739, the curve of the ECC starters."""

A = 497
B = 1768
P = 9739
O = (0, 0)  # point at infinity

def check_point(P: tuple):
    if P == (0,0):
        return True
    else:
        return (P.y**2 - (P.x**3 + a*P.x + b)) % p == 0 and 0 <= P.x < p and 0 <= P.y < p

def point_inverse(P: tuple):
    if P == O:
        return P
    return Point(P.x, -P.y % p)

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

def montgomery_add(a,b,P,Q,p):
    alpha = ((Q[1] - P[1]) * pow(Q[0]-P[0], -1, p)) % p
    x3 = (b*alpha*alpha - a - P[0] - Q[0]) % p
    y3 = (alpha*(P[0] - x3) - P[1]) % p
    return (x3, y3)

def montgomery_double(a,b,P,p):
    alpha = ((3*P[0]*P[0] + 2*a*P[0] + 1) * pow(2*b*P[1], -1, p)) % p
    x3 = (b*alpha*alpha - a - 2*P[0]) % p
    y3 = (alpha*(P[0] - x3) - P[1]) % p
    return (x3, y3)

def montgomery_bin_mul(a,b, k, P, p):
    n = k.bit_length()
    r0 = P
    r1 = montgomery_double(a,b,P,p)
    for i in range(n-2, -1, -1):
        if (k >> i) & 1:
            r0 = montgomery_add(a,b,r0,r1,p)
            r1 = montgomery_double(a,b,r1,p)
        else:
            r1 = montgomery_add(a,b,r0,r1,p)
            r0 = montgomery_double(a,b,r0,p)
    return r0