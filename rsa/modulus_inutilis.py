"""e = 3 and m^3 < n, so the modulus does nothing: m is the integer cube root of ct."""
from Crypto.Util.number import long_to_bytes
from sympy import integer_nthroot

ct = 243251053617903760309941844835411292373350655973075480264001352919865180151222189820473358411037759381328642957324889519192337152355302808400638052620580409813222660643570085177957
print(long_to_bytes(int(integer_nthroot(ct, 3)[0])).decode())
