'''
Given 2^255 - 19 meaning that p = 5 (mod 8)

-> just like the efficient_exchange challenge 
the x suppose to have 2 solutions
-> check if x satisfy which:
    + x^2 = a: x1 = (x^2)^(p+3)/8 mod p
    if not:
    -> x^2 = -a: x = x1*2^(p-1)/4 mod p
'''

from utils.ecc import montgomery_bin_mul

x = 9
p = 2**255 - 19
n = 0x1337c0decafe
y_square = x**3 + 486662*(x**2) + x
y = pow(y_square, (p + 3) // 8 , p)
if ((y*y) % p != y_square%p):
    y = y * pow(2, (p - 1) // 4 , p)
G = (x,y)
print(montgomery_bin_mul(486662, 1, n, G, p)[0])