"""Run KrinikOblivionMagicAltars on the game's own code, without the game. researches/NEW_magic_altars.md of the pack.

The pinned executable lies at its preferred address in this process, the plugin installs into that copy, then the changed places run in
Unicorn together with the plugin's own machine code. Mocks: the hero's attribute (slot 578), the cost of the item, his gold, the functions
that hand a number to the menu. Oracle: limit() and fee() below, written from the words of Nikolai and the table he agreed to.
What this stand cannot say: whether the page of the game accepts the longer sliders. The trial of 14 December did.

Usage: PYTHONPATH=.work/team21/pylib python komp_altars.py <folder with the plugin and fixture.dll> [pinned executable copy]
"""
import ctypes as ct
import hashlib
import math
from pathlib import Path
import random
import struct
import sys

import pefile
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn import x86_const as X

NAME = "KrinikOblivionMagicAltars"
work = Path(sys.argv[1]).resolve()
exe = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe")
with exe.open("rb") as stream:
    assert hashlib.file_digest(stream, "sha256").hexdigest() == "bb14a12bc70888904c026126efa143b97411f064e04577157a13c12e4110b8a0"
pe = pefile.PE(str(exe), fast_load=True)
BASE, SIZE = pe.OPTIONAL_HEADER.ImageBase, pe.OPTIONAL_HEADER.SizeOfImage
CODE = [(0x67a6000, 0x67aa000), (0x67bb000, 0x67c7000), (0x678c000, 0x678e000), (0x6881000, 0x6882000), (0x6937000, 0x6938000), (0x6617000, 0x6618000), (0x6820000, 0x6821000)]
SPELL, ENCHANT, MAG, AREA, DUR = 0x8fb5b08, 0x8fb5b18, 0x9485380, 0x9485410, 0x94853c8
MIN = {MAG: 0x94853a8, AREA: 0x94853e0, DUR: 0x9485390}
STOCK = {MAG: 100.0, AREA: 100.0, DUR: 120.0}
HERO = 0x941f708
FEES = {0x67c15d8: (1, SPELL), 0x67c1669: (6, SPELL), 0x67bcbd8: (0, SPELL), 0x67be59a: (0, SPELL), 0x67be5e7: (0, SPELL),
        0x67c18a2: (0, ENCHANT), 0x67c1967: (6, ENCHANT), 0x67c1a3b: (0, ENCHANT), 0x67a6630: (0, ENCHANT), 0x67a66ce: (0, ENCHANT),
        0x67a8818: (0, ENCHANT), 0x67a9682: (0, ENCHANT), 0x67a9701: (0, ENCHANT)}
LIMITS = {0x67c00c1: MAG, 0x67bfe01: AREA, 0x67c03f3: DUR}
BLOCKS = {0x67a6301: 25, 0x678ce50: 14, 0x67bfb55: 13, 0x67bfb69: 16, 0x67a952f: 5, 0x67c170b: 20, 0x67a82c9: 5}  # the staves since 0.2.0, komp_staves.py, and constant effects since 0.3.0
SHOP = (0x67c5b11, 0x67c5b2e, 0x67c6081)  # finished spells, never touched


def limit(setting, mind):
    """«на 100 были пределы 200.200.240», the curve goes on ever more slowly. Below 50 the line goes on down, interview 061 Q2, B."""
    s = max(mind, 1) if mind <= 100 else 100 + 50 * math.log(1 + (mind - 100) / 50)
    return math.floor(setting * s / 50 + .5)


def fee(cost, setting, mind):
    """Interview 075. Check the half-coin boundary independently with integer remainders."""
    if cost <= 0:
        return 0
    stock = math.floor(single(cost * setting))
    divisor = max(50, mind) ** 2
    coins, remainder = divmod(stock * 2500, divisor)
    return max(1, coins + (2 * remainder >= divisor))


def single(x):
    return struct.unpack("<f", struct.pack("<f", x))[0]


def fee_of_points(gold, mind):
    """The same words for a constant effect: gold is what the game asks, points times the price of a point."""
    return fee(gold, 1, mind) if gold else 0


