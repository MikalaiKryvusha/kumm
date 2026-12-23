"""The staves of KrinikOblivionMagicAltars 0.2.0 on the game's own code, without the game: komp_staves.py <folder with the plugin and fixture.dll>.

Runs komp_altars.py first, it proves that the older places still hold, and takes its stand over: the executable at its own address, the
plugin installed into that copy, Unicorn. Then the five blocks of the staves run beside the original code. Everything that is not a staff has
to come out as in the game. Oracle: the kinds of 69374B0, the function that throws an enchantment off at the next load.
What this stand cannot say: whether the page of the game shows the button, and whether a staff casts on its owner. PYTHONPATH as in komp_altars.py.
"""
from pathlib import Path
import runpy
import struct
import sys

ns = runpy.run_path(str(Path(__file__).with_name("komp_altars.py")))
Game, NOW, ORIGINAL, HEAP, STACK, GPR, AX, SP, X = (ns[k] for k in "Game NOW ORIGINAL HEAP STACK GPR AX SP X".split())
BLOCKS = ns["BLOCKS"]
assert BLOCKS and ns["with_staves"], "this plugin has no staves"
RAX, RCX, RDX, RBX, RBP, RSI, RDI, R8 = GPR[:8]
R12, R13, R14, R15 = GPR[11:15]
KEPT = (RBX, RBP, RDI, R12, R14, R15)
SELF, TOUCH, TARGET = 0, 1, 2
FLAG = {SELF: 0x10, TOUCH: 0x20, TARGET: 0x40}
THINGS = {"blade": (0x21, 0), "two hands": (0x21, 1), "blunt": (0x21, 2), "staff": (0x21, 4), "bow": (0x21, 5), "armour": (0x14, 4), "clothes": (0x16, 4)}
MENU, ALTAR, ENCH, ITEM, FORM, LISTS, EFFECT, SETTING = (HEAP + 0x1000 * i for i in range(1, 9))


def game(code, thing="staff"):
    g = Game(code)
    u, (kind, weapon) = g.cpu, THINGS[thing]
    q = lambda at, v: u.mem_write(at, struct.pack("<Q", v))
    d = lambda at, v: u.mem_write(at, struct.pack("<I", v & 0xffffffff))
    get = lambda at: struct.unpack("<i", u.mem_read(at, 4))[0]
    u.mem_write(FORM + 8, bytes([kind]))
    u.mem_write(FORM + 0x118, bytes([weapon]))
    q(ITEM + 0x10, FORM)
    q(ALTAR + 0x50, ENCH)
    q(ALTAR + 0x60, ITEM)
    for i, r in enumerate(KEPT):
        u.reg_write(r, 0x5151000 + i)
    u.reg_write(SP, STACK)
    return g, u, q, d, get


def effect(q, d, n, flags, at_range):
    e, s = EFFECT + 0x100 * n, SETTING + 0x200 * n
    q(e + 0x28, s)
    d(s + 0xb0, flags)
    d(e + 0x18, at_range)
    return e, s


# --- The altar notes the kind: 67A6301 to 67A631A ---------------------------------------------------------------------------
for thing in THINGS:
    seen = []
    for code in (NOW, ORIGINAL):
        g, u, q, d, get = game(code, thing)
        u.reg_write(RBX, ALTAR)
        u.reg_write(RDI, ITEM)
        u.reg_write(RSI, 0)
        g.run(0x67a6301, 0x67a631a)
        seen.append((get(ENCH + 0x90), [u.reg_read(r) for r in (*KEPT, SP)]))
    (mine, kept), (stock, kept_stock) = seen
    assert kept == kept_stock and stock == (2 if THINGS[thing][0] == 0x21 else 3)
    assert mine == (1 if thing == "staff" else stock), (thing, mine)
print("altar: a staff gets the kind 1, six other things the kind of the game")

