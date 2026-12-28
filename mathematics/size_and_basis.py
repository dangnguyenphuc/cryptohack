"""||v|| = sqrt(v . v)"""
from math import sqrt

from utils.lattice import dot

v = [4, 6, 2, 5]
print(sqrt(dot(v, v)))
