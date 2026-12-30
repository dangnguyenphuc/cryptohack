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

