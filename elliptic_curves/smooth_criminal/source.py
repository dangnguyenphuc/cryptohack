from Crypto.Cipher import AES
from Crypto.Util.number import inverse
from Crypto.Util.Padding import pad, unpad
from collections import namedtuple
from random import randint
import hashlib
import os
import sympy
from cypari import pari
from utils.number_theory import crt
from math import isqrt

# Create a simple Point class to represent the affine points.
Point = namedtuple("Point", "x y")

# The point at infinity (origin for the group law).
O = 'Origin'

FLAG = b'crypto{??????????????????????????????}'


def check_point(P: tuple):
    if P == O:
        return True
    else:
        return (P.y**2 - (P.x**3 + a*P.x + b)) % p == 0 and 0 <= P.x < p and 0 <= P.y < p


def point_inverse(P: tuple):
    if P == O:
        return P
    return Point(P.x, -P.y % p)


def point_addition(P: tuple, Q: tuple):
    # based of algo. in ICM
    if P == O:
        return Q
    elif Q == O:
        return P
    elif Q == point_inverse(P):
        return O
    else:
        if P == Q:
            lam = (3*P.x**2 + a)*inverse(2*P.y, p)
            lam %= p
        else:
            lam = (Q.y - P.y) * inverse((Q.x - P.x), p)
            lam %= p
    Rx = (lam**2 - P.x - Q.x) % p
    Ry = (lam*(P.x - Rx) - P.y) % p
    R = Point(Rx, Ry)
    assert check_point(R)
    return R


def double_and_add(P: tuple, n: int):
    # based of algo. in ICM
    Q = P
    R = O
    while n > 0:
        if n % 2 == 1:
            R = point_addition(R, Q)
        Q = point_addition(Q, Q)
        n = n // 2
    assert check_point(R)
    return R


def gen_shared_secret(Q: tuple, n: int):
    # Bob's Public key, my secret int
    S = double_and_add(Q, n)
    return S.x


def encrypt_flag(shared_secret: int):
    # Derive AES key from shared secret
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    # Encrypt flag
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(FLAG, 16))
    # Prepare data to send
    data = {}
    data['iv'] = iv.hex()
    data['encrypted_flag'] = ciphertext.hex()
    return data

def decrypt_flag(shared_secret: int):
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]
    iv = bytes.fromhex("07e2628b590095a5e332d397b8a59aa7")
    ciphertext = bytes.fromhex("8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af")
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext), 16)
    return plaintext.decode()

def baby_step_giant_step(G1, Q1, q):
    m = isqrt(q - 1) + 1

    # q = i*m + j
    # -> Q - [i*m]G1 = [j]G1

    # baby steps
    table = {}
    P = O
    for j in range(m):
        table[P] = j
        P = point_addition(P, G1)
    
    # giant steps
    step = double_and_add(G1, q - m) # = -[m]G1, because [q]G1 = O
    R = Q1
    for i in range(m):
        if R in table:
            return i*m + table[R]
        R = point_addition(R, step)

    return None

# Define the curve
p = 310717010502520989590157367261876774703
a = 2
b = 3

# Generator
g_x = 179210853392303317793440285562762725654
g_y = 105268671499942631758568591033409611165
G = Point(g_x, g_y)

# My secret int, different every time!!
# n = randint(1, p)

# Send this to Bob!
# public = double_and_add(G, n)
# print(public)
q_x = 280810182131414898730378982766101210916
q_y = 291506490768054478159835604632710368904
Q = Point(q_x,q_y)

# Bob's public key
b_x = 272640099140026426377756188075937988094
b_y = 51062462309521034358726608268084433317
B = Point(b_x, b_y)

# Calculate Shared Secret
# shared_secret = gen_shared_secret(B, n)

# Send this to Bob!
# ciphertext = encrypt_flag(shared_secret)
# print(ciphertext)


# --------------------------------------------
# pari.allocatemem(256 * 10**6)
# E = pari.ellinit([a, b], p)
# N = int(pari.ellcard(E))
# order = int(pari.ellorder(E, pari(G)))

# factors = sympy.factorint(order, use_ecm=True)
# residues = []
# moduli = []
# for key,value in factors.items():
#     current_q = key**value
#     Q1 = double_and_add(Q,order//current_q)
#     G1 = double_and_add(G,order//current_q)
#     r = baby_step_giant_step(G1, Q1, current_q)
#     if r is None:
#         print("Hellnaw")
#         break
#     residues.append(r)
#     moduli.append(current_q)

# print(crt(residues, moduli)[0])
# --------------------------------------------

n = 47836431801801373761601790722388100620
shared_secret = gen_shared_secret(B, n)
print(decrypt_flag(shared_secret))
 

