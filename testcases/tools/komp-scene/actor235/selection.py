"""KOMP case 235, offline only. Emulate the Steam 1.512.105.0 list decision.

The original executable is read once. No game process, installation or binary
output. All observations and alternatives live inside the emulator.
"""
import hashlib
import itertools
from pathlib import Path
import struct
import sys

import pefile

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / ".work/komp112/actor235/lib"))
import unicorn as uc
from unicorn import x86_const as x

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
EXE = GAME / "OblivionRemastered-Win64-Shipping.exe"
SHA = "bb14a12bc70888904c026126efa143b97411f064e04577157a13c12e4110b8a0"
BODY = "ca5755dd706ea2fa5a1bbbaf34efc9ae4617a035d5aa242ef04784ba5e1c788e"
START, END = 0x693E650, 0x693E781
PLAYER_PTR = 0x941F708
POINT, PLAYER, LIST, WORLD, CELL, STACK = range(0x10000, 0x16000, 0x1000)
RAX, RCX, RDX, R8, R9 = (x.UC_X86_REG_RAX, x.UC_X86_REG_RCX, x.UC_X86_REG_RDX,
                       x.UC_X86_REG_R8, x.UC_X86_REG_R9)


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def verified(body):
    check(hashlib.sha256(body).hexdigest() == BODY, "unrecognized Clone3D")
    return body[START-0x693E590:END-0x693E590]


def block():
    raw = EXE.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == SHA, "unrecognized game build")
    pe = pefile.PE(data=raw, fast_load=True)
    body = pe.get_data(0x693E590, 0x693F15C-0x693E590)
    for pos in (START, 0x693E666, 0x693E73B, 0x693E77C, END):
        broken = bytearray(body)
        broken[pos-0x693E590] ^= 1
        try:
            verified(broken)
        except ValueError:
            continue
        raise ValueError("missed build mismatch")
    return verified(body)


