"""
Given pairwise coprime n1, ..., nk, the system
    x = a1 mod n1, ..., x = ak mod nk
has a unique solution x = a mod N where N = n1 * ... * nk.

Find a such that x = a mod 935, with x = 2 mod 5, x = 3 mod 11, x = 5 mod 17.
"""
from utils.number_theory import crt

print(crt([2, 3, 5], [5, 11, 17])[0])
