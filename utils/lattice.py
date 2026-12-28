from fractions import Fraction


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def gram_schmidt(basis):
    """Return the orthogonal (not normalised) basis, as exact fractions."""
    result = []
    for v in basis:
        w = [Fraction(x) for x in v]
        for u in result:
            mu = dot(v, u) / dot(u, u)
            w = [a - mu * b for a, b in zip(w, u)]
        result.append(w)
    return result
