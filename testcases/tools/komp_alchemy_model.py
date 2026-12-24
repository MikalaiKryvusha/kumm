"""What a brewed potion is worth, today and by the law of epic 176: the game's own code beside the formula, without the game. Research 201, chapter Alchemy.

  PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_alchemy_model.py check     the formula against the code of the game, every effect of a herb
  ... table     strength and time of eight potions by the skill
  ... talk      experience, bottles, the hero's own level, things that raise Alchemy

The routines 68A2420 (mortar), 68A2BD0 (Luck and the limit), 68A2050, 68A22E0, 68A1F10 (strength and time) run in Unicorn out of the installed executable,
Steam 1.512.105.0, with the settings of the installed plugins, the last one wins. The only mock is powf, 6BFC52A.
Control: with fPotionT1MagMult of the vanilla game in the code and that of the pack in the formula the check has to fail, `check broken`.
"""
import math
from pathlib import Path
import struct
import sys

from unicorn import UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64, Uc
from unicorn.x86_const import (UC_X86_REG_ECX as ECX, UC_X86_REG_EDX as EDX, UC_X86_REG_R9D as R9D, UC_X86_REG_RCX as RCX, UC_X86_REG_RDX as RDX, UC_X86_REG_RIP as RIP,
                               UC_X86_REG_RSP as RSP, UC_X86_REG_XMM0 as X0, UC_X86_REG_XMM1 as X1, UC_X86_REG_XMM2 as X2, UC_X86_REG_XMM3 as X3)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_alchemy_effects  # noqa: E402

EXE = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe")
CODE, DATA, CONST, STACK, STOP = (0x68A1000, 0x3000), (0x8FB4000, 0x3000), (0x870F000, 0x2000), 0x10000, 0x20000
POWF = 0x6BFC52A
AT = {"T1": 0x8FB51D8, "PESTLE": 0x8FB51C8, "DUR": 0x8FB5B88, "SCALE": 0x8FB6458}
FULL = {"T1": 50.0, "PESTLE": 0.25, "DUR": 0.0095, "SCALE": 1.28}
GAME = {"T1": 2.5, "PESTLE": 0.25, "DUR": 0.1, "SCALE": 1.28}


def f32(x):
    return struct.unpack("<f", struct.pack("<f", x))[0]


class Code:
    """The routines of the game file with a set of settings."""

    def __init__(self, settings):
        raw = EXE.read_bytes()
        pe = struct.unpack_from("<I", raw, 0x3C)[0]
        count, opt = struct.unpack_from("<H", raw, pe + 6)[0], struct.unpack_from("<H", raw, pe + 20)[0]
        parts = [struct.unpack_from("<IIII", raw, pe + 24 + opt + 40 * i + 8) for i in range(count)]

        def cut(rva, size):
            for _, va, rs, ro in parts:
                if va <= rva < va + rs:
                    return raw[ro + rva - va:ro + rva - va + size]
            raise ValueError(hex(rva))

        self.u = u = Uc(UC_ARCH_X86, UC_MODE_64)
        for rva, size in (CODE, DATA, CONST):
            u.mem_map(rva, size)
            u.mem_write(rva, cut(rva, size))
        u.mem_map(POWF & ~0xFFF, 0x1000)
        u.mem_map(STACK, 0x8000)
        u.mem_map(STOP, 0x1000)
        u.mem_write(POWF, b"\xc3")
        u.mem_write(STOP, b"\xf4")
        for name, value in settings.items():
            u.mem_write(AT[name], struct.pack("<f", value))
        u.hook_add(UC_HOOK_CODE, self.powf, begin=POWF, end=POWF)

    def powf(self, u, *_):
        a, b = (struct.unpack("<f", (u.reg_read(r) & 0xFFFFFFFF).to_bytes(4, "little"))[0] for r in (X0, X1))
        u.reg_write(X0, struct.unpack("<I", struct.pack("<f", a ** b))[0])

    def run(self, rva, floats=(), stack=(), **ints):
        u, sp = self.u, STACK + 0x7000
        u.mem_write(sp, struct.pack("<Q", STOP) + b"\0" * 0xA0)
        for at, value in stack:
            u.mem_write(sp + at, value)
        for reg, value in zip((X0, X1, X2, X3), floats):
            u.reg_write(reg, struct.unpack("<I", struct.pack("<f", value))[0])
        for reg, value in ints.items():
            u.reg_write({"ecx": ECX, "edx": EDX, "r9d": R9D, "rcx": RCX, "rdx": RDX}[reg], value)
        u.reg_write(RSP, sp)
        u.emu_start(rva, STOP, count=4000)
        assert u.reg_read(RIP) == STOP, "the routine did not come to its end"
        return struct.unpack("<f", (u.reg_read(X0) & 0xFFFFFFFF).to_bytes(4, "little"))[0]

    def skill(self, own, luck):
        return self.run(0x68A2BD0, ecx=own, edx=luck)

    def raw(self, x, cost, no_time, no_strength):
        """Strength and time as the menu asks for them, 67A4655 to 67A46FB: a brewer with a mortar alone, so no other tool counts."""
        m, d = STACK + 0x100, STACK + 0x108
        self.u.mem_write(m, struct.pack("<f", 1.0))
        self.u.mem_write(d, struct.pack("<f", 1.0))
        if not no_time and not no_strength:
            self.run(0x68A2050, (0, 0, cost, x), [(0x28, struct.pack("<I", 0))], rcx=m, rdx=d)
        elif no_strength and not no_time:
            self.run(0x68A1F10, (0, cost, x), rcx=d, r9d=0)
        elif no_time and not no_strength:
            self.run(0x68A22E0, (0, cost, x), rcx=m, r9d=0)
        return tuple(struct.unpack("<f", self.u.mem_read(p, 4))[0] for p in (m, d))


