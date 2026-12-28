"""Compute P + P + Q + R."""
from utils.ecc import point_add

P = (493, 5564)
Q = (1539, 4742)
R = (4403, 5202)

print(point_add(point_add(point_add(P, P), Q), R))
