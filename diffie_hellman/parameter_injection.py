"""
https://cryptopals.com/sets/5/challenges/34

Man in the middle: replace both public keys with p.
    A -> M: p, g, A         M -> B: p, g, p
    B -> M: B               M -> A: p
Alice computes p^a mod p and Bob p^b mod p, so the shared secret is 0.
"""
from utils.dh import decrypt_flag
from utils.remote import Remote

server = Remote(13371)

alice = server.recv()
server.send({"p": alice["p"], "g": alice["g"], "A": alice["p"]})
server.recv()  # Bob's public key
server.send({"B": alice["p"]})

message = server.recv()
print(decrypt_flag(0, message["iv"], message["encrypted_flag"]))
