"""KrinikOblivionHeroLeveling itself beside the code of the game, no game is started: plan 185 of OblivionRemastered, step 4.

  PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_dll.py <folder with the plugin and fixture.dll>

tools/pack050/plugin.py of the pack builds both. The pinned executable is laid at its address in this process, the plugin installs into that copy, and what it has
changed runs in Unicorn together with the machine code of the plugin. The cases are those of komp_alchemy_wrappers.py, which hold for the wrappers of the plan, so
module and plan are asked the same questions. New here:
  I1 a changed byte in any of the places is refused and nothing is written · I2 a second installation is refused · I3 nothing beside the places is changed
  K1 every page that lists the effects of a herb counts the raised skill, seven places · K2 one herb brews alone from the rank Master on, rings counted
  O1 the own skill above 99 goes over to the other part around a brew, by the two functions the script uses
  N4 after a raise by a brew, and with the script behind it, the next level asks for the price of the new skill. In the game it asked for that of the old one, run m1357
Stand-ins: the living value of a skill (slot 0x578), the record of the hero (0x310, 0x278, 0x290), the part above 99 (0x5B0), the dice.
What this cannot show: that these slots answer so in the game. Those are the cases C1 to C10 of testcases/TC_komp_alchemy.md.
"""
import ctypes as ct
import math
from pathlib import Path
import struct
import sys

import komp_alchemy_model as model
import komp_alchemy_wrappers as stand
from komp_alchemy_wrappers import ALCHEMY, HEAP, HERO, IMAGE, LUCK, R8, RAX, RCX, RDX, SKILLS, STACK, STUBS, TABLE, X, i32

NAME = "KrinikOblivionHeroLeveling"
BASE = 0x140000000
CODE = [(0x65F2000, 0x65F3000), (0x675B000, 0x675C000), (0x676D000, 0x676E000), (0x677B000, 0x677C000), (0x67A0000, 0x67A5000), (0x67BA000, 0x67BB000)]
CALLS = (0x67A453A, 0x67A468D, 0x67A46C7, 0x67A46FB, 0x67A0AA4, 0x65F222E, 0x65F2358, 0x67A397E, 0x67A3AED, 0x67A1EF6, 0x675B419, 0x676DFA9, 0x677B60F, 0x67BAD3E, 0x67A3B0C)
PLACES = {**dict.fromkeys(CALLS, 5), 0x67A0A6A: 26}
KNOWN = {0x67A3972: 0x67A398A, 0x67A3AE1: 0x67A3AF9, 0x67A1EEA: 0x67A1F02, 0x675B40D: 0x675B425, 0x676DF9D: 0x676DFB5, 0x677B605: 0x677B61B, 0x67BAD32: 0x67BAD4A}
RECORD = HEAP + 11 * 0x2000

folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
k32 = ct.WinDLL("kernel32", use_last_error=True)
k32.VirtualAlloc.restype, k32.VirtualAlloc.argtypes = ct.c_void_p, [ct.c_void_p, ct.c_size_t, ct.c_uint, ct.c_uint]
body = memoryview(model.EXE.read_bytes())
pe = struct.unpack_from("<I", body, 0x3C)[0]
PARTS = [struct.unpack_from("<IIII", body, pe + 24 + struct.unpack_from("<H", body, pe + 20)[0] + 40 * i + 8) for i in range(struct.unpack_from("<H", body, pe + 6)[0])]


def stock(at, size):
    for length, va, raw, start in PARTS:
        if va <= at < va + length:
            return bytes(body[start + at - va:start + at - va + size])
    raise ValueError(hex(at))


def fresh():
    for a, b in CODE:
        ct.memmove(BASE + a, stock(a, b - a), b - a)


def changed():
    return [a + i for a, b in CODE for i, (now, was) in enumerate(zip(ct.string_at(BASE + a, b - a), stock(a, b - a))) if now != was]


