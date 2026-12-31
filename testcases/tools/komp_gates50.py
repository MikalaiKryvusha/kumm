"""KrinikOblivionGates. Run the stock compilation and emitted TES4 decisions.

Usage: python -B -I -X utf8 testcases/tools/komp_gates50.py PACK_SOURCE STOCK_ROOT PACK [PLUGIN]
PACK is a built pack, its load order gives the world and the cell. PLUGIN checks that file instead of a fresh one.
THREAT: the game reopens a site while the destroyed arch stays visible.
PROVED-AGAINST: d21 Equip and d22 Reset3DState both leave a broken mesh on the first successful visit. The d24 plugin is refused:
ten markers keep an enable parent there, and the engine ignores Disable for such a reference, 2026-12-31_coord53.md.
GAP: an event request does not prove a rendered mesh, passage or sound. That Enable reaches the door before the next line of the
same script is an assumption of the simulation, the count in the game answers it.
ON-REAL-PATH: [TESTED: 2026-12-30 · d23 first eligible opening and both crossings, testcases/reports/2026-12-30_coord51.md]
"""
import copy
import hashlib
import json
from pathlib import Path
import re
import sys

if not __debug__ or len(sys.argv) not in (4, 5):
    raise SystemExit(__doc__)
pack, game, base, *given = (Path(arg).resolve(strict=True) for arg in sys.argv[1:])
sys.path[:0] = [str(Path(__file__).resolve().parent), str(pack / "tools/pack050")]
import komp_gates108 as vm
import krinik_gates as k
import wildlife as w
c = k.compiler


def compare(stock):
    source, numbers, fields, order = k.inputs(stock)
    _, code, _, _, used = c.compile_script(source, k.REFS, numbers, order, fields=fields)
    assert code == dict(stock[k.SCRIPT])[b"SCDA"] and used == order
    print("Stock gate", len(code), "bytes and six reference positions match")
    # Validate special cases not exercised in the vanilla gate script.
    for form, line in ((0x9492B, "disable"), (0x8D304, "playgroup equip 1"), (0x7DC00, "reset3dstate")):
        rows = dict(stock[form])
        assert re.search(r"(?im)^\s*" + line + r"\s*$", rows[b"SCTX"].decode("cp1252"))
        sample = c.compile_script("scn sample\nbegin gamemode\n"+line+"\nend", {})[1]
        command = list(w.S.TEXTS["statements"](sample))[2][:2]
        assert command in [item[:2] for item in w.S.TEXTS["statements"](rows[b"SCDA"])]
    for bad in ("MQ00.unknown", "InvalidQuest.openGates", "notALocal"):
        try:
            c.compile_script(source.replace("MQ00.nearOblivionGate", bad), k.REFS, numbers, order, fields=fields)
        except c.ScriptError:
            continue
        raise AssertionError("accepted unknown target "+bad)
    assert c.compile_script(source, k.REFS, numbers, order, fields=fields)[1] == code


def front():
    """The cells and worlds in front of the plugin, the same for every Full variant of the pack."""
    catalog = json.loads((base / "catalog.json").read_bytes())
    def read(row):
        return (base / row["source"]).read_bytes()
    ends = [k.ROADS["newest"]([row for row in order if row[0] != k.NAME]) for _, _, order in k.ROADS["orders"](catalog, game, read)]
    used = [{form: end[form] for form in (("oblivion.esm", k.WORLD), ("oblivion.esm", k.CELL))} for end in ends]
    assert len(used) == 4 and all(one == used[0] for one in used), "the Full variants end with different worlds"
    return ends[0]


def roots(blob, last):
    """Every random gate has to hang on a marker without a parent of its own. Read from the master and from the plugin over it."""
    master = (game / k.DATA / "Oblivion.esm").read_bytes()
    fields = k.FILE["fields"]
    stock = {form: (flags, body) for form, flags, body in k.persistent(master)}
    ours = {r.form[1]: r for r in k.FILE["walk"](blob, k.NAME) if r.tag == b"REFR"}
    def value(body, tag):
        return next((v for t, v, _ in fields(body) if t == tag), None)
    gates = {form: value(body, b"XESP") for form, (_, body) in stock.items() if value(body, b"NAME") == (0x091C9C).to_bytes(4, "little")}
    above = {form: int.from_bytes(link[:4], "little") for form, link in gates.items()}
    assert len(above) == len(set(above.values())) == 90 and all(link[4:] == bytes(4) for link in gates.values())
    held = [marker for marker in above.values() if value(ours[marker].body if marker in ours else stock[marker][1], b"XESP")]
    assert not held, f"{len(held)} markers ignore Disable, they have an enable parent: " + " ".join(f"{m:06X}" for m in sorted(held))
    # Nothing but the parent is gone from the ten, and nothing else hangs on it.
    assert set(ours) == set(k.MARKERS.values()) and set(ours) <= set(above.values())
    for form, r in ours.items():
        flags, body = stock[form]
        assert r.flags == flags == 0xC00
        assert [x[:2] for x in fields(body) if x[0] != b"XESP"] == [x[:2] for x in fields(r.body)]
        assert value(body, b"XESP") == k.ROOT.to_bytes(4, "little") + bytes(4)
    for r in k.FILE["walk"](blob, k.NAME):
        if r.tag in (b"CELL", b"WRLD"):
            source, flags, body = last[r.form]
            assert (r.flags, r.body) == (flags, k.ROADS["linked"](body, source, ["oblivion.esm"])), r.form
    kinds = [r.tag for r in k.FILE["walk"](blob, k.NAME)]
    assert kinds == [b"TES4", b"GLOB", b"GLOB", b"SCPT", b"WRLD", b"CELL", *[b"REFR"] * 10], kinds
    print("90 gates on 90 root markers, ten of them ours, the world and the cell are the last ones of the order")


