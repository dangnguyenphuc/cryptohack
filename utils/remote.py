"""Talk to the CryptoHack servers."""
import json
import socket

import requests


def api(path):
    """GET https://aes.cryptohack.org/<path>/ and return the JSON response."""
    return requests.get(f"https://aes.cryptohack.org/{path}/").json()


class Remote:
    """JSON-over-TCP client for socket.cryptohack.org."""

    def __init__(self, port, host="socket.cryptohack.org"):
        self.file = socket.create_connection((host, port)).makefile("rwb")

    def recv(self):
        """Return the next JSON object, skipping banners and prompts."""
        while line := self.file.readline().decode():
            if "{" in line:
                return json.loads(line[line.index("{"):])
        raise EOFError("connection closed by server")
    
    def recv_raw(self):
        s = ""
        while line := self.file.readline().decode():
            s += line
        return s

    def send(self, message):
        self.file.write(json.dumps(message).encode() + b"\n")
        self.file.flush()
