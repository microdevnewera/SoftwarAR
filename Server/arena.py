"""Private UDP rooms, intended for a trusted LAN."""
import argparse
from contextlib import ExitStack
import select
import admin
import json
import secrets
import string
import socket
import time
from dataclasses import dataclass, field

from pathlib import Path

ARSENAL = json.loads(Path(__file__).with_name("arsenal.json").read_text(encoding="utf8"))
WEAPONS = [(w["power"], w["delay"]) for w in ARSENAL]


@dataclass
class Player:
    addr: tuple
    seen: float
    seq: int = -1
    hp: int = 100
    kills: int = 0
    ready: float = 0
    revive: float = 0
    hit: bool = False
    last_source: tuple = ()
    poison: object = None
    magazines: dict = field(default_factory=dict)
    equipped: str = ""
    load_end: float = 0
    charge: int = 0
    mori: int = 0
    earned: bool = False
    firefly: bool = False
    fan: int = 0
    fan_end: float = 0

    def equip(self, model):
        if model == self.equipped:
            return
        if self.magazines.get("Hawkmoon") == 1:
            self.charge = 0
        self.mori = self.fan = 0
        self.firefly = self.earned = False
        self.load_end = 0
        self.equipped = model

    def reload(self, weapon, now):
        model = self.equipped
        if not model or self.load_end:
            return
        remaining = self.magazines[model]
        if remaining == CAPACITY[model]:
            return
        fast = self.firefly or (model == "Hawkmoon" and remaining <= 1)
        self.load_end = now + weapon["reload"] * (0.65 if fast else 1 - self.fan * 0.1)

    def update(self, now):
        if now >= self.fan_end:
            self.fan = 0
        if self.load_end and now >= self.load_end:
            model = self.equipped
            self.magazines[model] = CAPACITY[model]
            if model == "Hawkmoon":
                self.charge = 0
            self.mori = 6 if self.earned else 0
            self.earned = self.firefly = False
            self.load_end = 0


CAPACITY = {f"base{i}": w["capacity"] for i, w in enumerate(ARSENAL)}
for weapon in ARSENAL:
    variant = weapon.get("collection")
    if variant:
        CAPACITY[variant["model"]] = variant.get("magazine", weapon["capacity"])



@dataclass
class Poison:
    source: Player
    due: float
    left: int
    effect: dict