def install():
    assert k32.VirtualAlloc(BASE, IMAGE, 0x3000, 0x40) == BASE, "the address of the game is taken in this process"
    fixture = ct.CDLL(str(folder / "fixture.dll"))
    fixture.testCopy.argtypes, fixture.testCopy.restype = [ct.c_void_p, ct.c_size_t], ct.c_uint
    fixture.testLaw.argtypes, fixture.testLaw.restype = [ct.c_float], ct.c_float
    assert not hasattr(ct.CDLL(str(folder / (NAME + ".dll"))), "testCopy"), "a test entry in the shipped plugin"
    for skill in range(0, 1001, 5):
        assert abs(fixture.testLaw(skill) - math.log2(1 + skill / 100)) < 1e-6, ("the law at", skill)
    refused = 0
    for place, size in PLACES.items():
        for i in range(size):
            fresh()
            ct.c_ubyte.from_address(BASE + place + i).value ^= 0xFF
            assert fixture.testCopy(BASE, IMAGE) == place and changed() == [place + i], ("I1", hex(place), i)
            refused += 1
    fresh()
    assert fixture.testCopy(BASE, IMAGE) == 0, "the known game is refused"
    touched = changed()
    assert fixture.testCopy(BASE, IMAGE) and changed() == touched, "I2 a second installation"
    assert all(any(p <= t < p + n for p, n in PLACES.items()) for t in touched) and all(any(p <= t < p + n for t in touched) for p, n in PLACES.items()), "I3"
    print(f"I1 {refused} changed bytes refused, I2 a second installation refused, I3 {len(touched)} bytes changed in {len(PLACES)} places")
    return fixture, touched


class Game(stand.Game):
    base = BASE

    plus = property(lambda s: int(s.f(HERO + 0x594 + 4 * ALCHEMY)), lambda s, v: s.put(HERO + 0x594 + 4 * ALCHEMY, struct.pack("<f", v)))

    def objects(self):
        super().objects()
        self.q(TABLE + 0x578, self.code(b"\xc3", lambda: self.answers(HERO, lambda skill: self.trained() + self.worn if skill == ALCHEMY else 40)))
        self.q(TABLE + 0x310, self.code(b"\xc3", lambda: self.answers(HERO, lambda _: RECORD)))
        self.q(TABLE + 0x5B0, self.code(b"\xc3", self.beyond))
        self.q(RECORD, RECORD + 0x1000)
        self.q(RECORD + 0x1000 + 0x278, self.code(b"\xc3", lambda: self.answers(RECORD, lambda skill: {ALCHEMY: self.own, LUCK: self.luck}[skill])))
        self.q(RECORD + 0x1000 + 0x290, self.code(b"\xc3", self.set_own))
        self.put(0x8FB3098, i32(99))                        # iSkillMasterMin of Full
        self.moved = 0

    def beat(self):
        """The script of the uncapped skills in its two steps. SetAV brings 65A4AB0, which counts every need anew while the part beyond is still the old one. ModAV, 6605BB0, counts none."""
        if self.own > 99:
            over, self.own = self.own - 99, 99
            self.needs()
            self.plus += over

    def answers(self, who, answer):
        r = self.u.reg_read
        assert r(RCX) == who, f"another object: {r(RCX):x}"
        assert r(X.UC_X86_REG_RSP) % 16 == 8, "a stack the compiler does not expect"
        value = answer(r(RDX) & 0xFFFFFFFF)
        self.spoil()
        self.u.reg_write(RAX, value & 0xFFFFFFFFFFFFFFFF)

    def set_own(self):
        r = self.u.reg_read
        assert (r(RCX), r(RDX) & 0xFFFFFFFF) == (RECORD, ALCHEMY)
        self.own = r(R8) & 0xFF
        self.spoil()

    def beyond(self):
        r = self.u.reg_read
        assert (r(RCX), r(RDX) & 0xFFFFFFFF, r(X.UC_X86_REG_R9)) == (HERO, ALCHEMY, 0)
        self.moved += 1
        self.plus += r(R8) & 0xFFFFFFFF
        self.spoil()

    def wrappers(self):
        """The module in the place of the wrappers: its changes, its page of jumps, its machine code."""
        for at in Game.touched:
            self.put(at, ct.string_at(BASE + at, 1))
        first = CALLS[0]
        board = (BASE + first + 5 + struct.unpack("<i", ct.string_at(BASE + first + 1, 4))[0]) & ~4095
        for at, size in ((board, 4096), (Game.dll, Game.size)):
            self.u.mem_map(at, size)
            self.u.mem_write(at, ct.string_at(at, size))
        self.stand_in(0x681B570, lambda: self.dice.randrange(32768))

    def throw(self):
        """One brew of one herb, the hero is put back behind it."""
        kept = self.own, self.plus, self.points
        n = self.brew(1)
        self.own, self.plus, self.points = kept
        return n


