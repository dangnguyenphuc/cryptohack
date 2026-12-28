"""Compute 3*(2v - w) . 2u"""
from utils.lattice import dot

v = [2, 6, 3]
w = [1, 0, 0]
u = [7, 7, 2]

print(dot([3 * (2 * a - b) for a, b in zip(v, w)], [2 * a for a in u]))