class Arena:
    def __init__(self):
        self.rooms = {}
        self.unlocked = set()
        self.hz = 20
        self.respawn = 4
        self.packets = 0

    def hurt(self, victim, source, damage, now):
        victim.last_source = source.addr
        victim.hp = max(0, victim.hp - damage)
        if not victim.hp:
            victim.poison = None
            victim.equip("")
            victim.magazines.clear()
            victim.charge = 0
            victim.revive = now + self.respawn
            source.kills += 1

    def expire(self, now):
        for code, (_, room) in list(self.rooms.items()):
            for i, p in list(room.items()):
                if now - p.seen > 12:
                    del room[i]
                    continue
                p.update(now)
                while p.poison and now >= p.poison.due:
                    dot = p.poison
                    self.hurt(p, dot.source, dot.effect["power"], dot.due)
                    dot.left -= 1
                    dot.due += dot.effect["interval"]
                    if not dot.left:
                        p.poison = None
                if not p.hp and now >= p.revive:
                    p.hp = 100
                    p.last_source = ()
            if not room:
                del self.rooms[code]
                self.unlocked.discard(code)

    def play(self, msg, addr, now):
        if not isinstance(msg, dict) or msg.get("mode") not in ("FFA", "3v3"):
            return
        mode = msg["mode"]
        seq, target, gun = (msg.get(k) for k in ("seq", "target", "gun"))
        if not all(type(n) is int for n in (seq, target, gun)):
            return
        if not (0 <= target <= 6 and 0 <= gun < len(WEAPONS) and 0 <= seq < 2**53):
            return
        variant = msg.get("collection", False)
        if type(variant) is not bool or (variant and not ARSENAL[gun].get("collection")):
            return
        self.expire(now)
        code = msg.get("code")
        op = msg.get("op")
        if not isinstance(code, str) or op not in ("create", "join", "play", "leave"):
            return
        alphabet = string.ascii_uppercase + string.digits
        if op == "create":
            # The first UDP response may be lost. Reuse the creator's room.
            code = next((c for c, (m, r) in self.rooms.items()
                         if m == mode and 1 in r and r[1].addr == addr), None)
            if code is None:
                if len(self.rooms) >= 128:
                    return dict(seq=seq, error="Server pieno")
                while True:
                    code = "".join(secrets.choice(alphabet) for _ in range(4))
                    if code not in self.rooms:
                        break
                self.rooms[code] = mode, {}
        if code not in self.rooms:
            return dict(seq=seq, error="Codice inesistente o scaduto")
        actual, room = self.rooms[code]
        if actual != mode:
            return dict(seq=seq, error="Seleziona la modalità " + actual)
        uid = next((i for i, p in room.items() if p.addr == addr), None)
        if uid is None:
            if op not in ("create", "join"):
                return dict(seq=seq, error="Sessione scaduta • rientra")
            if len(room) >= 6:
                return dict(seq=seq, error="Stanza piena")
            uid = next(i for i in range(1, 7) if i not in room)
            room[uid] = Player(addr, now)
        me = room[uid]
        if seq <= me.seq:
            return
        if op == "leave":
            del room[uid]
            if not room:
                del self.rooms[code]
                self.unlocked.discard(code)
            return
        if op != "play":
            target = 0
        me.seen, me.seq = now, seq
        active = len(room) >= (6 if mode == "3v3" else 2)
        enemy = room.get(target)
        allowed = (gun == 0 and not variant) or code in self.unlocked
        weapon = ARSENAL[gun]
        model = weapon["collection"]["model"] if variant else f"base{gun}"
        if allowed and op == "play" and me.hp and (target or msg.get("equip") is True or msg.get("reload") is True):
            me.equip(model)
            if model:
                me.magazines.setdefault(model, CAPACITY[model])
                if msg.get("reload") is True:
                    me.reload(weapon, now)
        valid = enemy and enemy.hp and uid != target and (mode == "FFA" or (uid <= 3) != (target <= 3))
        if (allowed and active and target and me.hp and now >= me.ready and valid
                and not me.load_end and (not model or me.magazines[model] > 0)):
            damage, delay = WEAPONS[gun]
            if variant:
                delay = 60.0 / weapon["collection"]["rpm"]
            me.ready = now + delay
            precision = msg.get("precision") is True
            if model:
                me.magazines[model] -= 1
            if model == "Hawkmoon" and not me.magazines[model]:
                damage += 15 * me.charge
                me.charge = 0
            elif model == "Ace" and me.mori:
                damage += 12
                me.mori -= 1
            elif model == "Draft" and msg.get("aim") is not True:
                me.fan = min(4, me.fan + 1)
                me.fan_end = now + 2.5
                if precision:
                    damage += 10
            self.hurt(enemy, me, damage, now)
            effect = weapon["collection"].get("poison") if variant else None
            if effect and enemy.hp:
                due = enemy.poison.due if enemy.poison else now + effect["interval"]
                enemy.poison = Poison(me, due, effect["ticks"], effect)
            me.hit = True
            if model == "Hawkmoon" and me.magazines[model] and (precision or not enemy.hp):
                me.charge = min(7, me.charge + 1)
            if model == "Ace" and not enemy.hp:
                me.earned = True
                if precision:
                    me.firefly = True
                    near = msg.get("near")
                    if type(near) is int and near in room and near not in (uid, target):
                        if room[near].hp and (mode == "FFA" or (uid <= 3) != (near <= 3)):
                            self.hurt(room[near], me, 25, now)
            if model and not me.magazines[model]:
                me.reload(weapon, now)
        scores = [room[i].kills if i in room else -1 for i in range(1, 7)]
        hit, me.hit = me.hit, False
        attacker = next((i for i,p in room.items() if p.addr == me.last_source), 0)
        return dict(attacker=attacker, ammo=me.magazines.get(me.equipped), loading=bool(me.load_end),
                    charge=me.charge if me.equipped == "Hawkmoon" else 0,
                    mori=me.mori, earned=me.earned, fan=me.fan, firefly=me.firefly,
                    poison=me.poison.left if me.poison else 0, unlocked=code in self.unlocked, hz=self.hz, seq=seq, code=code, id=uid, hp=me.hp, scores=scores, active=active, hit=hit)


def serve(host, port, tailscale=None, console=None):
    arena = Arena()
    with ExitStack() as stack:
        sock = stack.enter_context(socket.socket(socket.AF_INET, socket.SOCK_DGRAM))
        sock.bind((host, port))
        readers = [sock]
        extra = None
        retry = 0
        control = None
        if port and console is None:
            control, secret, lock = admin.listen()
            readers.append(control)
        print("UDP", sock.getsockname(), flush=True)
        while True:
            # Keep LAN rooms alive while tailscaled obtains the private IP.
            if tailscale and extra is None and time.monotonic() >= retry:
                candidate = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                try:
                    candidate.bind((tailscale, sock.getsockname()[1]))
                except OSError as exc:
                    candidate.close()
                    retry = time.monotonic() + 10
                    print("Tailscale UDP unavailable", exc, flush=True)
                else:
                    extra = stack.enter_context(candidate)
                    readers.append(extra)
                    print("Tailscale UDP", extra.getsockname(), flush=True)
            if console is not None and not console(arena):
                return
            ready, _, _ = select.select(readers, [], [], 0.1 if console else 1)
            if not ready:
                arena.expire(time.monotonic())
                continue
            if port and control in ready:
                try:
                    data, path = control.recvfrom(2048)
                    result = admin.command(arena, json.loads(data), secret)
                    control.sendto(result.encode(), path)
                except (OSError, ValueError, TypeError, AttributeError, RecursionError):
                    pass
            for channel in ready:
                if port and channel is control:
                    continue
                try:
                    raw, address = channel.recvfrom(513)
                except (ConnectionResetError, ConnectionRefusedError):
                    continue
                except OSError as exc:
                    if getattr(exc, "winerror", None) == 10040:
                        continue
                    raise
                arena.packets += 1
                if len(raw) > 512:
                    continue
                try:
                    reply = arena.play(json.loads(raw), address, time.monotonic())
                    if reply:
                        channel.sendto(json.dumps(reply).encode(), address)
                except (ValueError, OSError, RecursionError):
                    continue


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=42770)
    parser.add_argument("--tailscale", help="Additional private IPv4 address")
    args = parser.parse_args()
    serve(args.host, args.port, args.tailscale)