# --- The rules themselves -------------------------------------------------------------------------------------------------
k32 = ct.WinDLL("kernel32", use_last_error=True)
k32.VirtualAlloc.restype, k32.VirtualAlloc.argtypes = ct.c_void_p, [ct.c_void_p, ct.c_size_t, ct.c_uint, ct.c_uint]
assert k32.VirtualAlloc(BASE, SIZE, 0x3000, 0x40) == BASE, "the preferred address is taken in this process"
fixture = ct.CDLL(str(work / "fixture.dll"))
fixture.testCopy.argtypes, fixture.testCopy.restype = [ct.c_void_p, ct.c_size_t], ct.c_uint
fixture.testLimit.argtypes, fixture.testLimit.restype = [ct.c_float, ct.c_int], ct.c_float
fixture.testFee.argtypes, fixture.testFee.restype = [ct.c_float, ct.c_int], ct.c_float
assert not hasattr(ct.CDLL(str(work / (NAME + ".dll"))), "testCopy"), "test entry in the shipped DLL"

agreed = {30: (60, 72, 1010), 50: (100, 120, 1010), 75: (150, 180, 449), 100: (200, 240, 253), 125: (241, 289, 162), 150: (269, 323, 112), 200: (310, 372, 63),
          250: (339, 406, 40), 300: (361, 433, 28)}
for mind, expected in ((49,6100),(50,6100),(51,5863),(100,1525),(200,381),(300,169),(400,95),(2**31-1,1)):
    got = fixture.testFee(6100, mind)
    assert got == expected, ("ring", mind, got, expected)
# Just below a half coin. Early float rounding would turn each of these into a tie.
for stock, mind, expected in ((6451,51,6200), (5668,53,5044), (19315,54,16559)):
    assert fee(stock, 1, mind) == expected
    assert fixture.testFee(stock, mind) == expected, ("premature rounding", stock, mind)
for mind, (power, seconds, gold) in agreed.items():
    got = fixture.testLimit(100, mind), fixture.testLimit(120, mind), fixture.testFee(1010, mind)
    assert got == (power, seconds, gold), (mind, got)
last = None
for mind in range(0, 1001):
    now = [fixture.testLimit(v, mind) for v in (100, 120)] + [fixture.testFee(p, mind) for p in (0, 3, 10, 11, 210, 1010, 250000)]
    assert now == [limit(100, mind), limit(120, mind)] + [fee(p, 1, mind) for p in (0, 3, 10, 11, 210, 1010, 250000)], (mind, now)
    assert not last or all(a >= b for a, b in zip(now[:2], last[:2])) and all(a <= b for a, b in zip(now[2:], last[2:])), "a step in the wrong direction"
    last = now
print("rules: the agreed table and 1001 values of Intelligence, limits never fall, fees never rise")

# --- Installation ---------------------------------------------------------------------------------------------------------


def fresh():
    for a, b in CODE:
        ct.memmove(BASE + a, pe.get_data(a, b - a), b - a)


def changed():
    return [a + i for a, b in CODE for i, (now, was) in enumerate(zip(ct.string_at(BASE + a, b - a), pe.get_data(a, b - a))) if now != was]


spans = {**{p: 8 for p in FEES}, **{p: 9 for p in LIMITS}}
fresh()
assert fixture.testCopy(BASE, SIZE) == 0
with_staves = 0x67a6303 in changed()  # the first two bytes of the block stay
checked = {**spans, **(BLOCKS if with_staves else {})}
refused = 0
for place, size in checked.items():
    for i in range(size):
        fresh()
        ct.c_ubyte.from_address(BASE + place + i).value ^= 0xff
        assert fixture.testCopy(BASE, SIZE) == place and changed() == [place + i], hex(place)
        refused += 1
fresh()
assert fixture.testCopy(BASE, SIZE) == 0
touched = changed()
assert set(touched) <= {p + i for p, n in checked.items() for i in range(n)} and all(any(p <= t < p + n for t in touched) for p, n in checked.items())
assert not any(s <= t < s + 8 for s in SHOP for t in touched), "the shop of finished spells"
assert fixture.testCopy(BASE, SIZE) and changed() == touched, "second installation"
NOW = {a: ct.string_at(BASE + a, b - a) for a, b in CODE}
target = lambda p: p + 5 + struct.unpack("<i", ct.string_at(BASE + p + 1, 4))[0]
board = min(target(p) for p in spans) & ~4095
assert all(ct.string_at(BASE + p, 1) == b"\xe8" and board <= target(p) < board + 4096 for p in spans)
print(f"install: {refused} altered bytes refused without a change, second call refused, {len(touched)} bytes changed, the shop untouched")