def events(blob, original):
    rows = w.W["index"](blob, b"SCPT")
    assert set(rows) == {k.SCRIPT}
    row = rows[k.SCRIPT]
    d = dict(row)
    assert k.variables(row).items() >= k.variables(original).items()
    assert [w.W["u32"](b) for t, b in row if t in (b"SCRO", b"SCRV")] == [
        3, 0x2A38F, 0x1E722, 0x14, 0x836D5, 0x3ECF1, 0x39, 0x38, k.COUNTER, 0x1E725, k.SEEDED, *k.MARKERS.values()]
    assert set(w.W["index"](blob, b"GLOB")) == {k.COUNTER, k.SEEDED}
    code = d[b"SCDA"]
    assert vm.u32(d[b"SCHR"], 8) == len(code)
    load, end = vm.block(code, 4)
    activate, end = vm.block(code, end)
    running, end = vm.block(code, end)
    assert end == len(code)
    old = dict(original)[b"SCDA"]
    _, at = vm.block(old, 4)
    native, at = vm.block(old, at)
    assert activate == native
    tail, _ = vm.block(old, at)
    spawn = tail[tail.index(bytes.fromhex("16001d001a00190020582310")):]
    assert running.endswith(spawn)
    return vm.instructions(load), vm.instructions(running[:running.index(bytes.fromhex("16000d000200090020730700"))])


def state(final=99):
    s = vm.State(final)
    s.stage_refs[10] = "kvatch"
    s.globals[11] = 0
    return s


SEEDS = list(range(12, 22))  # the numbers of the ten markers among the references of the script


def seeding(load, close):
    """The first gate that loads in the crisis switches the ten on, once for the whole game, and a starting gate then counts as open."""
    for own in SEEDS:
        s = state()
        s.own, s.mq[17], s.rolled = own, 10, 0
        s.run(load)
        assert s.seeded == SEEDS and s.globals[11] == 1 and not s.disabled
        assert not s.draws and not s.n and s.mq[17] == 10 and s.local[10] == 1, "a starting gate rolled or counted twice"
        s.run(load)
        assert s.seeded == SEEDS and not s.draws
        s.destroyed = True
        s.run(close)
        assert s.mq[17] == 9 and s.mq[20] == 1 and s.local[10] == 0
        s.globals[7] += 7
        s.run(load)
        assert s.draws == s.off == 1 and s.disabled and s.mq[17] == 10, "no transition of its marker"
        for _ in range(5):
            s.run(close)
        assert not s.disabled and s.n == 1 and s.seeded == SEEDS
    other = state()
    other.mq[17], other.rolled = 10, 99
    other.run(load)
    assert other.seeded == SEEDS and other.draws == 1 and other.disabled and other.mq[17] == 10
    for kvatch, final in ((0, 0), (99, 99), (100, 100)):
        quiet = state(final)
        quiet.kvatch = kvatch
        quiet.run(load)
        assert not quiet.seeded and not quiet.globals[11], "outside the crisis nothing is switched on"
    # A save of an older version: the ten are on already, each with its own mark in the save, one is a ruin.
    ruin = state()
    ruin.own, ruin.mq[17], ruin.disabled, ruin.destroyed = SEEDS[6], 9, False, True
    ruin.local[6] = 1
    ruin.local[8], ruin.local[9], ruin.local[11] = ruin.globals[7], ruin.globals[8], 1
    ruin.run(load)
    assert ruin.destroyed and ruin.local[10] == 0 and ruin.mq[17] == 9 and not ruin.draws
    print("ten starting gates: switched on once, counted once, closed and opened again by their own marker")


def starting_gates(load, close):
    """MQ03 already enabled and counted ten ordinary gates, outside the local roll."""
    for handler in (close, load):
        s = state()
        s.disabled = False
        s.mq[17] = 10
        s.run(load)
        s.run(load)
        assert not s.draws and s.mq[17] == 10 and not s.off
        s.destroyed = True
        s.run(handler)
        s.run(close)
        assert s.mq[17] == 9 and s.mq[20] == 1, "MQ03 external opening not counted on closure"
        s.globals[7] += 7
        s.run(load)
        s.run(load)
        assert s.draws == 1 and s.mq[17] == 10 and not s.disabled
        assert s.n == s.off == 1
    before = state()
    before.disabled, before.kvatch = False, 0
    before.mq[17] = 0
    before.run(load)
    assert not before.draws and not before.local[10] and not before.mq[17]


