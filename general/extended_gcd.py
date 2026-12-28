"""Find u, v such that p*u + q*v = gcd(p, q)."""
from utils.number_theory import xgcd

p = 26513
q = 32321

g, u, v = xgcd(p, q)
print(min(u, v))
