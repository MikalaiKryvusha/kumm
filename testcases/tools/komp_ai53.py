"""KrinikOblivionAI without the game: runs the compiled bytes of the five scripts and plays meetings with the hero.

Usage: python -B -I -X utf8 testcases/tools/komp_ai53.py PACK_SOURCE PACK
PACK_SOURCE is the private source with tools/pack050, PACK a built pack that still has the old animals or has the new ones.
THREAT: an animal attacks a careful hero, a fright starts a fight, a timid one never attacks, the liking adds up in a save.
PROVED-AGAINST: a text without the hold (flips every look) and one whose liking has no mark (adds up), see broken().
GAP: what StartCombat, ForceFlee and a liking of 100 do in the engine is seen in the game only, 2026-12-31_coord53.md.
ON-REAL-PATH: NOT YET
"""
import json
import math
from pathlib import Path
import runpy
import struct
import sys

if not __debug__ or len(sys.argv) != 3:
    raise SystemExit(__doc__)
source, pack = (Path(arg).resolve(strict=True) for arg in sys.argv[1:])
sys.path.insert(0, str(source / "tools/pack050"))
import krinik_ai as ai  # noqa: E402

WORLD = runpy.run_path(str(source / "tools/pack040/world96.py"))
LOAD, HIT, FRAME = 0x15, 0x08, 0x00
HEALTH = 8
SECOND = 1 / 3600


def blocks(code):
    """{kind of block: its statements}, a statement is (opcode, data), the owner of a call stands in front of it as 0x1C."""
    assert code[:4] == bytes.fromhex("1d000000")
    at, out = 4, {}
    while at < len(code):
        opcode, size = struct.unpack_from("<HH", code, at)
        assert opcode == 0x10
        kind, length = struct.unpack_from("<HI", code, at + 4)
        start = at + 4 + size
        rows, p = [], start
        while p < start + length:
            op, n = struct.unpack_from("<HH", code, p)
            rows.append((op, code[p + 4:p + 4 + n] if op != 0x1C else n))
            p += 4 + (n if op != 0x1C else 0)
        assert p == start + length and rows[-1][0] == 0x11
        out[kind] = rows
        at = start + length
    return out


