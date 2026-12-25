"""The changes of plan 185 beside the code of the game, before a line of the module exists: step 3 of OblivionRemastered plans/185_epic176_alchemy.md.

  PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_wrappers.py check     every case, exit 0 when all hold
  ... check broken     the same with one wrapper spoilt at a time, every spoilt one has to be found
  ... quick            what is lost when the player brews faster than SimpleUncappedSkills.esp sets the skill back

The code of the installed executable, Steam 1.512.105.0, runs in Unicorn at its own addresses: the part of the menu that makes the numbers of a potion (67A452B to 67A489B), the button
(67A0A40 to 67A0AE8), the experience (660D4C0, 660D350) and the need of a level (65F21D0, 65F22D0). Each wrapper stands where the module would put it: the same bytes are checked and changed.
Everything the wrappers call into and that needs a living hero is a stand-in: the own skill, the class, the record of a skill, the raise of a level. After a stand-in and after a wrapper all
registers a function of Windows may spoil are spoilt, so a call site that counts on one of them is found.
What this cannot show: that the menu calls these places in the game, what the window writes, the speed. Those are the cases C1 to C10 of testcases/TC_komp_alchemy.md.
His answers of 25 December 2026 13:20, KUMM interviews/interview_062_komp_alchemy.md: his chain alone, 10, 20, 40 and 5 points, strength and duration both grow, a raised Alchemy counts in every number of a brew.
So a brew reads the living value of the skill, `living`, and the price of a level the trained one, `trained`.
"""
import math
import random
import struct
import sys

from unicorn import UC_ARCH_X86, UC_HOOK_CODE, UC_HOOK_MEM_UNMAPPED, UC_MODE_64, Uc, UcError
from unicorn import x86_const as X

import komp_alchemy_model as model

IMAGE, STUBS, HEAP, STACK = 0x9E1E000, 0x0A000000, 0x20000000, 0x30000000
HERO, TABLE, MENU, POTION, ITEM, EFFECT, LIST, CLASS, SKILLS, KNOWN, VOID = (HEAP + i * 0x2000 for i in range(11))
ALCHEMY, LUCK = 0x13, 7
SETTINGS = {0x8FB5928: .33, 0x8FB5918: 1.7, 0x8FB4EB8: .75, 0x8FB4EC8: .75, 0x8FB4ED8: .875, 0x8FB52A8: .45}
POINTS = {1: 5, 2: 10, 3: 20, 4: 40}                    # his numbers, epic 176
SPOILT = [X.UC_X86_REG_RAX, X.UC_X86_REG_RCX, X.UC_X86_REG_RDX, X.UC_X86_REG_R8, X.UC_X86_REG_R9, X.UC_X86_REG_R10, X.UC_X86_REG_R11]
XMM = [X.UC_X86_REG_XMM0 + i for i in range(6)]
RAX, RCX, RDX, R8, RSP = X.UC_X86_REG_RAX, X.UC_X86_REG_RCX, X.UC_X86_REG_RDX, X.UC_X86_REG_R8, X.UC_X86_REG_RSP


def i32(x):
    return struct.pack("<i", x)