# --- Every place in the code of the game ----------------------------------------------------------------------------------
dll = pefile.PE(str(work / "fixture.dll"), fast_load=True)
DLL_AT, DLL_SIZE = fixture._handle, (dll.OPTIONAL_HEADER.SizeOfImage + 4095) & ~4095
STACK, HEAP, STOP = 0x800000, 0x1000000, 0x700000
GPR = [getattr(X, "UC_X86_REG_" + n) for n in "RAX RCX RDX RBX RBP RSI RDI R8 R9 R10 R11 R12 R13 R14 R15".split()]
XMM = [getattr(X, f"UC_X86_REG_XMM{i}") for i in range(16)]
SP, FLAGS, AX = X.UC_X86_REG_RSP, X.UC_X86_REG_EFLAGS, X.UC_X86_REG_RAX


class Game:
    def __init__(self, code, mind=None, spell=3.0, enchant=2.0):
        self.cpu = u = Uc(UC_ARCH_X86, UC_MODE_64)
        for a, b in CODE:
            u.mem_map(BASE + a, b - a)
            u.mem_write(BASE + a, code[a])
        u.mem_map(BASE + board, 4096)
        u.mem_write(BASE + board, ct.string_at(BASE + board, 4096))
        u.mem_map(DLL_AT, DLL_SIZE)
        u.mem_write(DLL_AT, ct.string_at(DLL_AT, DLL_SIZE))
        for page in sorted({x & ~4095 for x in (SPELL, ENCHANT, MAG, AREA, DUR, *MIN.values(), HERO)}):
            u.mem_map(BASE + page, 4096)
        for at, value in ((SPELL, spell), (ENCHANT, enchant), *STOCK.items(), *((MIN[x], 1.0) for x in MIN)):
            u.mem_write(BASE + at, struct.pack("<f", value))
        u.mem_map(STACK - 0x20000, 0x40000)
        u.mem_map(HEAP, 0x10000)
        u.mem_map(STOP, 0x1000)
        u.mem_write(STOP, b"\xc3" * 64)
        self.mind, self.mocks, self.calls = mind, {STOP + 1: self.attribute}, []
        if mind is not None:
            u.mem_write(HEAP, struct.pack("<Q", HEAP + 0x100))
            u.mem_write(HEAP + 0x100 + 0x578, struct.pack("<Q", STOP + 1))
            u.mem_write(BASE + HERO, struct.pack("<Q", HEAP))
        u.hook_add(UC_HOOK_CODE, self.step)

    def attribute(self):
        u = self.cpu
        assert u.reg_read(GPR[1]) == HEAP and u.reg_read(GPR[2]) & 0xffffffff == 1, "Intelligence is number 1 of the hero"
        assert u.reg_read(SP) % 16 == 8, "a stack the compiler does not expect"
        self.dirt()
        u.reg_write(AX, self.mind & 0xffffffff)

    def dirt(self):
        """What a called function may leave behind."""
        for r in (GPR[1], GPR[2], *GPR[7:11]):
            self.cpu.reg_write(r, random.getrandbits(64))
        for r in XMM[:6]:
            self.cpu.reg_write(r, random.getrandbits(128))

    def mock(self, rva, what):
        page = BASE + (rva & ~4095)
        try:
            self.cpu.mem_map(page, 4096)
        except UcError:
            pass
        self.cpu.mem_write(BASE + rva, b"\xc3")
        self.mocks[BASE + rva] = what

    def step(self, u, address, _size, _):
        if address in self.mocks:
            self.mocks[address]()

    def run(self, start, end):
        try:
            self.cpu.emu_start(BASE + start, BASE + end, count=200000)
        except UcError as error:
            raise AssertionError(f"{error} at {self.cpu.reg_read(X.UC_X86_REG_RIP):x}") from None
        assert self.cpu.reg_read(X.UC_X86_REG_RIP) == BASE + end, "did not arrive"


def low(value):
    return struct.unpack("<f", struct.pack("<I", value & 0xffffffff))[0]