def whole(x):
    """67A4700 to 67A4785: to the nearest whole number, one at the least."""
    n = int(x)
    return max(1, n + (x - n >= 0.5))


def skilled(own, luck=50):
    return min(100.0, max(0.0, own + 0.4 * luck - 20))


def raw(x, cost, no_time, no_strength, s=FULL):
    """The formula as read: strength, time."""
    if no_time and no_strength:
        return 1.0, 1.0
    if no_strength:
        return 1.0, x / cost / s["DUR"]
    if no_time:
        return (x / cost / s["DUR"]) ** (1 / s["SCALE"]), 1.0
    m = (x * s["T1"] / cost) ** (1 / (1 + s["SCALE"]))
    return m, m / s["T1"] / s["DUR"]


def effects():
    all_effects, herbs, _ = komp_alchemy_effects.load()
    used = {e for h in herbs.values() for e in h}
    return {k: (v[1], bool(v[0] & 0x80), bool(v[0] & 0x100)) for k, v in all_effects.items() if k in used and v[1] > 0}


def check(broken=False):
    code, seen, worst = Code(GAME if broken else FULL), 0, 0.0
    for own in (0, 5, 25, 50, 99, 100, 150):
        for luck in (30, 50, 100):
            a, b = code.skill(own, luck), skilled(own, luck)
            assert abs(a - b) < 1e-3, (own, luck, a, b)
            for pestle in (10, 25, 50, 75, 100):
                x = code.run(0x68A2420, (pestle, a))
                assert abs(x - (b + 0.25 * pestle)) < 1e-3
                for name, (cost, no_time, no_strength) in EFFECTS.items():
                    got, want = code.raw(x, cost, no_time, no_strength), raw(x, cost, no_time, no_strength)
                    for g, w in zip(got, want):
                        off = abs(g - w) / max(1e-6, abs(w))
                        worst = max(worst, off)
                        if off > 2e-4:
                            print("DIFFERS", name, "own", own, "luck", luck, "mortar", pestle, "code", got, "formula", want)
                            return 1
                        seen += 1
    print(f"the formula is the code of the game: {len(EFFECTS)} effects, {seen} numbers, worst difference {worst:.1e}")
    return 0


def law(skill):
    return math.log2(1 + skill / 100)


def show(name, title, pestle=50):
    cost, no_time, no_strength = EFFECTS[name]
    top = raw(100 + 0.25 * pestle, cost, no_time, no_strength)
    print(f"\n{title} ({name}, cost {cost:g}){' without a strength' if no_strength else ''}{' without a time' if no_time else ''}")
    print("Alchemy | today | law on the strength, time stands | law on both")
    for s in (5, 25, 50, 75, 100, 150, 200, 400):
        now = raw(skilled(s) + 0.25 * pestle, cost, no_time, no_strength)
        k = law(s)
        cell = lambda m, d: ("" if no_strength else str(whole(m))) + ("" if no_strength or no_time else " for ") + ("" if no_time else f"{whole(d)} s")
        print(f"{s:>5} | {cell(*now)} | {cell(top[0] * k, top[1])} | {cell(top[0] * k, top[1] * k)}")



