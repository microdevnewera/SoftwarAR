import re
from arena import Arena


def action(a, i, seq, op, code="", target=0, mode="FFA", now=None):
    return a.play(dict(mode=mode, op=op, code=code, seq=seq, gun=3, target=target),
                  (i,), seq if now is None else now)


def test_isolation():
    a = Arena()
    code = action(a, 1, 1, "create")["code"]
    assert re.fullmatch("[A-Z0-9]{4}", code)
    assert action(a, 1, 2, "create")["code"] == code
    other = action(a, 3, 2, "create")["code"]
    assert other != code
    assert action(a, 2, 2, "join", code)["id"] == 2
    action(a, 4, 2, "join", other)
    a.unlocked.add(code)
    assert action(a, 1, 3, "play", code, 2)["hit"]
    assert action(a, 1, 3, "play", code, 2) is None
    assert action(a, 2, 4, "play", code)["hp"] == 0
    assert action(a, 4, 4, "play", other)["hp"] == 100
    assert "error" in action(a, 1, 5, "play", other, 2)
    assert action(a, 2, 7, "play", code)["hp"] == 100


def test_limits_and_expiry():
    a = Arena()
    code = action(a, 1, 1, "create")["code"]
    assert "error" in action(a, 2, 1, "join", code, mode="3v3")
    for i in range(2, 7):
        assert action(a, i, 1, "join", code)["id"] == i
    assert "error" in action(a, 7, 1, "join", code)
    action(a, 4, 2, "leave", code)
    assert action(a, 7, 3, "join", code)["id"] == 4
    assert "error" in action(a, 8, 20, "join", code)
    assert not a.rooms


def test_friendly_fire():
    a = Arena()
    code = action(a, 1, 1, "create", mode="3v3")["code"]
    for i in range(2, 7):
        action(a, i, 1, "join", code, mode="3v3")
    a.unlocked.add(code)
    assert not action(a, 1, 2, "play", code, 2, "3v3")["hit"]
    assert action(a, 1, 4, "play", code, 4, "3v3")["hit"]
    assert not action(a, 1, 5, "play", code, 5, "3v3")["hit"]


def test_admin_only():
    from admin import command
    a = Arena()
    code = action(a, 1, 1, "create")["code"]
    action(a, 2, 1, "join", code)
    def cmd(text, key="test"):
        return command(a, dict(key=key, command=text), "test")
    assert cmd("unlock "+code, "wrong") == "Accesso negato"
    assert not action(a, 1, 2, "play", code, 2)["hit"]
    assert cmd("unlock "+code) == "OK"
    assert action(a, 1, 3, "play", code, 2)["hit"]
    assert cmd("lock "+code) == "OK"
    assert not action(a, 1, 8, "play", code, 2)["hit"]
    assert cmd("hz 30") == cmd("respawn 5") == "OK"
    assert a.hz == 30 and a.respawn == 5
    assert cmd("hz 999") != "OK"
    assert cmd("unlock "+code) == "OK"
    a.expire(100)
    assert not a.unlocked


def test_all_profiles():
    from arena import ARSENAL
    assert len(ARSENAL) == 23
    for gun, w in enumerate(ARSENAL):
        a = Arena()
        code = action(a, 1, 1, "create")["code"]
        action(a, 2, 1, "join", code)
        a.unlocked.add(code)
        m = dict(op="play", mode="FFA", code=code, seq=2, target=2, gun=gun)
        assert a.play(m, (1,), 2)["hit"]
        assert action(a, 2, 2, "play", code)["hp"] == 100-w["power"]


def test_collection_cadence():
    from arena import ARSENAL
    expected = {"Hawkmoon": 140, "Thorn": 140, "Ace": 140, "Draft": 225}
    for i, arm in enumerate(ARSENAL):
        if "collection" not in arm:
            continue
        rpm = expected.pop(arm["collection"]["model"])
        a = Arena()
        code = action(a, 1, 1, "create")["code"]
        action(a, 2, 1, "join", code)
        msg = dict(mode="FFA", op="play", code=code, gun=i, target=2, collection=True, rpm=999)
        def shot(n,t):
            return a.play(dict(msg, seq=n), (1,), t)["hit"]
        assert not shot(2, 1.5)
        a.unlocked.add(code)
        assert shot(3, 2)
        assert not shot(4, 2 + 60/rpm - 0.001)
        assert shot(5, 2 + 60/rpm)
    assert not expected


