from itertools import cycle


def xor(data: bytes, key: bytes) -> bytes:
    """XOR data with key, repeating the key if it is shorter."""
    return bytes(a ^ b for a, b in zip(data, cycle(key)))