def pages():
    """K1, K2 and O1."""
    g, seen = Game(), 0
    for own, plus, worn in ((20, 0, 0), (20, 0, 5), (45, 0, 5), (60, 0, 0), (60, 0, 39), (99, 0, 0), (99, 51, 0), (99, 0, -30)):
        g.own, g.plus, g.worn = own, plus, worn
        living = own + plus + worn
        rank = sum(living >= n for n in (25, 50, 75, 99))
        for begin, end in KNOWN.items():
            g.go(begin, end, rdi=8, rsp=STACK + 0x8000)     # one place makes 0x13 out of rdi + 0xB
            got = g.u.reg_read(RAX) & 0xFFFFFFFF
            assert got == rank + 1, f"K1 {got} effects at {living}, wanted {rank + 1}, place {begin:x}"
            seen += 1
        g.go(0x67A3B01, 0x67A3B11, rsp=STACK + 0x8000)
        got = g.u.reg_read(RAX) & 0xFFFFFFFF
        assert got == rank, f"K2 the rank is {got} at {living}, wanted {rank}"
        seen += 1
    g.own, g.plus, g.worn, g.moved = 105, 3, 0, 0
    g.go(0x65F21D0, STUBS + 0xF000, rcx=HERO, rdx=ALCHEMY, rsp=g.home())
    g.brew(2)
    assert (g.own, g.moved) == (99, 1) and g.plus >= 9, f"O1 own {g.own}, beyond {g.plus}, moved {g.moved} times"
    g.brew(2)
    assert (g.own, g.moved) == (99, 1), f"O1 the second brew has nothing to move: own {g.own}, moved {g.moved} times"
    for own, plus in ((50, 0), (98, 0), (99, 0), (99, 1), (99, 101), (99, 301)):
        g.own, g.plus, g.points = own, plus, 0.0
        g.go(0x65F21D0, STUBS + 0xF000, rcx=HERO, rdx=ALCHEMY, rsp=g.home())
        while g.trained() < own + plus + 3:
            was = g.trained()
            g.brew(4)
            brewed = g.need
            g.beat()
            if g.trained() > was:
                want = model.price(g.trained())
                assert max(abs(brewed - want), abs(g.need - want)) < .02, f"N4 the level behind {g.trained()} asks for {brewed:.2f} after the brew, {g.need:.2f} after the script, wanted {want:.2f}"
                seen += 1
    print(f"K1, K2, O1, N4: {seen + 2} answers hold")


def main():
    fixture, Game.touched = install()
    Game.dll = fixture._handle
    head = struct.unpack("<I", ct.string_at(Game.dll + 0x3C, 4))[0]
    Game.size = (struct.unpack("<I", ct.string_at(Game.dll + head + 24 + 56, 4))[0] + 4095) & ~4095
    pages()
    wrong = stand.cases(make=lambda broken: Game(), throws_each=1500)
    print(wrong or "PASS")
    return bool(wrong)


if __name__ == "__main__":
    if not folder:
        sys.exit(__doc__)
    sys.exit(main())
