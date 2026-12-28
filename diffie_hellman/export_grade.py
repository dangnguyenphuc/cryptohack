"""
Downgrade attack: only offer Bob the weakest group (DH64), where the discrete log is easy,
then recover Alice's secret a and compute B^a mod p.
"""
from sympy.ntheory import discrete_log

from utils.dh import decrypt_flag
from utils.remote import Remote

server = Remote(13379)

supported = server.recv()["supported"]
server.send({"supported": [supported[-1]]})
server.send({"chosen": server.recv()["chosen"]})

alice = server.recv()
bob = server.recv()
message = server.recv()

p, g, A = (int(alice[k], 16) for k in "pgA")
a = discrete_log(p, A, g)
print(decrypt_flag(pow(int(bob["B"], 16), a, p), message["iv"], message["encrypted_flag"]))