class Encounter:
    """Re-use a single emulator. Reset every input, stack and observable per run."""
    def __init__(self):
        m = self.m = uc.Uc(uc.UC_ARCH_X86, uc.UC_MODE_64)
        m.mem_map(START & ~4095, 4096)
        m.mem_write(START, block())
        m.mem_map(POINT, 0x6000)
        m.mem_map(PLAYER_PTR & ~4095, 4096)
        m.mem_write(PLAYER_PTR, struct.pack("<Q", PLAYER))
        # All calls in the decision block are direct. Map their pages to
        # isolated return instructions. Unknown destinations must stop the run.
        self.calls = {
            0x6617700: "offset", 0x65B1630: "level", 0x6580940: "world",
            0x24717E0: "worldCell", 0x665DD80: "hasSettings", 0x665ABE0: "adjust",
            0x14FD0F0: "parent", 0x665B760: "interior", 0x665ABC0: "difficulty",
            0x665ABD0: "zone", 0x67DD250: "consume", 0x67DE010: "clear",
            0x68B5ED0: "choose",
        }
        for page in {addr & ~4095 for addr in self.calls}:
            m.mem_map(page, 4096)
        for addr in self.calls:
            m.mem_write(addr, b"\xc3")
        m.hook_add(uc.UC_HOOK_CODE, self.observe)

    def observe(self, m, address, size, _):
        if address == START and self.mode == "early" and self.ready():
            m.reg_write(x.UC_X86_REG_EDI, 0)
            m.reg_write(x.UC_X86_REG_RIP, 0x693E670)
        elif address == 0x693E65D and self.mode == "late":
            # Keep the original point offset. Defer only the player read.
            m.reg_write(x.UC_X86_REG_EDI, m.reg_read(x.UC_X86_REG_EAX))
            m.reg_write(x.UC_X86_REG_RIP, 0x693E670)
        elif address == 0x693E67C and self.omit_world:
            m.reg_write(x.UC_X86_REG_RIP, 0x693E67F)
        elif address == 0x693E72E:
            if self.new_flag is not None:
                m.mem_write(self.point+0x130, bytes([self.new_flag]))
            if self.new_level is not None:
                self.level = self.new_level
            if self.mode == "late" and not self.ready():
                value = m.reg_read(x.UC_X86_REG_EDI) + self.model_level()
                m.reg_write(x.UC_X86_REG_EDI, value & 0xFFFFFFFF)
        elif address == 0x693E73B and self.last_flag is not None:
            m.mem_write(self.point+0x130, bytes([self.last_flag]))
        elif address in self.calls:
            self.external(self.calls[address])
        elif not START <= address < END:
            raise ValueError(("unexpected address", hex(address)))

    def ready(self):
        return self.m.mem_read(self.point+0x130, 1)[0]

    def model_level(self):
        check(struct.unpack("<Q", self.m.mem_read(PLAYER_PTR, 8))[0] == PLAYER, "wrong player")
        self.model_reads += 1
        return self.level

    def external(self, name):
        m = self.m
        a, b = m.reg_read(RCX), m.reg_read(RDX)
        result = 0
        if name == "level":
            check(a == PLAYER, "wrong actor")
            self.native_reads += 1
            result = self.level
        elif name == "offset":
            check(a == self.point+0x88, "wrong point")
            self.offset_reads += 1
            result = self.offset
        elif name == "world":
            check(a == PLAYER, "wrong world source")
            result = WORLD if self.zone in ("exterior", "plain") else 0
        elif name == "worldCell":
            check(a == WORLD, name)
            result = CELL
        elif name == "parent":
            check(a == self.point, name)
            result = 0 if self.zone == "none" else CELL
        elif name in ("hasSettings", "interior", "adjust", "difficulty", "zone"):
            check(a == CELL, name)
            if name == "adjust":
                check(m.reg_read(R9) == STACK+0x50, "world detail")
                check(struct.unpack("<Q", m.mem_read(STACK+0x20, 8))[0] == STACK+0x48, "zone detail")
                m.mem_write(STACK+0x50, struct.pack("<i", 7))
                m.mem_write(STACK+0x48, struct.pack("<i", 2))
            result = {"hasSettings": self.zone == "exterior", "interior": self.zone == "interior",
                      "adjust": 4, "difficulty": -3, "zone": 2}[name]
        elif name == "choose":
            check(a == LIST+0x48 and m.reg_read(R9) == STACK+0x78, name)
            self.selection.append((b, m.reg_read(R8)))
        elif name == "consume":
            check(a == STACK+0x78 and b == self.point+0x110, name)
            self.consumed.append(self.members)
        elif name == "clear":
            check(a == self.point+0x110, name)
            self.members = ()
        if name not in ("level", "offset"):
            self.trace.append(name)
        m.reg_write(RAX, int(result) & 0xFFFFFFFF)

    def run(self, mode, flag, zone, level, offset, members=(), point=POINT, new_flag=None, new_level=None,
            last_flag=None, omit_world=False):
        self.mode, self.zone, self.point = mode, zone, point
        self.level, self.offset, self.members = level, offset, members
        self.new_flag, self.new_level = new_flag, new_level
        self.last_flag = last_flag
        self.omit_world = omit_world
        self.native_reads = self.model_reads = self.offset_reads = 0
        self.trace, self.selection, self.consumed = [], [], []
        m = self.m
        m.mem_write(STACK-64, bytes(320))
        m.mem_write(point+0x130, bytes([flag]))
        for reg, value in ((x.UC_X86_REG_RSP, STACK), (x.UC_X86_REG_RSI, LIST),
                           (x.UC_X86_REG_R14, 0xBADF00D),
                           (x.UC_X86_REG_R12, point), (x.UC_X86_REG_R15, 0),
                           (x.UC_X86_REG_RBX, 0xAABBCC), (x.UC_X86_REG_RDI, 0xDEADBEEF)):
            m.reg_write(reg, value)
        m.emu_start(START, END, count=256)
        check(m.reg_read(x.UC_X86_REG_RIP) == END and m.reg_read(x.UC_X86_REG_RSP) == STACK, "continuation")
        check(not self.ready(), "stale ready flag")
        return (self.selection, self.consumed, self.members, self.trace,
                m.reg_read(x.UC_X86_REG_R14), bytes(m.mem_read(STACK+0x48, 32)))


def verify_transition(original, alternative, final_flag):
    check(original[0] == ([] if final_flag else [(12,1)]), "transition control")
    check(alternative[0] == ([] if final_flag else [(1,1)]), "transition result")
    check(original[1:] == alternative[1:], "unrelated state changed")


def verify_source(result, ready, members):
    _, consumed, remaining, trace, _, _ = result
    lifecycle = [event for event in trace if event in ("choose", "consume", "clear")]
    expected = ([members], (), ["consume", "clear"]) if ready else ([], members, ["choose"])
    check((consumed, remaining, lifecycle) == expected, "source lifecycle")


