"""Replay KrinikOblivionSmartSoulGems on the game's own code, without the game. Plan 101.

The pinned executable lies at its preferred address in this process and in Unicorn. The plugin installs into the first
copy, then its own machine code runs in Unicorn beside the game's. The game's list functions, settings and call sites
are real. Mocks: allocator, memset, locks, dynamic_cast, the message and the container of the owner's base form.
Oracle for the choice of gems: pour() below, written from the rules of plan 101. On 22 December it gave the same gems
as soul.lua, the older rules model, in every inventory.

Usage: PYTHONPATH=.work/poison255/python python komp_souls101.py <folder with the plugin and fixture.dll> [cases]
"""
from collections import Counter
import ctypes as ct
from pathlib import Path
import msvcrt
import random
import re
import struct
import sys
import time as clock

import pefile
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn.x86_const import (UC_X86_REG_GS_BASE, UC_X86_REG_RAX as AX, UC_X86_REG_RCX as CX, UC_X86_REG_RDI as DI,
                               UC_X86_REG_RDX as DX, UC_X86_REG_RIP, UC_X86_REG_RSP as SP, UC_X86_REG_R8 as R8, UC_X86_REG_R9 as R9, UC_X86_REG_XMM1 as XMM1)

NAME = "KrinikOblivionSmartSoulGems"
work = Path(sys.argv[1]).resolve()
rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 400
exe = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe")
pe = pefile.PE(str(exe), fast_load=True)
BASE, SIZE = pe.OPTIONAL_HEADER.ImageBase, pe.OPTIONAL_HEADER.SizeOfImage
CODE = [(0x6579000, 0x6581000), (0x6614000, 0x6623000), (0x6640000, 0x664a000), (0x675d000, 0x675e000),
        (0x6770000, 0x6771000), (0x67b4000, 0x67b5000), (0x67fc000, 0x67ff000), (0x6930000, 0x6931000),
        (0x69ab000, 0x69ac000), (0x6841000, 0x6842000), (0x683e000, 0x683f000)]
DATA = [(0x861f000, 0x8620000), (0x8648000, 0x864a000), (0x870f000, 0x8711000)]
WRITABLE = [(0x8fac000, 0x8fae000), (0x8fb8000, 0x8fb9000), (0x941e000, 0x9420000), (0x947f000, 0x9480000),
            (0x94e3000, 0x94e4000)]
SETTINGS = (0x8fb8490, 0x8fb84b0, 0x8fb84d0, 0x8fb84f0, 0x8fb8510)
ALLOC, CAST, MEMSET, FREE = 0x4702cb0, 0x6bfc4d6, 0x4597b10, 0xd989c0
LOCK, UNLOCK, SHOW, IN_BASE, BASE_COUNT = 0x4ed3c50, 0x4ed3fd0, 0x656c7f0, 0x67de410, 0x67de3a0
CONTAINER = 0x6580a20
MOCKS = (ALLOC, CAST, MEMSET, FREE, LOCK, UNLOCK, SHOW, IN_BASE, BASE_COUNT, CONTAINER)
TIB, HEAP, STACK, STOP = 0x10000, 0x1000000, 0x800000, 0x700000
# What a soul of size 1 to 5 gives. The game's numbers, and others to prove that the plugin reads the settings.
CHARGE, OTHER, STEP = (0, 150, 300, 800, 1200, 1600), (0, 100, 250, 600, 900, 2000), 50
EMPTY = {0x23d67: 1, 0x23d69: 2, 0x15b8b: 3, 0x15b8c: 4, 0x15b8e: 5, 0x192: 5, 0x193: 5}
# The gems that are born with a soul: form -> (soul, capacity).
BORN = dict(zip(range(0x382d1, 0x382e0), [(soul, size) for size in range(1, 6) for soul in range(1, size + 1)]))
GEMS = EMPTY | {form: size for form, (_, size) in BORN.items()}

k = ct.WinDLL("kernel32", use_last_error=True)
k.VirtualAlloc.restype, k.VirtualAlloc.argtypes = ct.c_void_p, [ct.c_void_p, ct.c_size_t, ct.c_uint, ct.c_uint]
assert k.VirtualAlloc(BASE, SIZE, 0x3000, 0x40) == BASE, "the preferred address is taken in this process"
fixture = ct.CDLL(str(work / "fixture.dll"))
fixture.testCopy.argtypes, fixture.testCopy.restype = [ct.c_void_p], ct.c_bool
assert not hasattr(ct.CDLL(str(work / (NAME + ".dll"))), "testCopy"), "test entry in the shipped DLL"