def check(load, close):
    early = state()
    early.kvatch = 0
    early.mq.update({17: 0, 18: 0, 19: 0, 22: 0})
    early.run(load)
    assert early.draws == 0 and early.mq[18] == early.mq[22] == 0
    for final, cap, expected in ((99, 90, 51), (100, 30, 10)):
        for count in (0, cap-1, cap):
            hits = []
            for roll in range(100):
                s = state(final)
                s.globals[9] = s.mq[17] = count
                s.mq[18] = 25
                s.rolled = roll
                s.run(load)
                assert s.draws == int(count < cap) and s.mq[18] == cap
                assert s.mq[17] == count + s.n and not (s.forming or s.resets or s.off)
                if s.n:
                    hits.append(roll)
                    s.run(load)
                    assert s.n == s.draws == 1
            assert hits == (list(range(expected)) if count < cap else [])
    for final in (99, 100):
        for handler in (load, close):
            for elapsed in (167, 168, 169):
                a, b = state(final), state(final)
                a.globals[7] = 0
                a.mq[17] = 0
                b.globals, b.mq = a.globals, a.mq
                a.run(load)
                a.destroyed = True
                a.run(handler)
                a.run(close)
                assert a.mq[17] == 0 and a.mq[20] == a.local[11] == 1
                b.run(load)
                assert b.n == b.mq[17] == 1 and not b.forming
                a.globals[7], a.globals[8] = divmod(23.75 + elapsed, 24)
                a.run(load)
                hit = int(elapsed >= 168)
                assert a.draws == a.mq[17] == 1+hit and a.n == 1
                assert a.off == hit and a.disabled == bool(hit) and a.destroyed == (not hit)
                assert not (a.resets or a.forming)
                if hit:
                    for frames in (0, 1, 3):
                        interrupted = copy.deepcopy(a)
                        for _ in range(frames):
                            interrupted.run(close)
                        assert interrupted.disabled and interrupted.local[12] > 0
                        interrupted.run(load)
                        interrupted.run(close)
                        assert not interrupted.disabled and interrupted.local[12] == 0
                        assert interrupted.n == interrupted.draws == interrupted.mq[17] == 2
                    for _ in range(5):
                        a.run(close)
                    assert not a.disabled and a.local[12] == 0 and a.n == 2
                a.run(load)
                assert a.off == hit and a.n == a.mq[17] == a.draws == 1+hit
        retry = state(final)
        retry.mq[17] = 0
        retry.run(load)
        retry.destroyed = True
        retry.run(close)
        retry.globals[7] += 7
        retry.rolled = 99
        retry.run(load)
        assert retry.destroyed and retry.off == 0 and retry.mq[17] == 0
        retry.rolled = 0
        retry.run(load)
        assert not retry.destroyed and retry.off == retry.mq[17] == 1
        retry.elapsed = 1.25
        retry.run(close)
        assert not retry.disabled and retry.n == 2 and retry.local[12] == 0
    # The ground of the site is gone while its marker is off, so nothing happens around the hero. The next visit asks again.
    for near, hit in ((0, 0), (4095, 0), (4096, 1)):
        for final in (99, 100):
            s = state(final)
            s.mq[17], s.disabled, s.destroyed, s.distance = 0, False, True, near
            s.local[6] = s.local[11] = 1
            s.globals[7] = 20  # closed on day 0, the seven days are long over
            s.run(load)
            assert (s.draws, s.off, s.mq[17]) == (hit, hit, hit) and s.destroyed == (not hit), "a site rose under the hero"
            s.distance = 9000
            s.run(load)
            for _ in range(5):
                s.run(close)
            assert s.draws == s.off == s.mq[17] == 1 and not s.disabled and not s.destroyed
    first = state()
    first.distance = first.mq[17] = 0
    first.run(load)
    assert first.n == 1, "the first opening keeps the way of the game"
    legacy = state(100)
    legacy.disabled = False
    legacy.run(load)
    legacy.run(load)
    assert legacy.forced == legacy.local[11] == 1 and not legacy.draws
    print("600 controlled rolls, two sites, two closure paths, 167/168/169 h, repeat load and victory passed")


stock = k.scripts(game, w.W)
compare(stock)
last = front()
plugin = given[0].read_bytes() if given else k.build(game, w.W, last)
assert given or plugin == k.build(game, w.W, last)
roots(plugin, last)
handlers = events(plugin, stock[k.SCRIPT])
check(*handlers)
starting_gates(*handlers)
seeding(*handlers)
print(k.NAME, len(plugin), hashlib.sha256(plugin).hexdigest())
