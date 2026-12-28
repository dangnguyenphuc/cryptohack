"""
The server returns ECB(input + flag), and equal plaintext blocks give equal ciphertext blocks.

Pad so that the next unknown flag byte is the last byte of a block, then compare with the
same block built from the known bytes plus a guess:

    aaaaaaaaaaaaaaa?     <- ? is the first byte of the flag
    aaaaaaaaaaaaaaaG     <- G is our guess
"""
from string import printable

from utils.remote import api


def encrypt(plaintext):
    return api(f"ecb_oracle/encrypt/{plaintext.hex()}")["ciphertext"]


flag = b""
while not flag.endswith(b"}"):
    pad = b"a" * (31 - len(flag) % 16)
    size = 2 * (len(pad) + len(flag) + 1)  # in hex digits, always whole blocks
    target = encrypt(pad)[:size]
    flag += next(c for c in map(str.encode, printable) if encrypt(pad + flag + c)[:size] == target)
    print(flag.decode())
