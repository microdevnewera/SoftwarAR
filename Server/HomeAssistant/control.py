"""One fixed service, local root clients only (HA host network)."""
import socket
import struct
import subprocess

s = socket.socket(fileno=0)
s.settimeout(3)
_, uid, _ = struct.unpack("3i", s.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
if uid != 0:
    raise SystemExit(1)
action = s.makefile("rb").readline(12).strip()
if action not in (b"start", b"stop", b"status"):
    raise SystemExit(1)
if action != b"status":
    subprocess.run(["/usr/bin/systemctl", action.decode(), "softwar.service"],
                   check=True, stdout=subprocess.DEVNULL, timeout=7)
ok = subprocess.run(["/usr/bin/systemctl", "is-active", "--quiet", "softwar.service"]).returncode == 0
s.sendall(b"on\n" if ok else b"off\n")