# --- The sigil stone: 678CE50 to 678CE5E ------------------------------------------------------------------------------------
for thing in THINGS:
    seen = []
    for code in (NOW, ORIGINAL):
        g, u, q, d, get = game(code, thing)
        a, _ = effect(q, d, 0, FLAG[SELF] | FLAG[TOUCH] | FLAG[TARGET], TOUCH)
        b, _ = effect(q, d, 1, FLAG[TOUCH], TOUCH)
        c, _ = effect(q, d, 2, FLAG[TARGET], TARGET)
        for at, what, then in ((ENCH + 0x50, a, LISTS), (LISTS, b, LISTS + 0x10), (LISTS + 0x10, c, 0)):
            q(at, what)
            q(at + 8, then)
        u.reg_write(R15, ENCH)
        u.reg_write(RSI, FORM)
        u.reg_write(R12, int(THINGS[thing][0] != 0x21))
        g.run(0x678ce50, 0x678ce5e)
        seen.append((get(ENCH + 0x90), [get(x + 0x18) for x in (a, b, c)], [u.reg_read(r) for r in (*KEPT, RSI, SP)]))
    mine, stock = seen
    assert mine[2] == stock[2] and stock[1] == [TOUCH, TOUCH, TARGET]
    assert mine[:2] == ((1, [TARGET, TOUCH, TARGET]) if thing == "staff" else stock[:2]), (thing, mine)
print("sigil stone: the same, and the effects of a staff go to the target where they can")

# --- The page of an effect: 67BFB55 to the button 67BFB79 or without it 67BFBBC -----------------------------------------------
SHOWN, HIDDEN, runs = 0x67bfb79, 0x67bfbbc, 0
for thing in (*THINGS, "spell", "nothing"):
    for fresh in (0, 1):
        for allowed in range(1, 8):
            ranges = [r for r in range(3) if allowed >> r & 1]
            for opened in ranges:
                seen = []
                for code in (NOW, ORIGINAL):
                    g, u, q, d, get = game(code, thing if thing in THINGS else "staff")
                    e, _ = effect(q, d, 0, sum(FLAG[r] for r in ranges), opened)
                    q(MENU + 0x110, e)
                    q(MENU + (0xe8 if thing == "spell" else 0xf0), ALTAR)
                    if thing == "nothing":
                        q(ALTAR + 0x60, 0)
                    u.mem_write(STACK + 0x30, bytes([fresh]))
                    u.reg_write(R15, MENU)
                    u.reg_write(RSI, MENU + 0x110)
                    u.reg_write(R13, len(ranges))
                    came = []
                    for x in (SHOWN, HIDDEN):
                        g.mocks[ns["BASE"] + x] = lambda x=x: (came.append(x), u.emu_stop())
                    u.emu_start(ns["BASE"] + 0x67bfb55, 0, count=100000)
                    assert len(came) == 1, "left the block"
                    seen.append((came[0], get(e + 0x18), get(MENU + 0x104), [u.reg_read(r) for r in (*KEPT, RSI, R13, SP)]))
                mine, stock = seen
                assert mine[3] == stock[3], "a register of the page"
                want = TARGET if thing == "staff" and fresh and TARGET in ranges else opened
                assert mine[1] == mine[2] == want and stock[1] == stock[2] == opened, (thing, fresh, ranges, mine[:3])
                shows = thing in ("staff", "spell") and len(ranges) > 1
                assert mine[0] == (SHOWN if shows else HIDDEN), (thing, ranges)
                assert thing == "staff" or mine == stock
                runs += 1
print(f"page: {runs} openings, the button for spells as before and for staves, a new effect of a staff starts at the target")

# --- What the altar offers: 67A952F to 67A9534 --------------------------------------------------------------------------------
ENCHANTING, SPELLS, runs = 0x1000, 0x800, 0
for thing in THINGS:
    for name in (b"FIDG", b"LOCK", b"OPEN", b"CHRM"):
        for flags in range(32):
            bits = sum(b for i, b in enumerate((*FLAG.values(), ENCHANTING, SPELLS)) if flags >> i & 1)
            seen = []
            for code in (NOW, ORIGINAL):
                g, u, q, d, get = game(code, thing)
                _, s = effect(q, d, 0, bits, 0)
                u.mem_write(s + 0x110, name)
                g.mock(0x6bfc4d6, lambda: (g.dirt(), u.reg_write(AX, FORM)))
                u.reg_write(RCX, ITEM)
                u.reg_write(RDX, s)
                u.reg_write(R8, 1)
                g.run(0x67a952f, 0x67a9534)
                seen.append((u.reg_read(AX) & 0xff, [u.reg_read(r) for r in (*KEPT, SP)]))
            (mine, kept), (stock, kept_stock) = seen
            assert kept == kept_stock
            want = bits & (ENCHANTING | SPELLS) and bits & (FLAG[TOUCH] | FLAG[TARGET]) and name not in (b"LOCK", b"OPEN") if thing == "staff" else stock
            assert bool(mine) == bool(want), (thing, name, hex(bits), mine, want)
            runs += 1
print(f"offered effects: {runs} cases, a staff takes what can be cast at somebody, everything else as in the game")
print("STAVES PASS")