ORIGINAL = {a: pe.get_data(a, b - a) for a, b in CODE}
random.seed(272)
runs = 0
for place, size in spans.items():
    for mind in (None, 0, 1, 49, 50, 51, 77, 99, 100, 101, 160, 300, -5):
        cost = random.choice((0.0, .4, 3.3, 9.9, 70.02, 336.67, 5000.5, 123456.0))
        spell, enchant = random.choice(((3.0, 2.0), (1.0, 1.0), (10.0, .5)))
        reg = FEES[place][0] if place in FEES else 14
        before = {r: random.getrandbits(64) for r in GPR} | {r: random.getrandbits(128) for r in XMM}
        before[XMM[reg]] = before[XMM[reg]] >> 32 << 32 | struct.unpack("<I", struct.pack("<f", cost))[0]
        flags, after = 0x202 | random.choice((0, 1, 0x40, 0x80, 0x8c5)), []
        for code in (NOW, ORIGINAL):
            g = Game(code, mind, spell, enchant)
            u = g.cpu
            stack = bytes(random.getrandbits(8) for _ in range(0x200))
            u.mem_write(STACK, stack)
            u.reg_write(SP, STACK)
            u.reg_write(FLAGS, flags)
            for r, value in before.items():
                u.reg_write(r, value)
            g.run(place, place + size)
            assert u.reg_read(SP) == STACK and bytes(u.mem_read(STACK, 0x200)) == stack, "the stack of the caller"
            after.append({r: u.reg_read(r) for r in before} | {FLAGS: u.reg_read(FLAGS)})
        mine, stock = after
        answer = XMM[reg]
        assert {r: v for r, v in mine.items() if r != answer} == {r: v for r, v in stock.items() if r != answer}, f"{place:x} changes another register"
        assert mine[answer] >> 32 == stock[answer] >> 32, f"{place:x} changes the upper part"
        if mind is None:
            want = low(stock[answer])
        elif place in FEES:
            want = fee(low(before[answer]), {SPELL: spell, ENCHANT: enchant}[FEES[place][1]], max(mind, 0))
        else:
            want = limit(STOCK[LIMITS[place]], max(mind, 0))
        assert low(mine[answer]) == want, (hex(place), mind, cost, low(mine[answer]), want)
        runs += 1
print(f"places: {runs} runs over {len(spans)} places, right number, every other register, the flags and the stack as the game leaves them")

# --- The purchase of a spell: 67BCBC8 to the branch at 67BCBF2 --------------------------------------------------------------
bought = 0
for mind in (20, 50, 75, 99, 100, 250):
    for cost in (1.0, 112.3, 336.67, 5000.0):
        price = fee(cost, 3.0, mind)
        for gold in (0, 9, 10, price - 1, price, price + 1, 10 ** 6):
            g = Game(NOW, mind)
            u = g.cpu
            item = HEAP + 0x2000
            u.mem_write(item + 0x48, struct.pack("<Q", HEAP + 0x2100))
            u.mem_write(HEAP + 0x2100, struct.pack("<Q", STOP + 8))

            def price_of():
                g.dirt()
                u.reg_write(XMM[0], struct.unpack("<I", struct.pack("<f", cost))[0])
            g.mocks[STOP + 8] = price_of
            g.mock(0x65b1210, lambda: (g.dirt(), u.reg_write(AX, gold)))
            u.reg_write(X.UC_X86_REG_R10, item)
            u.reg_write(SP, STACK)
            g.run(0x67bcbc8, 0x67bcbf2)
            assert u.reg_read(X.UC_X86_REG_EBP) == price
            u.emu_start(BASE + 0x67bcbf2, 0, count=1)
            refusal = u.reg_read(X.UC_X86_REG_RIP) == BASE + 0x67bcd13
            assert refusal == (gold < price), (mind, cost, gold, price)
            bought += 1
print(f"purchase of a spell: {bought} cases including one short, exact and one over")

# --- The altar of enchanting keeps the fee it takes: 67A8809 to 67A8829 ------------------------------------------------------
for mind in (30, 50, 80, 100, 400):
    for cost in (2.0, 105.4, 1234.5):
        g = Game(NOW, mind)
        u = g.cpu
        menu, item = HEAP + 0x3000, HEAP + 0x2000
        u.mem_write(menu + 0x50, struct.pack("<Q", item))
        u.mem_write(item + 0x48, struct.pack("<Q", HEAP + 0x2100))
        u.mem_write(HEAP + 0x2100, struct.pack("<Q", STOP + 8))
        g.mocks[STOP + 8] = lambda: (g.dirt(), u.reg_write(XMM[0], struct.unpack("<I", struct.pack("<f", cost))[0]))
        u.reg_write(X.UC_X86_REG_R13, menu)
        u.reg_write(SP, STACK)
        g.run(0x67a8809, 0x67a8829)
        assert struct.unpack("<i", u.mem_read(menu + 0x70, 4))[0] == fee(cost, 2.0, mind), (mind, cost)
print("altar of enchanting: the stored sum is the fee, 15 cases")

