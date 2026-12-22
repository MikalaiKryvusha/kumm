"""Difficulty slider without the game: the game's own damage function runs in an emulator on the tables of the mod.

komp_difficulty191.py <mod folder> <SDK include folder> <game exe>    (PYTHONPATH=.work/poison255/python for pefile, unicorn)

The DLL is built with test exports. The game executable is only read. Function 0x65A7DF0 gets the target, the amount
(negative is damage) and the attacker, and returns the amount after difficulty.
"""
import ctypes
import datetime as dt
from pathlib import Path
import runpy
import struct
import sys
import tempfile

import unicorn
from unicorn import x86_const as x

MOD, SDK, EXE = (Path(p).resolve() for p in sys.argv[1:4])
BUILD = runpy.run_path(str(MOD / "build.py"))
MAGIC, HIT = (0x65a7df0, 0x65a8032), (0x65a84f0, 0x65a883a)
TAKEN, DEALT, GUARDS = 0x941f5e0, 0x941f600, (0x941f5f8, 0x941f618)
PLAYER, TLS_INDEX, SETTINGS = 0x941f708, 0x94e3088, (0x8fb5510, 0x8fb55d8)
STOCK = [-5, -2.5, 0, 1.5, 2.5, 5]
# Where the six stored steps stand on the slider, and the owner's rule of 22 December 21:48: every 50 places double, 2 at 50, 4 at 100.
PLACES = [-100, -50, 0, 30, 50, 100]
failures = 0


def check(name, ok, seen: object = ""):
    global failures
    failures += not ok
    print("ok  " if ok else "FAIL", name, seen)


class Game:
    """The damage function with its data. Thread guards are set as after the first hit."""
    HERO, OTHER, STACK, TEB, STOP = 0x20000000, 0x20010000, 0x30000000, 0x40000000, 0x50000000

    def __init__(self, tables):
        self.cpu = cpu = unicorn.Uc(unicorn.UC_ARCH_X86, unicorn.UC_MODE_64)
        for begin, size in ((0x65a7000, 0x3000), (0x870e000, 0x3000), (0x941f000, 0x1000), (0x94e3000, 0x1000), (self.HERO, 0x20000),
                            (self.STACK, 0x10000), (self.TEB, 0x3000), (self.STOP, 0x1000)):
            cpu.mem_map(begin, size)
        cpu.mem_write(MAGIC[0], BUILD["read"](EXE, *MAGIC))
        cpu.mem_write(0x870e000, BUILD["read"](EXE, 0x870e000, 0x8711000))
        cpu.mem_write(TAKEN, tables[:24])
        cpu.mem_write(DEALT, tables[32:56])
        cpu.mem_write(PLAYER, struct.pack("<Q", self.HERO))
        # Epoch of the thread is newer than the guards: the tables count as filled.
        cpu.mem_write(self.TEB + 0x58, struct.pack("<Q", self.TEB + 0x100))
        cpu.mem_write(self.TEB + 0x100, struct.pack("<Q", self.TEB + 0x1000))
        cpu.mem_write(self.TEB + 0x1000 + 0x1478, struct.pack("<i", 5))
        cpu.reg_write(x.UC_X86_REG_GS_BASE, self.TEB)

    def amount(self, value, *, by_hero, dealt=2.0, taken=2.0, others=False):
        cpu = self.cpu
        cpu.mem_write(self.HERO + 0xa54, struct.pack("<ff", dealt, taken))
        target, attacker = (self.OTHER, self.HERO) if by_hero else (self.HERO, self.OTHER)
        if others:
            target, attacker = self.OTHER, self.OTHER + 0x1000
        cpu.mem_write(self.STACK + 0x8000, struct.pack("<Q", self.STOP))
        for reg, data in ((x.UC_X86_REG_RSP, self.STACK + 0x8000), (x.UC_X86_REG_RCX, target), (x.UC_X86_REG_R8, attacker),
                          (x.UC_X86_REG_XMM1, struct.unpack("<I", struct.pack("<f", value))[0])):
            cpu.reg_write(reg, data)
        cpu.emu_start(MAGIC[0], self.STOP)
        return struct.unpack("<f", struct.pack("<I", cpu.reg_read(x.UC_X86_REG_XMM0) & 0xffffffff))[0]