class Animal:
    """One animal and the hero. orders keeps every command to the engine with the hour."""
    def __init__(self, code, names, hour=12.0, throw=99):
        self.blocks, self.names = blocks(code), names
        self.values = dict.fromkeys(names, 0.0)
        self.hour, self.throw, self.far = hour, throw, 9000.0
        self.sneaks = self.runs = self.dead = self.fight = 0
        self.seen, self.health, self.liking, self.orders, self.steps = 3, 100.0, 0, [], 0

    def __getattr__(self, name):
        names = self.__dict__.get("names", {})
        for index, word in names.items():
            if word == name.lower():
                return self.values[index]
        raise AttributeError(name)

    def value(self, data):
        stack = []
        for word in self.words(data):
            kind = word[:1]
            if kind in b"sf" and len(word) == 3:
                stack.append(self.values[struct.unpack("<H", word[1:])[0]])
            elif kind == b"G":
                stack.append(struct.unpack("<f", struct.pack("<f", self.hour))[0])
            elif kind == b"r":      # the hero is asked, his number and then the function
                stack.append({0x111E: self.sneaks, 0x111F: self.runs}[struct.unpack_from("<H", word, 4)[0]])
            elif kind == b"X":
                op, n = struct.unpack_from("<HH", word, 1)
                stack.append({0x102E: self.dead, 0x1001: self.far, 0x104D: self.throw, 0x1121: self.fight, 0x10B4: self.seen,
                              0x100E: self.health, 0x1115: 100.0}[op])
                assert op not in (0x100E, 0x1115) or struct.unpack_from("<H", word, 7)[0] == HEALTH
            elif word in OPERATORS:
                b, a = stack.pop(), stack.pop()
                stack.append(OPERATORS[word](a, b))
            else:
                stack.append(float(word))
        assert len(stack) == 1
        return stack[0]

    @staticmethod
    def words(data):
        at = 0
        while at < len(data):
            assert data[at:at + 1] == b" "
            at += 1
            kind = data[at:at + 1]
            if kind in (b"s", b"f", b"G"):
                n = 3
            elif kind == b"X":
                n = 5 + struct.unpack_from("<H", data, at + 3)[0]
            elif kind == b"r":
                n = 3 + 5 + struct.unpack_from("<H", data, at + 6)[0]
            else:
                n = (data.find(b" ", at) if b" " in data[at:] else len(data)) - at
            yield data[at:at + n]
            at += n

    def run(self, kind):
        rows, at, frame = self.blocks[kind], 0, []
        # Rows without the owners, the counts of an if see an owner and its call as one.
        assert all(op != 0x1C for op, _ in rows)
        while True:
            op, data = rows[at]
            self.steps += 1
            if op in (0x11, 0x1E):
                break
            if op in (0x16, 0x18):
                if not self.value(data[4:]):
                    at += struct.unpack_from("<H", data)[0] + 1
                    # The next branch: a new question, the way without one or the end of the if.
                    while rows[at][0] == 0x18:
                        if self.value(rows[at][1][4:]):
                            break
                        at += struct.unpack_from("<H", rows[at][1])[0] + 1
                    at += 1
                    continue
                at += 1
            elif op == 0x17:
                at = self.leave(rows, at)
                continue
            elif op == 0x19:
                at += 1
            elif op == 0x15:
                index = struct.unpack_from("<H", data, 1)[0]
                got = self.value(data[5:])
                self.values[index] = float(math.trunc(got)) if data[:1] == b"s" else got
                at += 1
            else:
                frame.append(op)
                if op == 0x1016:
                    assert data == bytes.fromhex("0100720100"), "somebody else than the hero is attacked"
                elif op == 0x1053:
                    self.liking += struct.unpack_from("<i", data, 6)[0]
                    assert self.liking in (0, 100), "the liking adds up"
                else:
                    assert op in (0x1017, 0x10F5)
                at += 1
            # Behind a taken branch the next question of the same if is passed over.
            if at < len(rows) and rows[at][0] in (0x17, 0x18) and op not in (0x16, 0x17, 0x18):
                at = self.leave(rows, at)
        words = {0x1016: "fight", 0x10F5: "flee", 0x1017: "stop", 0x1053: "like"}
        said = [words[op] for op in frame if op != 0x1053]
        if said:
            self.orders.append((self.hour, " ".join(said)))
            self.fight = {"fight": 1, "fight flee": self.fight, "stop": 0}[" ".join(said)]

    @staticmethod
    def leave(rows, at):
        depth = 0
        while True:
            op = rows[at][0]
            if op == 0x16:
                depth += 1
            elif op == 0x19:
                if depth == 0:
                    return at
                depth -= 1
            at += 1

    def wait(self, seconds):
        """Seconds of the game, twelve frames in each five of them."""
        for _ in range(int(seconds * 12 / 5)):
            self.hour = (self.hour + 5 / 12 * SECOND) % 24
            self.run(FRAME)


def add(a, b):
    return a + b


OPERATORS = {b"==": lambda a, b: a == b, b"!=": lambda a, b: a != b, b"<": lambda a, b: a < b, b"<=": lambda a, b: a <= b,
             b">": lambda a, b: a > b, b">=": lambda a, b: a >= b, b"&&": lambda a, b: bool(a and b), b"||": lambda a, b: bool(a or b),
             b"+": add, b"-": lambda a, b: a - b, b"*": lambda a, b: a * b, b"/": lambda a, b: a / b}


def born(kind, **more):
    rows = SCRIPTS[kind]
    names = {struct.unpack_from("<I", v)[0]: rows[i + 1][1].rstrip(b"\0").decode().lower() for i, (t, v) in enumerate(rows) if t == b"SLSD"}
    a = Animal(dict(rows)[b"SCDA"], names, **more)
    a.run(LOAD)
    return a