# --- Constant effects of armour and jewellery: the page of the effect, 67C1708 to 67C1723, and the sum of the altar, 67A829E to 67A8829 ------
told = 0
for mind in (None, 0, 30, 50, 80, 99, 100, 101, 400):
    for points, price in ((61, 100.0), (31, 100.0), (6, 100.0), (1, 5.0), (25, 37.5), (0, 100.0)):
        gold = math.floor(single(points * price))
        g = Game(NOW, mind)
        u = g.cpu
        row, item, effect = HEAP + 0x2000, HEAP + 0x2200, HEAP + 0x2400
        u.mem_write(row, struct.pack("<Q", item))
        u.mem_write(item + 0x28, struct.pack("<Q", effect))
        u.mem_write(effect + 0x10c, struct.pack("<f", price))
        kept = {r: random.getrandbits(32) for r in (GPR[3], GPR[5], X.UC_X86_REG_R12, X.UC_X86_REG_R13, X.UC_X86_REG_R14)}
        for r, value in kept.items():
            u.reg_write(r, value)
        u.reg_write(XMM[8], 0x1234)
        u.reg_write(GPR[6], row)
        u.reg_write(X.UC_X86_REG_R15, points)
        u.reg_write(SP, STACK)
        g.run(0x67c1708, 0x67c1723)
        want = gold if mind is None else fee_of_points(gold, mind)
        # The game compares the unrounded number with the purse, without a hero ours is that number.
        assert u.reg_read(X.UC_X86_REG_EDI) == want and low(u.reg_read(XMM[6])) == (single(points * price) if mind is None else want), (mind, points, price, u.reg_read(X.UC_X86_REG_EDI), want)
        assert all(u.reg_read(r) == v for r, v in kept.items()) and u.reg_read(XMM[8]) == 0x1234 and u.reg_read(SP) == STACK
        told += 1
    for golds in ((6100,), (6100, 3100), (4, 3), (2, 2), (0,)):
        g = Game(NOW, mind)
        u = g.cpu
        menu, nodes = HEAP + 0x3000, HEAP + 0x3800
        # The loop is entered where it adds one effect to the sum: xmm1 is its gold. The list behind it holds the rest.
        g.mock(0x6640140, g.dirt)
        for i, gold in enumerate(golds):
            u.reg_write(XMM[1], struct.unpack("<I", struct.pack("<f", float(gold)))[0])
            u.reg_write(X.UC_X86_REG_R13, menu)
            u.reg_write(X.UC_X86_REG_R12, 0)
            u.reg_write(GPR[6], nodes)
            u.mem_write(nodes + 0x10, struct.pack("<Q", 0 if i == len(golds) - 1 else nodes + 0x108))
            u.reg_write(SP, STACK)
            g.run(0x67a8298, 0x67a8829 if i == len(golds) - 1 else 0x67a8220)
        whole = sum(golds)
        want = whole if mind is None else fee_of_points(whole, mind)
        assert struct.unpack("<i", u.mem_read(menu + 0x70, 4))[0] == want and u.reg_read(SP) == STACK, (mind, golds, struct.unpack("<i", u.mem_read(menu + 0x70, 4))[0], want)
        told += 1
print(f"constant effects: {told} cases, page and altar, 6100 gold become 1525 at 100, two effects are one work")

# --- The slider of the strength: 67C00B8 to 67C0169, what the menu is told ----------------------------------------------------
for mind in (10, 50, 100, 150):
    g = Game(NOW, mind)
    u, told = g.cpu, {}
    g.mock(0x6562a10, g.dirt)

    def tell():
        told[u.reg_read(GPR[2]) & 0xffffffff] = low(u.reg_read(XMM[2]))
        g.dirt()
    g.mock(0x66f55c0, tell)
    u.mem_map(BASE + 0x8fac000, 4096)
    page = HEAP + 0x4000
    u.reg_write(GPR[14], page)
    u.reg_write(SP, STACK)
    for r, value in ((11, 10.0), (7, 1.0), (12, 0.0)):
        u.reg_write(XMM[r], struct.unpack("<I", struct.pack("<f", value))[0])
    u.reg_write(X.UC_X86_REG_R12, 0)
    g.run(0x67c00b8, 0x67c0169)
    assert told[0xfaf] == 1 and told[0xfb0] == limit(100, mind), (mind, told)
print("slider of the strength: from 1 to 20, 100, 200 and 269 at Intelligence 10, 50, 100 and 150")
print("ALL PASS")
