import json
import socket
import subprocess
import sys
from pathlib import Path


def test_six_clients():
    server = subprocess.Popen([sys.executable, str(Path(__file__).with_name("arena.py")),
                               "--host", "127.0.0.1", "--port", "0"],
                              stdout=subprocess.PIPE, text=True)
    clients = [socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(6)]
    try:
        port = int(server.stdout.readline().strip().rstrip(")").split()[-1])
        for client in clients:
            client.settimeout(2)
            client.connect(("127.0.0.1", port))
        clients[0].send(b"invalid")
        code = ""
        def action(i, seq, target=0):
            c = clients[i-1]
            c.send(json.dumps(dict(mode="3v3", op=("create" if i == 1 else "join") if seq == 1 else "play", code=code, seq=seq, gun=0, target=target)).encode())
            return json.loads(c.recv(1024))
        for i in range(1, 7):
            r = action(i, 1)
            code = r["code"]
            assert r["active"] == (i == 6)
        assert action(1, 2, 6)["hit"]
        assert action(6, 2)["hp"] == 75
        for seq in range(3, 103):
            for i in range(1, 7):
                assert action(i, seq)["scores"] == [0, 0, 0, 0, 0, 0]
    finally:
        for client in clients:
            client.close()
        server.terminate()
        server.wait()