def test_thorn_poison():
    from arena import ARSENAL
    gun = next(i for i, w in enumerate(ARSENAL) if w.get("collection", {}).get("model") == "Thorn")
    a = Arena()
    code = action(a, 1, 1, "create")["code"]
    action(a, 2, 1, "join", code)
    a.unlocked.add(code)
    msg = dict(mode="FFA", op="play", code=code, gun=gun, target=2, collection=True)
    for n in range(3):
        assert a.play(dict(msg, gun=0, collection=False, seq=2+n), (1,), 2+n)["hit"]
    assert a.play(dict(msg, seq=5), (1,), 5)["hit"]
    assert action(a, 2, 2, "play", code, now=5.5)["hp"] == 2
    ko = action(a, 2, 3, "play", code, now=6.5)
    assert (ko["hp"], ko["poison"], ko["scores"][0]) == (0, 0, 1)
    assert action(a, 2, 4, "play", code, now=10.5)["hp"] == 100
    assert a.play(dict(msg, seq=6), (1,), 11)["hit"]
    assert a.play(dict(msg, seq=7), (1,), 11.45)["hit"]
    assert action(a, 2, 5, "play", code, now=11.5)["hp"] == 55
    assert action(a, 2, 6, "play", code, now=13.5)["hp"] == 52


def test_precision_perks():
    from arena import ARSENAL
    for name in ("Ace", "Draft", "Hawkmoon"):
        gun = next(i for i, w in enumerate(ARSENAL) if w.get("collection", {}).get("model") == name)
        a = Arena()
        code = action(a, 1, 1, "create")["code"]
        action(a, 2, 1, "join", code)
        action(a, 3, 1, "join", code)
        a.unlocked.add(code)
        msg = dict(mode="FFA", op="play", code=code, gun=gun, target=2,
                   collection=True, precision=True, near=3)
        result = a.play(dict(msg, seq=2), (1,), 2)
        if name == "Ace":
            a.play(dict(msg, seq=3), (1,), 3)
            kill = a.play(dict(msg, seq=4), (1,), 4)
            assert kill["earned"] and kill["firefly"]
            assert action(a, 3, 2, "play", code, now=4.1)["hp"] == 75
            a.play(dict(msg, seq=5, target=0, reload=True), (1,), 5)
            assert a.play(dict(msg, seq=6, target=0), (1,), 8)["mori"] == 6
        else:
            assert result["fan" if name == "Draft" else "charge"] == 1


def test_reload_every_weapon_both_modes():
    from arena import ARSENAL
    for mode in ("FFA", "3v3"):
        for gun, weapon in enumerate(ARSENAL):
            for special in ([False, True] if "collection" in weapon else [False]):
                arena = Arena()
                code = action(arena, 1, 1, "create", mode=mode)["code"]
                for i in range(2, 7):
                    action(arena, i, 1, "join", code, mode=mode)
                if gun or special:
                    arena.unlocked.add(code)
                capacity = weapon["capacity"]
                if special:
                    capacity = weapon["collection"].get("magazine", capacity)
                def play(seq, now, target=0, reload=False):
                    return arena.play(dict(mode=mode, op="play", seq=seq, code=code, gun=gun,
                                           collection=special, target=target, equip=True,
                                           reload=reload), (1,), now)
                assert not play(2, 2, reload=True)["loading"]
                assert play(3, 3, 4)["ammo"] == capacity - 1
                assert play(4, 3.01, reload=True)["loading"]
                assert not play(5, 3.02, 5)["hit"]
                full = play(6, 4 + weapon["reload"])
                assert not full["loading"] and full["ammo"] == capacity


def test_attacker_is_room_slot_not_address_and_clears_on_respawn():
    arena = Arena()
    code = action(arena, 1, 1, "create")["code"]
    assert action(arena, 2, 1, "join", code)["attacker"] == 0
    arena.unlocked.add(code)
    assert action(arena, 1, 2, "play", code, 2)["hit"]
    assert action(arena, 2, 3, "play", code)["attacker"] == 1
    assert action(arena, 2, 7, "play", code)["attacker"] == 0