# ---- the talk: 68A2CF0 with the numbers of Full, seen in the game on 24 December 2026, testcases/reports/2026-12-24_komp_further166.md
def price(skill, multiplier=0.875):
    return (0.33 * skill) ** 1.7 * multiplier


def chain(skill):
    """The mean number of bottles by his chain: the first always, bottle n with ceil(skill / n) %, from the perk at 25 on."""
    alive = total = 1.0
    if skill >= 25:
        for n in range(2, 400):
            alive *= min(1.0, math.ceil(skill / n) / 100)
            total += alive
    return total


def today(skill):
    """The mean number of bottles in Full today: the four DoubleCraftChance as read in the running game, 25, 25, 100, 100 %."""
    return 1 + (0 if skill < 25 else 0.25 if skill < 75 else 1)


def way(first, last, points, bottles, every):
    """Brews and bottles from one skill to another on the mean: one call of the game raises by one level at the most and keeps the rest."""
    skill, rest, n, made = first, 0.0, 0, 0.0
    while skill < last:
        n, made, rest = n + 1, made + bottles(skill), rest + points * (bottles(skill) if every else 1)
        if rest >= price(skill):
            rest, skill = rest - price(skill), skill + 1
    return n, made


def talk():
    ways = (("today, any herbs", 5, today, False), ("his numbers, 2 herbs", 10, chain, True), ("his, 3 herbs", 20, chain, True), ("his, 4 herbs", 40, chain, True),
            ("half, 2 herbs", 5, chain, True), ("half, 3 herbs", 10, chain, True), ("half, 4 herbs", 20, chain, True))
    print("brews for one level at 25, 50, 75, 100, 200, 400 | from 25 to 50 | to 100 | bottles made on the way to 100")
    for name, points, bottles, every in ways:
        one = [price(s) / (points * (bottles(s) if every else 1)) for s in (25, 50, 75, 100, 200, 400)]
        half, (n, made) = way(25, 50, points, bottles, every)[0], way(25, 100, points, bottles, every)
        print(f"{name:<22} " + " ".join(f"{x:7.1f}" for x in one) + f" | {half:5d} | {n:5d} | {made:6.0f}")
    print("\nbottles of one brew, mean: skill, today, his chain")
    for s in (10, 25, 50, 74, 75, 100, 122, 150, 161, 200, 400, 649):
        print(f"{s:>5} {today(s):5.2f} {chain(s):5.2f}")
    gain = sum(s ** 1.5 for s in range(25, 100))
    need = lambda level: 1940 + 60 * level ** 1.75
    print(f"\nthe hero himself: Alchemy from 25 to 100 brings {gain:.0f} points of his own experience, a level above 99 brings {99 ** 1.5:.0f} each time")
    for start in (5, 10, 20, 30):
        left, level = gain, start
        while left >= need(level):
            left, level = left - need(level), level + 1
        print(f"  from hero level {start}: to {level} and {100 * left / need(level):.0f} % of the next, a level asks for {need(start):.0f} at {start}")
    print("\nthings that raise Alchemy, own skill 100: raised by, strength of a potion, bottles, brews for a level with 4 herbs at 40")
    for more in (0, 10, 61, 122, 549):
        s = 100 + more
        print(f"  +{more:<4} x{law(s):.2f}  {chain(s):.2f}  {price(100) / 40 / chain(s):.1f}")


def main(command="check", *rest):
    global EFFECTS
    EFFECTS = effects()
    if command == "check":
        return check("broken" in rest)
    if command == "talk":
        talk()
        return 0
    for name, title in (("REHE", "Restore Health"), ("FOHE", "Fortify Health"), ("SHLD", "Shield"), ("DGHE", "Damage Health, a poison"), ("INVI", "Invisibility"), ("WABR", "Water Breathing"),
                        ("PARA", "Paralysis, a poison"), ("DSPL", "Dispel")):
        show(name, title)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
