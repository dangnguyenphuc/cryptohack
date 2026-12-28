"""
Lattice reduction in dimension 2:
    loop:
        if ||v2|| < ||v1||: swap v1, v2
        m = round(v1 . v2 / v1 . v1)
        if m = 0: return v1, v2
        v2 = v2 - m*v1
"""
from fractions import Fraction

from utils.lattice import dot


def gaussian_reduction(v1, v2):
    while True:
        if dot(v2, v2) < dot(v1, v1):
            v1, v2 = v2, v1
        m = round(Fraction(dot(v1, v2), dot(v1, v1)))
        if m == 0:
            return v1, v2
        v2 = [b - m * a for a, b in zip(v1, v2)]


v1, v2 = gaussian_reduction([846835985, 9834798552], [87502093, 123094980])
print(dot(v1, v2))
