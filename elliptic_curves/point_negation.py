"""
-(x, y) = (x, -y mod p) = (x, p - y)
https://trustica.cz/2018/03/08/elliptic-curves-point-negation/
"""
from utils.ecc import P

x, y = (8045, 6936)
print((x, P - y))