def fresh():
    for a, b in CODE:
        ct.memmove(BASE + a, pe.get_data(a, b - a), b - a)


def changed():
    out = []
    for a, b in CODE:
        now, was = ct.string_at(BASE + a, b - a), pe.get_data(a, b - a)
        out += [a + i for i in range(b - a) if now[i] != was[i]]
    return out


def size_for(charge, scale):
    return max(i for i in range(1, 6) if i == 1 or scale[i] <= charge)


def pour(gems, size, person, scale):
    """The rules. gems: [form, charge] in the order of the inventory. Returns the part of the soul that found no room."""
    soul = rest = scale[size]

    def rank(gem):
        form, charge = gem
        room = scale[GEMS[form]] - charge
        # Partly filled first, black gems last, an empty gem that holds the whole soul before a smaller one, least room.
        return charge == 0, form == 0x192, charge == 0 and room < soul, room

    for gem in sorted((g for g in gems if not person or g[0] == 0x192), key=rank):
        taken = min(rest, scale[GEMS[gem[0]]] - gem[1])
        gem[1] += taken
        rest -= taken
    return rest


# --- Installation -----------------------------------------------------------------------------------------------------
calls = [0x69ab633, 0x675d9ee, 0x675d9f5, 0x67702b0, 0x67702b7, 0x67b40f6, 0x67b40fd, 0x67b41b1, 0x67b41b8]
refused = 0
for spot in [0x66401d0, 0x6640271, *calls, *(c + 1 for c in calls), *(c + 4 for c in calls)]:
    fresh()
    broken = ct.c_ubyte.from_address(BASE + spot)
    broken.value ^= 0xff
    assert not fixture.testCopy(BASE) and changed() == [spot], hex(spot)
    refused += 1
fresh()
STOCK = {a: pe.get_data(a, b - a) for a, b in CODE}
assert fixture.testCopy(BASE)
touched = changed()
allowed = set(range(0x66401d0, 0x6640272)) | {c + i for c in calls for i in range(1, 5)}
assert touched and set(touched) <= allowed
assert not fixture.testCopy(BASE) and changed() == touched, "second installation"
MINE = {a: ct.string_at(BASE + a, b - a) for a, b in CODE}
print(f"install: {refused} altered bytes refused without a change, second call refused, {len(touched)} bytes changed")

dll = pefile.PE(str(work / "fixture.dll"), fast_load=True)
DLL_AT, DLL_SIZE = fixture._handle, (dll.OPTIONAL_HEADER.SizeOfImage + 4095) & ~4095
DLL_BYTES = ct.string_at(DLL_AT, DLL_SIZE)