def meet(kind, metres, seconds=10, **state):
    a = born(kind, throw=state.pop("throw", 99), hour=state.pop("hour", 12.0))
    for name, value in state.items():
        setattr(a, name, value)
    a.far = metres * 70
    a.wait(seconds)
    return a


def said(a):
    return [words for _, words in a.orders]


def quiet():
    for kind in ai.ORDER:
        a = born(kind)
        for _ in range(3):
            a.run(LOAD)
            a.wait(30)
        assert a.liking == 100 and not a.orders and a.kMood == 0
        dead = Animal(a.blocks and dict(SCRIPTS[kind])[b"SCDA"], a.names)
        dead.dead = 1
        dead.run(LOAD)
        dead.far = 10
        dead.wait(30)
        assert dead.liking == 0 and not dead.orders


def lines():
    """Just outside of the line nothing, just inside the answer, for every gait. A hero nobody notices may sneak up to the fur."""
    for kind in ai.ORDER:
        numbers = ai.PREDATOR if kind == "Predator" else ai.TIMID
        answer = "fight" if kind == "Predator" else "fight flee"
        for gait, state in (("walks", {}), ("runs", {"runs": 1}), ("sneaks", {"sneaks": 1}), ("sneaks", {"sneaks": 1, "seen": 2})):
            edge = numbers[gait] / 70
            assert not meet(kind, edge + 0.05, **state).orders
            near = meet(kind, edge - 0.05, **state)
            shy = kind in ("Rat", "Mudcrab") and gait == "sneaks"     # at 3 metres they always attack
            assert said(near)[0] == ("fight" if shy else answer), (kind, gait, said(near))
        for seen in (0, 1):
            assert not meet(kind, 0.5, sneaks=1, seen=seen).orders


def chances():
    """The table KRINIK was shown, counted over all hundred throws."""
    for kind, own in ai.OWN.items():
        row = []
        for metres in (8, 5, 3, 2, 1.5):
            brave = sum(said(meet(kind, metres - 1e-6, 1, throw=t))[0] == "fight" for t in range(100))
            exact = min(100, own * 9 / metres ** 2)
            assert abs(brave - exact) <= 1, (kind, metres, brave, exact)
            row.append(f"{metres} m {brave} %")
        print(f"  {kind}: " + ", ".join(row))


def caught():
    """The shy one runs, the fright is no fight, and it turns on a hero who catches up with it. The throw stays one for the whole meeting."""
    a = meet("Boar", 7, 6, throw=60)
    assert said(a) == ["fight flee"] and a.kMood == 1 and not a.fight and a.liking == 100
    a.throw = 0     # another throw would make it brave
    a.wait(60)
    assert set(said(a)) == {"fight flee"} and len(a.orders) in (2, 3), said(a)
    a.far = 2.2 * 70
    a.wait(5)
    assert said(a)[-1] == "fight" and a.kMood == 2 and a.liking == 0 and a.fight
    b = meet("Boar", 7, 6, throw=60)
    for metres in (9, 20, 29):      # over its line, d26 stopped the flight here
        b.far = metres * 70
        b.wait(60)
        assert said(b) == ["fight flee"] and b.kMood == 1, "the flight ends at " + str(metres)
    b.far = 7 * 70
    b.wait(6)
    assert said(b) == ["fight flee"] * 2, "it does not run again"
    b.far = 31 * 70
    b.wait(60)
    assert said(b) == ["fight flee", "fight flee", "stop"] and b.kMood == 0 and b.liking == 100


def fights():
    for kind in ai.ORDER:
        a = born(kind)
        a.far = 60 * 70
        a.run(HIT)
        assert said(a) == ["fight"] and a.liking == 0 and a.kMood == 2
        a.fight = 0         # the engine needs a moment to say that it fights
        a.wait(20)
        assert a.kMood == 2 and a.liking == 0, "the fight ended before it began"
        a.fight = 1
        a.wait(300)
        assert said(a) == ["fight"], "ordered again in the middle of a fight"
        a.fight = 0
        a.wait(10)
        assert a.kMood == 0 and a.liking == 100
        a.run(HIT)
        a.fight, a.health = 1, 24.0
        a.far = 5 * 70
        a.wait(40)
        assert a.kMood == 3 and a.liking == 100 and said(a)[2:] == ["fight flee"] * len(said(a)[2:]) and 1 <= len(said(a)[2:]) <= 2
        a.run(HIT)
        assert a.kMood == 3, "a hurt one turned again"
        a.far = 40 * 70
        a.wait(120)
        assert said(a)[-1] == "stop" and a.kMood == 3
        a.health = 26.0
        a.run(LOAD)
        assert a.kMood == 0 and a.liking == 100