class Game:
    base = 0                                            # where the image lies, komp_alchemy_dll.py puts it where the game has it

    def __init__(self, broken=""):
        self.broken = broken
        self.image, self.parts = memoryview(model.EXE.read_bytes()), []
        pe = struct.unpack_from("<I", self.image, 0x3C)[0]
        count, opt = struct.unpack_from("<H", self.image, pe + 6)[0], struct.unpack_from("<H", self.image, pe + 20)[0]
        self.parts = [struct.unpack_from("<IIII", self.image, pe + 24 + opt + 40 * i + 8) for i in range(count)]
        self.u = u = Uc(UC_ARCH_X86, UC_MODE_64)
        self.mapped, self.next, self.law, self.dice = set(), STUBS, 0.0, random.Random(1)
        u.hook_add(UC_HOOK_MEM_UNMAPPED, lambda u, kind, at, size, value, _: self.page(at) and (at + size - 1) // 4096 == at // 4096 or self.page(at + size - 1))
        self.own, self.plus, self.worn, self.luck, self.mortar, self.bottles, self.given, self.said = 50, 0, 0, 50, 50, 1, 0, {}
        self.objects()
        self.stand_ins()
        self.wrappers()

    def real(self, at):
        """An address of the game as it lies here. The objects of the stand stay where they are."""
        return at + self.base if at < IMAGE else at

    # -- memory --------------------------------------------------------------------------------------------------------------
    def page(self, at):
        at &= ~0xFFF
        if at in self.mapped:
            return True
        if not (0x1000 <= at - self.base < IMAGE or STUBS <= at < STUBS + 0x10000 or HEAP <= at < HEAP + 0x20000 or STACK <= at < STACK + 0x10000):
            return False
        self.u.mem_map(at, 0x1000)
        self.mapped.add(at)
        for size, va, raw, start in self.parts:
            if va <= at - self.base < va + size:
                body = bytes(self.image[start + at - self.base - va:start + min(raw, at - self.base - va + 0x1000)])
                self.u.mem_write(at, body)
        return True

    def put(self, at, body):
        at = self.real(at)
        for p in range(at & ~0xFFF, at + len(body), 0x1000):
            assert self.page(p), hex(at)
        self.u.mem_write(at, body)
        self.u.ctl_remove_cache(at, at + len(body))

    def get(self, at, size):
        at = self.real(at)
        self.page(at)
        return bytes(self.u.mem_read(at, size))

    def f(self, at):
        return struct.unpack("<f", self.get(at, 4))[0]

    def q(self, at, value):
        self.put(at, struct.pack("<Q", value))

    def x(self, n, value=None):
        if value is None:
            return struct.unpack("<f", (self.u.reg_read(XMM[n]) & 0xFFFFFFFF).to_bytes(4, "little"))[0]
        self.u.reg_write(XMM[n], struct.unpack("<I", struct.pack("<f", value))[0])

    def spoil(self):
        for r in SPOILT:
            self.u.reg_write(r, 0xDEADBEEFDEADBEEF)
        for n in range(6):
            self.x(n, -7777.0)

    # -- the world of one hero --------------------------------------------------------------------------------------------------
    def objects(self):
        for at, value in {**{model.AT[k]: v for k, v in model.FULL.items()}, **SETTINGS}.items():
            self.put(at, struct.pack("<f", value))
        self.q(0x941F708, HERO)
        self.q(0x9480018, VOID)
        self.q(HERO, TABLE)
        self.q(HERO + 0x148, TABLE + 0x1000)
        self.q(TABLE + 0x7B8, self.real(0x660D4C0))
        self.q(MENU + 0x190, LIST)
        self.q(MENU + 0x120, POTION)
        self.q(ITEM + 0x28, EFFECT)
        self.put(CLASS + 0x10, i32(1))
        for n in range(21):                                 # the records of the skills, 5 points for a use
            self.put(SKILLS + n * 0x100 + 0x58, i32(12 + n) + i32(0) + i32(1) + struct.pack("<f", 5.0))

    def stand_in(self, at, answer=None, whole=None, real=None):
        """A function of the game that returns at once. answer(self) gives rax, whole a float in xmm0."""
        self.put(at, b"\xc3")

        def run(u, *_):
            value, number = answer and answer(), whole and whole()
            self.spoil()
            if value is not None:
                u.reg_write(RAX, value & 0xFFFFFFFFFFFFFFFF)
            if number is not None:
                self.x(0, number)
        self.u.hook_add(UC_HOOK_CODE, run, begin=self.real(at), end=self.real(at))

    def stand_ins(self):
        r = self.u.reg_read
        for at in (0x6880E60, 0x67A01D0, 0x687F340, 0x65DC400, 0x67A4BA0, 0x66F2430, 0x6562E40, 0x66F55C0, 0x4752A30, 0x656CB50):
            self.stand_in(at)

        def power():
            self.x(0, self.x(0) ** self.x(1))
        self.put(model.POWF, b"\xc3")
        self.u.hook_add(UC_HOOK_CODE, lambda *_: power(), begin=self.real(model.POWF), end=self.real(model.POWF))
        self.stand_in(0x65B17E0, whole=lambda: model.skilled(self.own, self.luck))
        self.stand_in(0x65AEF60, lambda: {ALCHEMY: self.own, LUCK: self.luck}.get(r(RDX) & 0xFF, 40))
        self.stand_in(0x65B3590, lambda: sum(self.own >= n for n in (25, 50, 75, 99)))
        self.stand_in(0x664CC00, lambda: ITEM)
        self.stand_in(0x6880800, lambda: 0)
        self.stand_in(0x6880E90, lambda: self.said.update(time=r(RDX) & 0xFFFFFFFF) or 0)
        self.stand_in(0x6881070, lambda: self.said.update(strength=r(RDX) & 0xFFFFFFFF) or 0)
        self.stand_in(0x66281B0, lambda: KNOWN)
        self.stand_in(0x662C1F0, lambda: SKILLS + (r(RDX) & 0xFF) * 0x100)
        self.stand_in(0x65AF6A0, lambda: CLASS)
        self.stand_in(0x26DDDA0, lambda: 0)                 # Alchemy is outside of the specialization, a minor skill
        self.stand_in(0x68A6420, lambda: 0)
        nobody = self.code(b"\xc3", lambda: (self.spoil(), self.u.reg_write(RAX, 0)))
        self.q(TABLE + 0x1000 + 0x68, nobody)
        self.q(TABLE + 0x228, self.code(b"\xc3", lambda: (self.give(r(X.UC_X86_REG_R9) & 0xFFFFFFFF), self.spoil())))
        # The raise of a level, 65F11C0 as read: the need is paid, the rest stays, the own skill is one higher, then the new need, 65F21D0, still runs as the code of the game.
        self.put(0x65F11C0, b"\xe9" + i32(0x65F21D0 - 0x65F11C5))
        self.u.hook_add(UC_HOOK_CODE, lambda *_: self.raise_level(), begin=self.real(0x65F11C0), end=self.real(0x65F11C0))

    def give(self, n):
        self.given = n

    def raise_level(self):
        self.points = max(0.0, self.points - self.need)
        self.own += 1
        self.spoil()
        self.u.reg_write(RCX, HERO)
        self.u.reg_write(RDX, ALCHEMY)

    points = property(lambda s: s.f(HERO + 0x370 + 7 * 4), lambda s, v: s.put(HERO + 0x370 + 7 * 4, struct.pack("<f", v)))
    need = property(lambda s: s.f(HERO + 0xB14 + 7 * 4))

    def beat(self):
        """SimpleUncappedSkills.esp twice a second: what is over 99 goes to the array +594."""
        if self.own > 99:
            self.plus, self.own = self.plus + self.own - 99, 99

    # -- the wrappers, what the module will do ----------------------------------------------------------------------------------
    def code(self, body, before):
        at, self.next = self.next, self.next + 0x40
        self.put(at, body)
        self.u.hook_add(UC_HOOK_CODE, lambda *_: before(), begin=at, end=at)
        return at

    def redirect(self, site, old, new):
        """One call of the game goes elsewhere. The five bytes have to be the call as it was read."""
        body = self.get(site, 5)
        assert body[0] == 0xE8 and site + 5 + struct.unpack("<i", body[1:])[0] == old, f"another call at {site:x}: {body.hex()}"
        self.put(site, b"\xe8" + i32(new - site - 5))

    def jump(self, at, to):
        return b"\xe9" + i32(to - at - 5)

    def trained(self):
        """The skill of the hero without elixirs and things: the own one and what the uncapped part holds."""
        return self.own + self.plus

    def living(self):
        """The value a brew reads, slot 0x578: with rings, signs, things of the altar, and with a skill damaged by an illness below the trained one."""
        return max(0, self.trained() + self.worn)

    def wrappers(self):
        r, w, bad = self.u.reg_read, self.u.reg_write, self.broken
        for site, target, which, results in ((0x67A468D, 0x68A2050, 3, ("strength", "time")), (0x67A46C7, 0x68A1F10, 2, ("alone",)), (0x67A46FB, 0x68A22E0, 2, ("strength",))):
            self.redirect(site, target, self.scaled(target, which, results))
        # The skill of the menu, with Luck and without the limit of 100. The price in gold follows from it.

        def skill():
            assert r(RCX) == HERO and r(RDX) & 0xFFFFFFFF == ALCHEMY
            mult, base = self.f(0x8FB49D8), struct.unpack("<i", self.get(0x8FB49C8, 4))[0]
            self.law = max(0.0, (self.trained() if bad == "a ring does not count in the strength" else self.living()) + self.luck * mult + base)
            if bad == "the limit of 100 stays":
                self.law = min(100.0, self.law)
            self.spoil()
            self.x(0, self.law)
        self.redirect(0x67A453A, 0x65B17E0, self.code(b"\xc3", skill))
        # The experience. The call goes through the table of the hero and knows no menu, so the 26 bytes from 67A0A6A are written anew: mov rcx, r15 and one call.
        stock = bytes.fromhex("488b0d97ecc702488b010f57db4533c0418d5013ff90b8070000")
        assert self.get(0x67A0A6A, 26) == stock, "another code at 67A0A6A: " + self.get(0x67A0A6A, 26).hex()

        def experience():
            assert r(RCX) == MENU, "the wrapper has not got the menu"
            herbs = sum(self.get(MENU + 0x170 + 8 * n, 8) != bytes(8) for n in range(4))
            # What the foreign script would do up to half a second later, by the same functions: slot 0x290 of the record sets the own skill, slot 0x5B0 of the hero, 6605BB0, adds to +594.
            if bad != "the skill is not set back before a brew":
                self.beat()
            self.bottles = self.throw()
            paid = self.throw() if bad == "the dice are thrown twice" else 1 if bad == "a brew is paid once" else self.bottles
            scale = POINTS[herbs] * paid / self.f(SKILLS + 7 * 0x100 + 0x64)
            self.spoil()
            w(RCX, HERO), w(RDX, ALCHEMY), w(R8, 0), self.x(3, scale)
        at = self.code(bytes.fromhex("488b01ffa0b8070000"), experience)
        self.put(0x67A0A6A, b"\x49\x8b\xcf\xe8" + i32(at - 0x67A0A6A - 8) + b"\x90" * 18)

        def bottles():
            self.spoil()
            w(RAX, self.bottles)
        self.redirect(0x67A0AA4, 0x68A1EA0, self.code(b"\xc3", bottles))
        # The need of a level. 68A2CF0 is told neither the skill nor the hero, the question for the own skill in front of it is told both.

        def own():
            asked = r(RDX) & 0xFFFFFFFF
            value = 40 if asked != ALCHEMY else self.living() if bad == "a ring makes a level dearer" else self.trained()
            self.spoil()
            w(RAX, value)
        if bad != "the need stays that of 99":
            for site in (0x65F222E, 0x65F2358):
                self.redirect(site, 0x65AEF60, self.code(b"\xc3", own))

    def scaled(self, target, which, results):
        """The routine of the game with the skill at 100, its results times the law."""
        slot = {}

        def before():
            slot["to"] = [r for r in (self.u.reg_read(RCX), self.u.reg_read(RDX))][:len(results)]
            sp = self.u.reg_read(RSP)
            slot["back"] = self.get(sp, 8)
            self.put(sp, struct.pack("<Q", after))
            if self.broken != "the skill goes into the formula as well":
                self.x(which, self.x(which) - self.law + 100)

        def ends():
            for kind, at in zip(results, slot["to"]):
                if kind != "time" or self.broken != "the duration stands":
                    self.put(at, struct.pack("<f", self.f(at) * model.law(self.law)))
            self.put(after + 6, slot["back"])
            self.spoil()
        after = self.code(b"\xff\x25\x00\x00\x00\x00" + bytes(8), ends)
        first = self.code(b"\x90" * 5, before)
        self.put(first, self.jump(first, target))
        return first

    def throw(self):
        """His chain: the first bottle always, with the perk bottle n has the chance Alchemy / n in whole per cent, the first failure ends it. The dice and the comparison are the game's."""
        n, skill = 1, self.trained() if self.broken == "a ring does not count in the bottles" else self.living()
        perk = self.own if self.broken == "the perk asks for the own skill" else self.living()
        while perk >= 25 and math.ceil(skill / (n + 1)) / 100 >= self.dice.randrange(32768) / 32767:
            n += 1
        return n

    # -- one run ------------------------------------------------------------------------------------------------------------------
    def go(self, begin, end, **registers):
        u, begin, end = self.u, self.real(begin), self.real(end)
        self.page(STACK + 0x7000), self.page(STACK + 0x8000)
        for name, value in {"rsp": STACK + 0x8008, "rbp": STACK + 0x7800, "r12": 0, "r13": 0, "r14": 0, "rbx": 0, "rsi": 0, "rdi": 0, "r15": 0, **registers}.items():
            u.reg_write(getattr(X, "UC_X86_REG_" + name.upper()), value)
        try:
            u.emu_start(begin, end, count=20000)
        except UcError as e:
            raise AssertionError(f"{e} at {u.reg_read(X.UC_X86_REG_RIP):x}") from e
        assert u.reg_read(X.UC_X86_REG_RIP) == end, f"stopped at {u.reg_read(X.UC_X86_REG_RIP):x}, not at {end:x}"

    def potion(self, effect):
        """Strength, time and price as the menu writes them into a potion of this effect, a mortar alone."""
        cost, no_time, no_strength = effect
        self.put(EFFECT + 0xB0, struct.pack("<If", 0x80 * no_time | 0x100 * no_strength, cost))
        self.put(MENU + 0x138, b"\0")
        for n, value in ((6, float(self.mortar)), (7, 0.0), (8, 0.0), (9, 0.0)):
            self.u.reg_write(X.UC_X86_REG_XMM0 + n, struct.unpack("<I", struct.pack("<f", value))[0])
        self.go(0x67A452B, 0x67A489B, r13=MENU, rbx=1, rsp=STACK + 0x8000)  # inside of a function the stack is even
        return self.said["strength"], self.said["time"], struct.unpack("<i", self.get(POTION + 0x118, 4))[0]

    def brew(self, herbs):
        for n in range(4):
            self.q(MENU + 0x170 + 8 * n, VOID if n >= 4 - herbs else 0)       # the last places, any place may be the empty one
        before = self.f(MENU + 0x19C), struct.unpack("<i", self.get(MENU + 0x19C, 4))[0]
        self.go(0x67A0A40, 0x67A0AE8, rcx=MENU)
        assert struct.unpack("<i", self.get(MENU + 0x19C, 4))[0] - before[1] == self.given, "the window counts other bottles than the bag gets"
        return self.given

    def needs(self):
        self.go(0x65F22D0, STUBS + 0xF000, rcx=HERO, rsp=self.home())
        return [self.f(HERO + 0xB14 + 4 * n) for n in range(21)]

    def home(self):
        """A stack whose return address is the end of the run."""
        self.page(STUBS + 0xF000)
        self.q(STACK + 0x8008, STUBS + 0xF000)
        return STACK + 0x8008


# -- the cases ---------------------------------------------------------------------------------------------------------------------
# The numbers he chose by, interview 062: strength and seconds by the skill. At 100 with a ring of 10, one thing of the altar and nine: the strength in hundredths of that at 100.
PAGE = {"REHE": {25: (5, 11), 50: (9, 20), 100: (16, 34), 200: (25, 54), 400: (37, 79)}, "INVI": {25: (1, 95), 100: (1, 296), 400: (1, 687)}}
WORN = {0: (1.00, 1.72), 10: (1.07, 1.83), 61: (1.38, 2.51), 549: (2.90, 9.05)}


def cases(broken="", make=None, throws_each=6000):
    """The first thing that does not hold, or None."""
    make = make or Game
    effects = model.effects()
    seen = 0
    g = make(broken)
    for name, rows in PAGE.items():
        for skill, answer in rows.items():
            g.own, g.plus, g.luck, g.mortar = min(99, skill), max(0, skill - 99), 50, 50
            got = g.potion(effects[name])
            if got[:2] != answer:
                return f"P1 the page says {answer} for {name} at {skill}, the menu made {got[:2]}"
            seen += 1
    # P2, every effect of a herb: what the menu writes is the potion of 100 times the law, both rounded as the game does it. P3, at 100 it is the potion of today, with the price.
    # P5, a ring, a sign, a thing of the altar and a damaged skill count point for point: 40 with a ring of 60 brews as 100.
    for skill, worn, luck, mortar in ((5, 0, 50, 25), (25, 0, 30, 50), (60, 0, 100, 75), (100, 0, 50, 50), (150, 0, 50, 100), (400, 0, 80, 50),
                                      (20, 10, 50, 50), (40, 60, 50, 50), (100, 61, 50, 50), (100, 549, 50, 75), (300, 122, 60, 100), (100, -30, 50, 50)):
        g.own, g.plus, g.worn, g.luck, g.mortar = min(99, skill), max(0, skill - 99), worn, luck, mortar
        law = max(0.0, skill + worn + .4 * luck - 20)
        k = model.law(law)
        for name, (cost, no_time, no_strength) in effects.items():
            top, now = (model.raw(s + .25 * mortar, cost, no_time, no_strength) for s in (100, law))
            want = [1 if no_strength else top[0] * k, 1 if no_time else top[1] * k]
            if no_time and no_strength:
                want = [1, 1]
            if skill + worn == 100 and luck == 50:
                want = list(now)
            got = g.potion((cost, no_time, no_strength))
            gold = (law + .25 * mortar) * .45
            for a, b in zip(got, want):
                if a != model.whole(b) and abs(b % 1 - .5) > 2e-3:
                    return f"P{'5' if worn else '2'} {name} at {skill} with {worn:+}, luck {luck}, mortar {mortar}: the menu made {got}, wanted {want}"
            if abs(got[2] - gold) > 1.001 or got[2] > gold + 1e-3:
                return f"P4 the price of a potion at {skill} with {worn:+} is {got[2]}, wanted {gold:.1f}"
            seen += 1
    g = make(broken)
    # E1, one brew: his points for every bottle, the bottles that are paid are those in the bag, one herb brings 5.
    for herbs in (1, 2, 3, 4):
        for own, plus, worn in ((20, 0, 0), (30, 0, 0), (60, 0, 0), (99, 1, 0), (99, 301, 0), (20, 4, 0), (30, 0, -10), (99, 1, 61), (99, 1, 549)):
            for _ in range(12):
                g.own, g.plus, g.worn = own, plus, worn
                g.go(0x65F21D0, STUBS + 0xF000, rcx=HERO, rdx=ALCHEMY, rsp=g.home())
                g.points, need = 0.0, g.need
                n = g.brew(herbs)
                want = POINTS[herbs] * n
                if abs(g.points + (need if g.trained() > own + plus else 0) - want) > .01:
                    return f"E1 {herbs} herbs at {own + plus} with {worn:+}, {n} bottles: {g.points + (need if g.trained() > own + plus else 0):.2f} points, wanted {want}"
                if own + plus + worn < 25 and n != 1:
                    return f"E2 {n} bottles below 25"
                seen += 1
    # E3, the mean of the chain.
    # E4, the same with things on: a ring opens the chain at 20 + 10, and at 100 the means are those of the page.
    for skill, worn in ((25, 0), (100, 0), (200, 0), (400, 0), (20, 10), (100, 10), (100, 61), (100, 549)):
        g.own, g.plus, g.worn = min(99, skill), max(0, skill - 99), worn
        throws = [g.throw() for _ in range(throws_each)]
        mean, want = sum(throws) / throws_each, model.chain(skill + worn)
        if skill == 100 and worn in WORN and (abs(want - WORN[worn][1]) > .006 or abs(model.law(100 + worn) - WORN[worn][0]) > .006):
            return f"E4 the page says {WORN[worn]} for {worn:+}, the formula {model.law(100 + worn):.2f} and {want:.2f}"
        spread = (sum((t - mean) ** 2 for t in throws) / throws_each ** 2) ** .5
        if abs(mean - want) > 4 * spread:
            return f"E{'4' if worn else '3'} {mean:.2f} bottles at {skill} with {worn:+}, wanted {want:.2f}"
    # N1, the need of a level: Alchemy goes on above 99, before and after the script has set the skill back, the 20 other skills stay.
    # N3, a ring makes no level dearer.
    for own, plus, worn in ((50, 0, 0), (99, 0, 0), (100, 0, 0), (99, 1, 0), (100, 100, 0), (99, 101, 0), (99, 301, 0), (50, 0, 61), (99, 1, 549)):
        g.own, g.plus, g.worn = own, plus, worn
        rows = g.needs()
        if abs(rows[7] - model.price(own + plus)) > .02:
            return f"N{'3' if worn else '1'} a level at {own} + {plus} with {worn:+} asks for {rows[7]:.1f}, wanted {model.price(own + plus):.1f}"
        if any(abs(v - model.price(40)) > .01 for n, v in enumerate(rows) if n != 7):
            return "N2 the need of another skill has changed"
        seen += 1
    # W1, the whole way with the dice, the script beats after every brew: brews from 25 to 100, then 30 levels beyond.
    for herbs, brews in ((3, 404), (4, 202)):
        g.own, g.plus, g.worn, g.points, n = 25, 0, 0, 0.0, 0
        g.go(0x65F21D0, STUBS + 0xF000, rcx=HERO, rdx=ALCHEMY, rsp=g.home())
        while g.trained() < 100:
            g.brew(herbs)
            g.beat()
            n += 1
            if n > 2 * brews:
                break
        if abs(n - brews) > .12 * brews:
            return f"W1 {n} brews of {herbs} herbs from 25 to 100, the page says {brews}"
        seen += 1
    # Q1, a brew every 0.2 s above 100, the script beats twice a second: no brew without points, and own + 594 never loses a level on the way.
    q = make(broken)
    lost, highest = quick_brews(q, 0.2)
    if lost or highest != q.trained():
        return f"Q1 {lost} of 300 fast brews gave no point"
    seen += 300
    beyond, want = 0, model.way(100, 130, POINTS[4], model.chain, True)[0]
    while g.trained() < 130 and beyond < 2 * want:
        g.brew(4)
        g.beat()
        beyond += 1
    if abs(beyond - want) > .25 * want:
        return f"W2 {beyond} brews from 100 to 130, wanted {want}"
    print(f"{seen + 1} numbers hold · from 25 to 100 in {n} brews of four herbs, from 100 to 130 in {beyond}, the formula says {want}")


SPOIL = ("the skill is not set back before a brew", "the limit of 100 stays", "the skill goes into the formula as well", "the duration stands", "a ring does not count in the strength", "a ring does not count in the bottles", "the perk asks for the own skill", "a ring makes a level dearer", "a brew is paid once", "the dice are thrown twice", "the need stays that of 99")


def quick_brews(g, pace, brews=300, shift=0.0):
    """Brews at a steady pace, the script beats every half second. Without the wrapper setting it back the own skill stands at 100 from a raise to the next beat, and the game gives no point
    at 100 and above. A brew gave none when neither the points nor the level have moved. Returns those brews and the highest skill seen."""
    g.own, g.plus, g.points = 99, 1, 0.0
    g.go(0x65F21D0, STUBS + 0xF000, rcx=HERO, rdx=ALCHEMY, rsp=g.home())
    lost, highest = 0, 100
    for n in range(brews):
        for _ in range(int(((n + 1) * pace + shift) / .5) - int((n * pace + shift) / .5)):
            g.beat()
        before = g.trained(), g.points
        g.brew(4)
        lost += before == (g.trained(), g.points)
        highest = max(highest, g.trained())
    return lost, highest


def quick():
    # One run alone says little: 13 and 7 of 300 came out of the same pace on 24 December 2026. So twelve throws of the dice, each with another beat of the script.
    for broken in ("the skill is not set back before a brew", ""):
        print(broken or "the wrapper sets it back")
        for pace in (0.2, 0.33, 0.5):
            rows = []
            for seed in range(12):
                g = Game(broken)
                g.dice.seed(seed)
                rows.append(quick_brews(g, pace, shift=.5 * seed / 12)[0])
            print(f"  a brew every {pace} s, 12 x 300 brews: {sum(rows) / 12:.0f} of 300 gave no point on the mean, from {min(rows)} to {max(rows)}")


def main(command="check", *rest):
    if command == "quick":
        quick()
        return 0
    if "broken" not in rest:
        wrong = cases()
        print(wrong or "PASS")
        return bool(wrong)
    survived = 0
    for name in SPOIL:
        try:
            wrong = cases(name)
        except AssertionError as e:
            wrong = str(e)
        print("caught  " if wrong else "SURVIVED", name, "·", wrong)
        survived += not wrong
    return bool(survived)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