def main():
    game = Encounter()
    full = (9,9,9)
    control = game.run("original", 2, "exterior", 256, 3, full)
    verify_source(control, 2, full)
    stale = (*control[:2], full, [e for e in control[3] if e != "clear"], *control[4:])
    try:
        verify_source(stale, 2, full)
    except ValueError as error:
        check(error.args == ("source lifecycle",), error)
    else:
        raise ValueError("missed stale preselected group")
    count = 0
    for flag, zone, hero, offset, members in itertools.product(
            (0, 1, 2), ("interior", "exterior", "plain", "none"), (1, 15, 255, 256, 300, 32767),
            (-20, 0, 3), ((), (9,), (9,9,9))):
        request = flag, zone, hero, offset, members
        original = game.run("original", *request)
        check((game.native_reads, game.model_reads, game.offset_reads) == (1,0,1), "original control")
        delta = {"interior": -3, "exterior": 4}.get(zone, 0)
        expected = max(1, hero+offset+delta)
        check(original[0] == ([] if flag else [(expected, 1)]), request)
        verify_source(original, flag, members)
        for mode in ("early", "late"):
            alternative = game.run(mode, *request)
            counts = ((int(not flag),0,int(not flag)) if mode == "early" else (0,int(not flag),1))
            check(alternative == original and
                  (game.native_reads, game.model_reads, game.offset_reads) == counts, (mode, request))
        count += 1
    print("PASS stable comparisons", count, "per alternative, 5 altered images rejected")
    world = game.run("original", 1, "plain", 15, 0)
    check(world[4] == WORLD, "world control")
    try:
        game.run("early", 1, "plain", 15, 0, omit_world=True)
    except ValueError as error:
        # The second world-cell lookup must detect a missing write before continuation.
        check(error.args == ("worldCell",), error)
    else:
        raise ValueError("missed omitted world storage")
    for start, end in ((1,0), (2,0), (0,1)):
        def replay(mode):
            return game.run(mode, start, "interior", 15, 0, (9,9,9), new_flag=end)
        original = replay("original")
        verify_source(original, end, (9,9,9))
        check((game.native_reads,game.model_reads,game.offset_reads) == (1,0,1), "control counts")
        early = replay("early")
        check((game.native_reads,game.model_reads,game.offset_reads) ==
              (int(not start),0,int(not start)), "early counts")
        verify_transition(original, early, end)
        check(replay("late") == original and (game.native_reads,game.model_reads,game.offset_reads) ==
              (0,int(not end),1), "deferred decision")
        print("flag", start, "to", end, "original", original[0], "early", early[0], "late matches")
        original = game.run("original", start, "interior", 15, 0, (9,9,9), last_flag=end)
        check((game.native_reads,game.model_reads,game.offset_reads) == (1,0,1), "late control counts")
        late = game.run("late", start, "interior", 15, 0, (9,9,9), last_flag=end)
        verify_transition(original, late, end)
        check((game.native_reads,game.model_reads,game.offset_reads) == (0,int(not start),1), "late read count")
        print("last flag transition", start, end, "late", late[0], "model reads", game.model_reads)
    # Carry the observed post-state of each source forward. The earlier
    # selection is supplied, not synthesized by a real list or RNG.
    points = {POINT: (1,(9,9,9)), POINT+0x300: (1,(37,))}
    for key, hero, expected in ((POINT,15,[(9,9,9)]), (POINT+0x300,300,[(37,)]), (POINT,300,[])):
        flag, members = points[key]
        result = game.run("late", flag, "interior", hero, 0, members, key)
        points[key] = game.ready(), result[2]
        check(result[1] == expected and points[key] == (0,()), "wrong source consumed")
        check(game.model_reads == int(not expected) and not game.native_reads, "repeat selection")
        check(result[0] == ([] if expected else [(297,1)]), "local level after consumption")
    print("PASS two supplied point states, hero change, local repeat")
    original = game.run("original", 0, "interior", 15, 0, new_level=40)
    late = game.run("late", 0, "interior", 15, 0, new_level=40)
    check(original[0] == [(12,1)] and late[0] == [(37,1)], "changed-parent control")
    print("COUNTEREXAMPLE parent change during local selection", original[0], late[0])


if __name__ == "__main__":
    main()
