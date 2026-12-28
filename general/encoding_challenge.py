"""Decode 100 words in a row, each with a random encoding."""
import base64
import codecs

from Crypto.Util.number import long_to_bytes

from utils.remote import Remote

DECODERS = {
    "base64": lambda s: base64.b64decode(s).decode(),
    "hex": lambda s: bytes.fromhex(s).decode(),
    "rot13": lambda s: codecs.decode(s, "rot_13"),
    "bigint": lambda s: long_to_bytes(int(s, 16)).decode(),
    "utf-8": lambda s: "".join(chr(c) for c in s),
}

server = Remote(13377)
message = server.recv()
while "encoded" in message:
    server.send({"decoded": DECODERS[message["type"]](message["encoded"])})
    message = server.recv()
print(message)