def close(a, b):
    return abs(a - b) <= 1e-4 * max(1, abs(b))


def main():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        BUILD["build"](SDK, EXE, Path(folder), 1, dt.datetime.now().astimezone(), test=True)
        dll = ctypes.CDLL(str(Path(folder) / (BUILD["NAME"] + ".dll")))
        dll.testCurve.restype, dll.testCurve.argtypes = ctypes.c_float, [ctypes.c_float]
        dll.testKnown.restype = ctypes.c_bool

        # An image with the pages the mod touches. The rest stays unused.
        image = ctypes.create_string_buffer(0x94e4000)
        at = ctypes.addressof(image)
        for part in (HIT, MAGIC):
            ctypes.memmove(at + part[0], BUILD["read"](EXE, *part), part[1] - part[0])

        def tables(setting):
            dll.testFill(ctypes.c_void_p(at), ctypes.c_float(setting))
            return ctypes.string_at(at + TAKEN, 0x38)

        settings = BUILD["read"](EXE, *SETTINGS)
        values = [struct.unpack_from("<f", settings, 8 + 16 * i)[0] for i in range(12)]
        check("the stock settings of the executable are the known ones", values[:6] == STOCK and values[6:] == STOCK, values)

        # The stock game: six steps in the tables. This proves the emulator and the formula, not the mod.
        stock = struct.pack("<6f", *STOCK)
        game = Game(stock + bytes(8) + stock)
        seen = [round(game.amount(-6, by_hero=True, dealt=i), 3) for i in range(6)]
        check("control, the stock game: a spell of 6 at the six steps", close(seen[0], -36) and close(seen[1], -21) and close(seen[2], -6), seen)
        check("control: a fraction is cut to the step below", close(game.amount(-6, by_hero=True, dealt=1.6), -21)
              and close(game.amount(-6, by_hero=True, dealt=2.4), -6))

        # The mod: any position, both sides, whatever step the hero's own fields name.
        for d in (-100, -73, -50, -20, 0, 1, 30, 40, 50, 77, 100):
            setting = next(i + (d - a) / (b - a) for i, (a, b) in enumerate(zip(PLACES, PLACES[1:])) if a <= d <= b)
            change = 2 ** (abs(d) / 50)
            factor = change if d >= 0 else 1 / change
            game = Game(tables(setting))
            got = [(game.amount(-60, by_hero=True, dealt=setting, taken=s), game.amount(-60, by_hero=False, dealt=s, taken=s)) for s in (0, 2, 5)]
            check(f"slider {d:+4}: the hero deals x{1 / factor:.3f}, takes x{factor:.3f}",
                  all(close(a, -60 / factor) and close(b, -60 * factor) for a, b in got),
                  tuple(round(v, 3) for v in got[0]))
        game = Game(tables(5))
        check("healing is not turned into damage", game.amount(10, by_hero=False) > 0 and game.amount(10, by_hero=True) > 0)
        check("damage between others stays", close(Game(tables(5)).amount(-60, by_hero=False, others=True), -60))
        for bad, expect in ((-1, -3), (7, 3), (float("nan"), -3), (float("inf"), 3)):
            check(f"a setting of {bad} stays inside the scale", close(dll.testCurve(bad), expect))

        check("the code of this game build is accepted", dll.testKnown(ctypes.c_void_p(at)))
        for part in BUILD["PARTS"]:
            byte = ctypes.string_at(at + part[0] + 7, 1)
            ctypes.memset(at + part[0] + 7, byte[0] ^ 1, 1)
            check(f"one changed byte at {part[0] + 7:#x} is refused", not dll.testKnown(ctypes.c_void_p(at)))
            ctypes.memmove(at + part[0] + 7, byte, 1)
        ctypes.windll.kernel32.FreeLibrary(ctypes.c_void_p(dll._handle))
    print(f"{failures} failed" if failures else "all passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
