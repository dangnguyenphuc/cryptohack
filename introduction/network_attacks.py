from utils.remote import Remote

server = Remote(11112)
server.send({"buy": "flag"})
print(server.recv())
