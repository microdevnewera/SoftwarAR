"""Local-only administrator console. Never sends the secret over IP."""
import getpass
import json
import os
from pathlib import Path
import secrets
import socket
import stat

ROOT = Path.home() / ".pulse-lan"
KEY = ROOT / "admin.code"
SOCK = ROOT / "control.sock"


def setup():
    ROOT.mkdir(mode=0o700, exist_ok=True)
    if ROOT.is_symlink() or ROOT.stat().st_uid != os.getuid():
        raise PermissionError(ROOT)
    ROOT.chmod(0o700)
    if not KEY.exists():
        with os.fdopen(os.open(KEY, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
            f.write(secrets.token_urlsafe(24) + "\n")
    if KEY.is_symlink() or not stat.S_ISREG(KEY.stat().st_mode) or KEY.stat().st_mode & 0o077:
        raise PermissionError(KEY)
    secret = KEY.read_text().strip()
    if len(secret) < 24 or not secret.isascii():
        raise ValueError("Codice amministratore non valido")
    return secret


def listen():
    import fcntl
    secret = setup()
    lock = (ROOT / "lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    SOCK.unlink(missing_ok=True)
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
    sock.bind(str(SOCK))
    return sock, secret, lock


def command(arena, request, secret):
    if not isinstance(request, dict):
        return "Accesso negato"
    key = request.get("key")
    if not isinstance(key, str) or not key.isascii() or not secrets.compare_digest(key, secret):
        return "Accesso negato"
    args = request.get("command", "").upper().split()
    if args == ["STATUS"]:
        lines = [f"SoftWar AR   |   {arena.hz} Hz   |   Rientro {arena.respawn}s   |   UDP {arena.packets} pacchetti",
                 "STANZA  MODO  ARMI    GIOCATORI  (numero / HP / KO)"]
        for code, (mode, room) in arena.rooms.items():
            players = "   ".join(f"{i}/{p.hp}/{p.kills}" for i, p in room.items())
            guns = "tutte" if code in arena.unlocked else "base"
            lines.append(f"{code}    {mode}   {guns:7} {players}")
        return "\n".join(lines)
    if len(args) == 2:
        op, value = args
        if op in ("UNLOCK", "LOCK") and value in arena.rooms:
            (arena.unlocked.add if op == "UNLOCK" else arena.unlocked.discard)(value)
            return "OK"
        if op == "HZ" and value in ("10", "20", "30", "60"):
            arena.hz = int(value)
            return "OK"
        if op == "RESPAWN" and value in [str(i) for i in range(1, 16)]:
            arena.respawn = int(value)
            return "OK"
    return "Comando o stanza non validi"


def dashboard():
    import tempfile
    key = getpass.getpass("Codice amministratore: ")
    with tempfile.TemporaryDirectory(dir=ROOT) as home, socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
        s.bind(str(Path(home) / "cli"))
        s.settimeout(2)
        s.connect(str(SOCK))
        cmd = "status"
        while cmd.lower() != "exit":
            s.send(json.dumps(dict(key=key, command=cmd or "status")).encode())
            reply = s.recv(32768).decode()
            print(reply)
            if reply == "Accesso negato":
                return
            cmd = input("Invio aggiorna | unlock/lock ABCD | hz 10/20/30/60 | respawn 1-15 | exit > ").strip()


if __name__ == "__main__":
    dashboard()