def clock():
    """Midnight and a look at the cost: an idle frame is one question."""
    for hour in (23.9999, 23.999, 0.0, 23.99):
        assert said(meet("Predator", 10, 20, hour=hour)) == ["fight"]
        b = meet("Boar", 7, 6, throw=60, hour=hour)
        b.far = 31 * 70
        b.wait(90)
        assert said(b)[-1] == "stop" and b.kMood == 0
    a = born("Boar")
    a.wait(600)
    looks = 600 / 5
    a.steps = 0
    a.wait(600)
    frames = int(600 * 12 / 5)
    print(f"  {a.steps / frames:.1f} statements a frame at 120 frames a second and clock x10, {a.steps / looks:.0f} for each look with its idle frames")
    assert a.steps / frames < 5


def broken():
    """Two texts with a fault have to fail: without the hold the order comes at every look, without the mark the liking adds up."""
    tool, whole = ai.compiler(), ai.text("Boar")
    for old, new, check in (("elseif kHold == 0\r\n        set kMood to 1", "else\r\n        set kMood to 1", caught),
                            ("if kLikes == 0", "if kLikes < 2", quiet)):
        assert old in whole, old
        keep = SCRIPTS["Boar"]
        header, code, _, _, _ = tool["compile_script"](whole.replace(old, new), ai.REFS)
        SCRIPTS["Boar"] = [(t, code if t == b"SCDA" else v) for t, v in keep]
        try:
            check()
        except AssertionError:
            continue
        else:
            raise SystemExit("a broken text passed " + check.__name__)
        finally:
            SCRIPTS["Boar"] = keep


def plugin():
    """The animals of the pack with another script and nothing else changed, in every Full variant."""
    catalog = json.loads((pack / "catalog.json").read_bytes())
    old = {(pack / v["source"]).read_bytes() for v in catalog["artifacts"].values() if v["path"].endswith("/" + ai.OLD)}
    new = {(pack / v["source"]).read_bytes() for v in catalog["artifacts"].values() if v["path"].endswith("/" + ai.NAME)}
    if new:
        assert len(new) == 1 and not old
        blob = new.pop()
    else:
        assert len(old) == 1, "the Full variants have different animals"
        blob = ai.build(next(iter(old)), WORLD)
        assert blob == ai.build(next(iter(old)), WORLD)
        before, after = (WORLD["index"](b, b"CREA") for b in (next(iter(old)), blob))
        assert before.keys() == after.keys() == ai.KINDS.keys()
        for form, rows in after.items():
            assert [r for r in rows if r[0] != b"SCRI"] == [r for r in before[form] if r[0] != b"SCRI"]
    found = WORLD["index"](blob, b"SCPT")
    scripts = {dict(rows)[b"EDID"].rstrip(b"\0").decode().removeprefix("KrinikOblivionAI"): rows for rows in found.values()}
    assert list(scripts) == ai.ORDER
    numbers = {form & 0xFFFFFF: name for form, name in zip(found, scripts)}
    for form, rows in WORLD["index"](blob, b"CREA").items():
        assert numbers[struct.unpack("<I", dict(rows)[b"SCRI"])[0] & 0xFFFFFF] == ai.KINDS[form]
    print(ai.NAME, len(blob), ai.FILE["masters"](blob, ai.NAME)[:-1])
    return blob, scripts


BLOB, SCRIPTS = plugin()
quiet()
lines()
chances()
caught()
fights()
clock()
broken()
print("quiet, four gaits, the hundred throws, flight, fight, wounds, midnight and two broken texts passed")
