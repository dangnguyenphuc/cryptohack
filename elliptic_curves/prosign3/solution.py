'''
First, when read the server source code, i didnt really know what to do
So that i decide to ask gemini, how the ecdsa signing work ?
-> the signature's output contains 2 main attributes: (r,s)

and they are calculated like this:
+ Calculate R: R = kG (k is secret nonce)
+ r = R.x mod n with n is the generator order
+ s = k^-1 (z + dr) mod n
    z is the msg hash converted to integer
    -> d = (ks - z)r^-1 mod n

=> i aint got no clue :), but what we have, we can take as many as r and s as we want based on second value

SO this lead to the 
INTIUTION: might be we can calculate the real k ? But how ?
    since k just in range (1,60) :)
-> i think we can easily bruteforce to get the R (based on the R=kG) -> calculate r -> compare to the returned r ?
-> get the real k -> get d -> done ?

generator_192: y^2 = x^3 - 3x + b (mod p)
p = 2^192 - 2^64 - 1
'''

import hashlib
from utils.remote import Remote
import time
from ecdsa.ecdsa import Public_key, Private_key, Signature, generator_192
from utils.ecc import scalar_mult
from Crypto.Util.number import bytes_to_long

g = generator_192
n = g.order()

p = 0xfffffffffffffffffffffffffffffffeffffffffffffffff
a = 0xfffffffffffffffffffffffffffffffefffffffffffffffc
Gx = 0x188DA80EB03090F67CBF20EB43A18800F4FF0AFD82FF1012
Gy = 0x07192B95FFC8DA78631011ED6B24CDD573F977A11E794811
G = [Gx, Gy]

def sha1(data):
    sha1_hash = hashlib.sha1()
    sha1_hash.update(data)
    return sha1_hash.digest()

def sign_verify(secret, k):
    pubkey = Public_key(g, g * secret)
    privkey = Private_key(pubkey, secret)

    hsh = sha1('unlock'.encode())
    sig = privkey.sign(bytes_to_long(hsh), k)
    return (sig.r, sig.s)

server = Remote(13381)
server.send({"option": "sign_time"})
resp = server.recv()
msg = resp['msg']
r,s = int(resp['r'], 16), int(resp['s'], 16)
z = bytes_to_long(sha1(msg.encode()))

k = None
for i in range(1,60):
    if r == scalar_mult(i, G, a, p)[0]:
        k = i
        break

if k is None:
    print("Hellnaw")
else:
    # d = (ks - z)r^-1 mod n 
    d = (((k*s - z) % n) * (pow(r, -1, n)) ) % n
    print(d)
    fake_r, fake_s = sign_verify(d, k)
    server.send({
        "option": "verify",
        "msg": "unlock",
        "r": hex(fake_r),
        "s": hex(fake_s)
    })
    print(server.recv())
