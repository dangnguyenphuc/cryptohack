'''
INTUITION for this challenge is we actually can based on the method of the curveball CVE which is:
set d = 1 and G = Q :)

but the server already check for the case d = 1 
-> so we'd need a lil trick here

it just check for d == 1 but not multiples of d
-> so we can do some' like: d = 2 and G = Q/2 -> [d]G = Q :)

but look that ours previous challenge: smooth criminal
it mentioned "the order" - n -> meaning that for any point A on the curve, we have:
[n]A = 0 -> [n+1]A = A
-> so that why we dont use d = n+1 and G = Q ?
'''

from utils.remote import Remote
from fastecdsa.curve import P256

order = P256.q
Qx = 0x3B827FF5E8EA151E6E51F8D0ABF08D90F571914A595891F9998A5BD49DFA3531
Qy = 0xAB61705C502CA0F7AA127DEC096B2BBDC9BD3B4281808B3740C320810888592A
server = Remote(13382)

server.send({
    "private_key": order + 1,
    "curve": "secp256r1",
    "generator": [Qx, Qy],
    "host": "www.bing.com"
})
print(server.recv_raw())