class Game:
    """One world: an inventory of soul gems in the memory of the emulator."""

    def __init__(self, code, scale=CHARGE):
        self.scale = scale
        self.cpu = u = Uc(UC_ARCH_X86, UC_MODE_64)
        for a, b in CODE:
            u.mem_map(BASE + a, b - a)
            u.mem_write(BASE + a, code[a])
        for a, b in DATA + WRITABLE:
            u.mem_map(BASE + a, b - a)
            u.mem_write(BASE + a, pe.get_data(a, b - a).ljust(b - a, b"\0"))
        for page in {m & ~4095 for m in MOCKS}:
            if not any(a <= page < b for a, b in CODE):
                u.mem_map(BASE + page, 4096)
        for m in MOCKS:
            u.mem_write(BASE + m, b"\xc3")
        u.mem_map(DLL_AT, DLL_SIZE)
        u.mem_write(DLL_AT, DLL_BYTES)
        u.mem_map(TIB, 0x10000)
        u.mem_map(HEAP, 0x400000)
        u.mem_map(STOP, 0x1000)
        u.mem_map(STACK - 0x40000, 0x80000)
        # gs:[58] -> the thread's slots -> slot 0, where the game caches the last looked up list.
        u.mem_write(TIB + 0x58, struct.pack("<Q", TIB + 0x1000))
        u.mem_write(TIB + 0x1000, struct.pack("<Q", TIB + 0x2000))
        u.reg_write(UC_X86_REG_GS_BASE, TIB)
        u.mem_write(BASE + 0x94e3088, bytes(4))
        for place, value in zip(SETTINGS, scale[1:]):
            u.mem_write(BASE + place, struct.pack("<i", value))
        self.top, self.freed, self.messages, self.types, self.forms = HEAP, 0, 0, {}, {}
        self.base = None
        u.hook_add(UC_HOOK_CODE, self.mock)
        self.creature, self.person, self.dead = (self.new(0x200) for _ in range(3))
        self.types = {self.creature: 0x8fe5280, self.person: 0x8fe4be8}
        vtable = self.new(0x400)
        u.mem_write(vtable + 0x310, struct.pack("<Q", STOP + 0x100))
        u.mem_write(vtable + 0x350, struct.pack("<Q", STOP + 0x110))  # is it an actor
        u.mem_write(STOP + 0x100, b"\xc3")
        u.mem_write(STOP + 0x110, b"\xb0\x01\xc3")
        u.mem_write(self.dead, struct.pack("<Q", vtable))
        self.container = self.new(0x40)
        # The game compares with the pointer of the black gem's form.
        for form in GEMS:
            self.form(form, BORN.get(form, (0,))[0])
        u.mem_write(BASE + 0x941e9f0, struct.pack("<Q", self.forms[0x192]))
        owner = self.new(0x400)
        u.mem_write(owner, struct.pack("<Q", vtable))
        u.mem_write(BASE + 0x941f708, struct.pack("<Q", owner))  # the player
        self.inventory = self.new(0x18)
        u.mem_write(self.inventory, struct.pack("<QQ", self.new(0x10), owner))
        self.items = []

    def new(self, size):
        at = self.top
        self.top += (size + 31) & ~15
        self.cpu.mem_write(at, bytes(size))
        return at

    def form(self, number, base_soul=0, capacity=None):
        at = self.new(0x100)
        self.cpu.mem_write(at + 0x10, struct.pack("<I", number))
        self.cpu.mem_write(at + 0xe0, bytes([base_soul, capacity or GEMS.get(number, 5)]))
        self.forms[number], self.types[at] = at, 0x8fe60f0
        return at

    def mock(self, u, x, _size, _):
        if x == STOP + 0x100:
            u.reg_write(AX, self.base)
            return
        x -= BASE
        if x == ALLOC:
            u.reg_write(AX, self.new(u.reg_read(CX)))
        elif x == CAST:
            source, target = u.reg_read(CX), u.reg_read(R9) - BASE
            u.reg_write(AX, source if self.types.get(source) == target else 0)
        elif x == MEMSET:
            u.mem_write(u.reg_read(CX), bytes([u.reg_read(DX) & 0xff]) * u.reg_read(R8))
            u.reg_write(AX, u.reg_read(CX))
        elif x == FREE:
            self.freed += 1
        elif x == SHOW:
            self.messages += 1
        elif x in (IN_BASE, BASE_COUNT):
            u.reg_write(AX, 0)
        elif x == CONTAINER:
            u.reg_write(AX, self.container)

    def run(self, start, stop=None, **registers):
        u, stack = self.cpu, STACK
        u.mem_write(stack, struct.pack("<Q", STOP))
        u.reg_write(SP, stack)
        for register, value in dict(CX=CX, DX=DX, DI=DI).items():
            u.reg_write(value, registers.get(register, 0))
        end = STOP if stop is None else BASE + stop
        try:
            u.emu_start(BASE + start, end, count=2000000)
        except UcError as e:
            raise AssertionError(f"{start:x}: {e} at {u.reg_read(UC_X86_REG_RIP) - BASE:x}") from e
        assert u.reg_read(UC_X86_REG_RIP) == end, "did not return"
        assert u.reg_read(SP) == (stack + 8 if stop is None else stack), "stack"
        return u.reg_read(AX)

    def q(self, at, form="<Q"):
        return struct.unpack(form, self.cpu.mem_read(at, struct.calcsize(form)))[0]

    def data_list(self, charge, count, owned=False, size=None, time=None):
        """A data list made by the game's own setters."""
        at = self.new(0x20)
        self.run(0x6614fc0, CX=at)
        if owned:  # an unrelated entry, here the health of an item, has to survive a split
            self.cpu.reg_write(XMM1, struct.unpack("<I", struct.pack("<f", 7.0))[0])
            self.run(0x6620360, CX=at)
        if count > 1:
            self.run(0x66204c0, CX=at, DX=count)
        if charge or size:
            size = size or size_for(charge, self.scale)
            self.run(0x6621e80, CX=at, DX=size)
            if time is None and charge and charge != self.scale[size]:
                time = charge
        if time is not None:
            self.set_time(at, time)
        return at

    def set_time(self, at, time):
        self.cpu.reg_write(XMM1, struct.unpack("<I", struct.pack("<f", time))[0])
        self.run(0x6622340, CX=at)

    def item(self, form, count, lists=()):
        at = self.new(0x18)
        self.cpu.mem_write(at + 8, struct.pack("<iIQ", count, 0, self.forms[form]))
        if lists:
            head = self.new(0x10)
            self.cpu.mem_write(at, struct.pack("<Q", head))
            for entry in lists:
                self.run(0x6579740, CX=head, DX=entry)
        self.run(0x6579740, CX=self.q(self.inventory), DX=at)
        self.items.append(at)
        return at

    def extras(self, at):
        out, node = {}, self.q(at + 8)
        while node:
            kind = self.q(node + 8, "<B")
            assert kind not in out, "the same entry twice"
            out[kind] = self.q(node + 0x18, {0x2f: "<b", 0x2d: "<f", 0x2e: "<f", 0x2a: "<h"}[kind])
            node = self.q(node + 0x10)
        for kind in range(0x80):  # the bit map has to agree with the entries
            assert bool(self.q(at + 0x10 + kind // 8, "<B") >> kind % 8 & 1) == (kind in out), "bit map"
        return out

    def lists(self, item):
        node, out = self.q(item), []
        while node:
            if entry := self.q(node):
                out.append(entry)
            node = self.q(node + 8)
        return out

    def gems(self):
        """Every single gem as (form, charge), read without the plugin."""
        out, node = [], self.q(self.inventory)
        while node:
            if item := self.q(node):
                form, plain = self.q(self.q(item + 0x10) + 0x10, "<I"), self.q(item + 8, "<i")
                born = self.q(self.q(item + 0x10) + 0xe0, "<B")
                for entry in self.lists(item):
                    data = self.extras(entry)
                    count, size, time = data.get(0x2a, 1), data.get(0x2f, 0), data.get(0x2d)
                    assert count > 0 and 0 <= size <= 5
                    if size and time is not None:
                        assert time == int(time) and size_for(int(time), self.scale) == size and time != self.scale[size], (size, time)
                    out += [(form, int(time) if size and time is not None else self.scale[size or born])] * count
                    plain -= count
                assert plain >= 0
                out += [(form, self.scale[born])] * plain
            node = self.q(node + 8)
        return sorted(out)

    def trap(self, size, person=False):
        self.base = self.person if person else self.creature
        self.cpu.mem_write(self.creature + 0x1ec, struct.pack("<H", size))
        return self.run(0x69ab633, 0x69ab638, CX=self.inventory, DX=self.dead) & 0xff


# --- What the menus read ----------------------------------------------------------------------------------------------
def signed(x):
    return struct.unpack("<i", struct.pack("<I", x & 0xffffffff))[0]


SITES = {"altar row": (0x675d9ee, 0x675d9fa, "CX"), "inventory row": (0x67702b0, 0x67702bc, "CX"),
         "recharge": (0x67b40f3, 0x67b4102, "DI"), "recharge page": (0x67b41ae, 0x67b41bd, "DI")}
for scale in (CHARGE, OTHER):
    old, new = Game(STOCK, scale), Game(MINE, scale)
    for charge in range(0, scale[5] + 1, STEP):
        a, b = (g.item(0x15b8e, 1, [g.data_list(charge, 1)] if charge else ()) for g in (old, new))
        plain = scale[size_for(charge, scale)] if charge else 0
        assert signed(new.run(0x66401d0, CX=b)) == (charge or -1), (scale, charge)
        assert signed(old.run(0x66401d0, CX=a)) == (plain or -1)
        for site, (start, stop, register) in SITES.items():
            assert signed(new.run(start, stop, **{register: b})) == charge, (site, charge)
            assert signed(old.run(start, stop, **{register: a})) == plain, site
    # A gem born full, an object that is no gem, an item of another list, a field that disagrees with the size.
    for g in (old, new):
        g.form(0x999, base_soul=4)
        born, other = g.item(0x999, 1), g.item(0x192, 1)
        g.types[g.forms[0x192]] = 0
        assert signed(g.run(0x66401d0, CX=born)) == scale[4] and signed(g.run(0x66401d0, CX=other)) == -1
    for size, time in ((3, scale[4]), (5, scale[5] - 1), (1, 0), (2, -5), (4, float("nan")), (4, float("inf")), (5, scale[5] + 1)):
        odd = new.item(0x15b8e, 1, [new.data_list(0, 1, size=size, time=time)])
        assert signed(new.run(0x66401d0, CX=odd)) == scale[size], (size, time)
print("reading: every step of 50 with two sets of settings, 4 call sites, standard charges as in the stock game, 7 odd fields")


# --- Pouring, against the rules ---------------------------------------------------------------------------------------
def world(code, content, scale=CHARGE):
    g = Game(code, scale)
    # The game adds to the front. Reversed, a tie falls to the same gem as in the rules, the first of the case.
    for form, groups in reversed(content.items()):
        born = scale[BORN.get(form, (0,))[0]]
        lists = [g.data_list(charge if charge != born else 0, count, owned) for charge, count, owned in groups if charge != born or owned]
        g.item(form, sum(c for _, c, _ in groups), lists)
    return g


rng = random.Random(101)
batch = []
named = [  # size, person, {form: [(charge, count, has another entry)]}
    (3, 0, {0x15b8e: [(1300, 1, False), (0, 1, False)]}), (1, 0, {0x15b8e: [(150, 1, False)]}),
    (5, 0, {0x23d67: [(0, 9, False)]}), (5, 0, {0x15b8c: [(1050, 1, False)], 0x15b8e: [(0, 1, False)]}),
    (4, 1, {0x15b8e: [(0, 2, False)], 0x192: [(0, 1, False)]}), (5, 1, {0x15b8e: [(0, 2, False)], 0x193: [(0, 1, False)]}),
    (2, 0, {0x193: [(50, 1, False)]}), (1, 0, {0x192: [(1550, 3, True)]}), (5, 0, {}), (1, 0, {0x23d67: [(150, 4, False)]}),
    (4, 0, {0x15b8e: [(0, 3, True), (900, 2, True), (0, 2, False)]}),
    (3, 0, {0x382db: [(150, 2, False)], 0x15b8e: [(0, 1, False)]}), (5, 1, {0x382db: [(150, 1, False)]}), (1, 0, {0x382df: [(1600, 1, False)]})]
for _ in range(rounds):
    content = {}
    for form in rng.sample(sorted(GEMS), rng.randint(1, 5)):
        born, steps = CHARGE[BORN.get(form, (0,))[0]] // STEP, CHARGE[GEMS[form]] // STEP
        content[form] = [(rng.choice((born, born, rng.randint(max(born, 1), steps), steps)) * STEP, rng.randint(1, 3), rng.random() < .4)
                         for _ in range(rng.randint(1, 3))]
    batch.append((rng.randint(1, 5), rng.random() < .25, content))
batch = named + batch
# In the game a person is always a soul of size 5.
batch = [(5 if person else size, int(person), content) for size, person, content in batch]
seen = dict(whole=0, partly_lost=0, refused=0, most_gems=0)
for size, person, content in batch:
    single = [[form, charge] for form, groups in content.items() for charge, count, _ in groups for _ in range(count)]
    rest = pour(single, size, person, CHARGE)
    want = sorted(map(tuple, single))
    g = world(MINE, content)
    before = g.gems()
    took = g.trap(size, bool(person))
    after = g.gems()
    where = (size, person, content)
    if rest == CHARGE[size]:
        # Nothing for us: the stock function answers, it finds no empty gem either and shows its message once.
        assert not took and after == before and g.messages == 1, where
        seen["refused"] += 1
        continue
    assert took == 1 and after == want and not g.messages, (where, after, want)
    assert sum(u for _, u in after) - sum(u for _, u in before) == CHARGE[size] - rest, "energy"
    seen["most_gems"] = max(seen["most_gems"], (Counter(after) - Counter(before)).total())
    seen["partly_lost" if rest else "whole"] += 1
print("pouring:", len(batch), "inventories agree with the rules", seen)

# Entries of other kinds stay on a gem taken out of a stack.
g = world(MINE, {0x15b8e: [(900, 2, True)]})
assert g.trap(1) and g.gems() == [(0x15b8e, 900), (0x15b8e, 1050)]
assert [g.extras(x).get(0x2e) for x in g.lists(g.items[0])] == [7.0, 7.0]

# Where the stock game has a fitting empty gem and nothing is partly filled, both leave the same gems and bytes.
same = 0
for size in range(1, 6):
    for person in (False, True):
        if person and size != 5:
            continue
        for form in EMPTY:
            if EMPTY[form] < size or (person and form != 0x192):
                continue
            a, b = (world(code, {form: [(0, 3, False)]}) for code in (STOCK, MINE))
            assert a.trap(size, person) == b.trap(size, person) == 1 and a.gems() == b.gems(), (size, hex(form))
            assert [a.extras(x) for x in a.lists(a.items[0])] == [b.extras(x) for x in b.lists(b.items[0])] == [{0x2f: size}]
            same += 1
print("single empty gem:", same, "cases equal to the stock function, byte for byte in the gem's data")

# A gem of another mod is left to the game. A stale field on an emptied star does not count.
for code in (STOCK, MINE):
    g = Game(code)
    g.form(0x5000123, capacity=5)
    g.item(0x5000123, 1)
    assert g.trap(3) == 1 and g.extras(g.lists(g.items[0])[0]) == {0x2f: 3}
g = Game(MINE)
g.item(0x193, 1, [g.data_list(0, 1, size=5, time=None)])
star = g.lists(g.items[0])[0]
g.set_time(star, 1550)
g.run(0x661d6f0, CX=star)
assert g.gems() == [(0x193, 0)] and signed(g.run(0x66401d0, CX=g.items[0])) == -1
assert g.trap(1) and g.gems() == [(0x193, 150)] and g.trap(2) and g.gems() == [(0x193, 450)]
assert g.trap(5) and g.gems() == [(0x193, 1600)] and g.extras(star) == {0x2f: 5}, "full gems carry no field"
print("neighbours: gem of another mod, emptied star, field gone when the charge is a standard one")

# Settings that do not rise leave the capture to the game.
g = Game(MINE, (0, 150, 150, 800, 1200, 1600))
g.item(0x15b8e, 1, [g.data_list(900, 1)])
assert not g.trap(1) and g.messages == 1, "odd settings"

# Without the plugin a topped-up gem is an ordinary gem of a smaller or equal charge.
g = world(MINE, {0x15b8e: [(300, 1, False)]})
assert g.trap(3) and g.gems() == [(0x15b8e, 1100)]
bare = Game(STOCK)
assert signed(bare.run(0x66401d0, CX=bare.item(0x15b8e, 1, [bare.data_list(1100, 1)]))) == 800
print("removed plugin: 1100 reads as an ordinary soul of 800")

# --- The log line, written by the plugin's own code in this process ---------------------------------------------------
sample = work / "log.txt"
with sample.open("wb") as f:
    began = clock.perf_counter()
    for count in [1] * 1000 + [100]:
        fixture.testLog(ct.c_void_p(msvcrt.get_osfhandle(f.fileno())), count)
    spent = (clock.perf_counter() - began) * 1e6 / 1001
lines = sample.read_bytes().decode("ascii").split("\r\n")
sample.unlink()
form = r"\d\d:\d\d:\d\d\.\d{3} creature, soul 5:( 023D67 0>150)+.* \| poured \| \d+\.\d us"
assert len(lines) == 1002 and lines[-1] == "" and all(re.fullmatch(form, x) for x in lines[:-1]), lines[0]
assert ", lost 100 of 1600 |" in lines[0] and len(lines[-2]) < 760
print(f"log: {lines[0]} · {spent:.0f} us per line with its write")
print("PASS")
