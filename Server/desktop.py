"""Portable LAN server with a local, in-process console."""
import argparse
import getpass
import ipaddress
import queue
import secrets
import socket
import threading
import admin
import arena

TAIL = ipaddress.ip_network("100.64.0.0/10")
LAN = [ipaddress.ip_network(s) for s in ("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16","127.0.0.0/8")]


def suggested(destination):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        try:
            sock.connect((destination, 42770))
            return sock.getsockname()[0]
        except OSError:
            return ""


def validate(host, networks):
    address = ipaddress.IPv4Address(host)
    if not any(address in net for net in networks):
        raise ValueError("Indirizzo fuori dalla rete privata")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        probe.bind((host,0))
    return str(address)


class Console:
    def __init__(self):
        self.commands = queue.Queue()
        self.key = secrets.token_hex(5)
        print("Codice amministratore temporaneo:", self.key, flush=True)
        print("Invio aggiorna | unlock ABCD | lock ABCD | hz 20 | respawn 3 | exit")
        threading.Thread(target=self.read, daemon=True).start()

    def read(self):
        try:
            while True:
                cmd = input().strip() or "status"
                if cmd.lower() == "exit":
                    break
                key = self.key if cmd.lower() == "status" else getpass.getpass("Codice: ")
                self.commands.put(dict(command=cmd,key=key))
        except EOFError:
            pass
        self.commands.put(None)

    def __call__(self, game):
        try:
            command = self.commands.get_nowait()
        except queue.Empty:
            return True
        if command is None:
            return False
        print(admin.command(game, command, self.key), flush=True)
        return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host")
    parser.add_argument("--tailscale")
    parser.add_argument("--port", type=int, default=42770)
    args = parser.parse_args()
    print("SOFTWAR AR    /    SERVER FFA + 3v3")
    host, tail = args.host, args.tailscale
    if not host:
        local = suggested("192.0.2.1") or "127.0.0.1"
        host = input(f"IP LAN del computer [{local}] > ").strip() or local
        tip = suggested("100.100.100.100")
        if tip and ipaddress.IPv4Address(tip) in TAIL:
            print("Possibile indirizzo Tailscale:",tip)
        tail = input("IP Tailscale del computer (Invio per sola LAN) > ").strip()
    host = validate(host, LAN)
    if tail:
        tail = validate(tail, [TAIL])
    arena.serve(host, args.port, tail, Console())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print("Avvio fallito.",exc)
        raise SystemExit(1)
    except KeyboardInterrupt:
        pass
