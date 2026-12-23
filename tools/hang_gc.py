"""Which objects does the engine wait for before it may destroy them? hang_gc.py <pid> [--effects] [--watch <seconds>]     reads a RUNNING Oblivion.

Why: on 23 December the game hung while loading, bugs/202_komp_load_hang.md. Its game thread stood in the purge of the garbage collector
(exe+0x102EFC0), which asks every pending object «are you ready to be destroyed» again and again. A small dump holds only stacks, so it cannot
name the object. This reads the list from the live process, changes nothing and needs no debugger. Run it BEFORE the hanging game is closed.

  default     the pending objects: address, class, the two things an effect system waits for (field +0x30, fence +0x4E0)
  --effects   every NiagaraSystem in memory whose field +0x30 is set, with its name, and how many there are
  --watch     repeat for so many seconds, one line per change

Addresses belong to 1.512.105.0, the tool stops on another build: pending list 0x9109130 and its count 0x910FD78 (read in the code of the purge),
object array 0x9112A60 (UE4SS.log), name table 0x906C780 (FName::ToString 0xF56E50). Steam build and time stamp are checked by the PE header.
Trigger: by hand. Work: one pass over about 400 000 object headers for --effects, a few reads otherwise.
Read a running game on 23 December 11:05: 0 waiting objects, 77 NiagaraSystem by name. [NOT-TESTED] on a hanging game
"""
import argparse
import ctypes as ct
from ctypes import wintypes as wt
import struct
import sys
import time

STAMP = 0xF19077A4
PENDING, COUNT, OBJECTS, NAMES = 0x9109130, 0x910FD78, 0x9112A60, 0x906C780
EXE = "OblivionRemastered-Win64-Shipping.exe"
k32 = ct.WinDLL("kernel32", use_last_error=True)
psapi = ct.WinDLL("psapi", use_last_error=True)
k32.OpenProcess.restype = wt.HANDLE
k32.ReadProcessMemory.argtypes = [wt.HANDLE, ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.POINTER(ct.c_size_t)]
psapi.EnumProcessModules.argtypes = [wt.HANDLE, ct.c_void_p, wt.DWORD, ct.POINTER(wt.DWORD)]
psapi.GetModuleBaseNameW.argtypes = [wt.HANDLE, ct.c_void_p, wt.LPWSTR, wt.DWORD]


class Game:
    def __init__(self, pid):
        self.handle = k32.OpenProcess(0x0410, False, pid)  # query and read, nothing else
        if not self.handle:
            raise SystemExit(f"no access to process {pid}: {ct.get_last_error()}")
        first, need, name = ct.c_void_p(), wt.DWORD(), ct.create_unicode_buffer(260)
        psapi.EnumProcessModules(self.handle, ct.byref(first), ct.sizeof(first), ct.byref(need))
        psapi.GetModuleBaseNameW(self.handle, first, name, 260)
        self.base = first.value
        if name.value.lower() != EXE.lower():
            raise SystemExit(f"process {pid} is {name.value}, not the game")
        pe = self.u32(self.base + 0x3C)
        if self.u32(self.base + pe + 8) != STAMP:
            raise SystemExit("another build of the game, the addresses do not hold")
        self.known = {}

    def read(self, at, size):
        buffer, done = ct.create_string_buffer(size), ct.c_size_t()
        ok = at and k32.ReadProcessMemory(self.handle, at, buffer, size, ct.byref(done))
        return buffer.raw[:done.value] if ok else b""

    def u32(self, at):
        data = self.read(at, 4)
        return struct.unpack("<I", data)[0] if len(data) == 4 else 0

    def u64(self, at):
        data = self.read(at, 8)
        return struct.unpack("<Q", data)[0] if len(data) == 8 else 0

    def name(self, index):
        if index not in self.known:
            at = self.u64(self.base + NAMES + 0x10 + (index >> 16) * 8) + (index & 0xFFFF) * 2
            head = self.read(at, 2)
            size = struct.unpack("<H", head)[0] if head else 0
            wide = size & 1
            data = self.read(at + 2, (size >> 6) * (2 if wide else 1))
            self.known[index] = data.decode("utf-16le" if wide else "latin1", "replace")
        return self.known[index]

    def object_name(self, at):
        index, number = self.u32(at + 0x18), self.u32(at + 0x1C)
        return self.name(index) + (f"_{number - 1}" if number else "")

    def class_name(self, at):
        return self.object_name(self.u64(at + 0x10))

    def pending(self):
        count, rows = self.u32(self.base + COUNT), self.u64(self.base + PENDING)
        return [self.u64(rows + 8 * i) for i in range(min(count, 5000))]

    def objects(self):
        """Address and class of every live object, read in blocks."""
        table, count = self.u64(self.base + OBJECTS + 0x10), self.u32(self.base + OBJECTS + 0x24)
        for chunk in range((count + 0xFFFF) // 0x10000):
            data = self.read(self.u64(table + chunk * 8), min(0x10000, count - chunk * 0x10000) * 24)
            for i in range(0, len(data) - 23, 24):
                at = struct.unpack_from("<Q", data, i)[0]
                if at:
                    yield at


def show_pending(game):
    rows = game.pending()
    print(time.strftime("%H:%M:%S"), len(rows), "objects wait to be destroyed", flush=True)
    for at in rows[:40]:
        print(f"  {at:x}  {game.class_name(at)}  field +0x30 {game.u64(at + 0x30):x}  fence +0x4E0 {game.u64(at + 0x4E0):x}", flush=True)
    return rows


def show_effects(game, systems):
    waiting = [at for at in systems if game.u64(at + 0x30)]
    print(time.strftime("%H:%M:%S"), len(systems), "NiagaraSystem,", len(waiting), "with the field +0x30 set", flush=True)
    for at in waiting[:25]:
        print(f"  {at:x}  {game.object_name(at)}", flush=True)
    return waiting


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("pid", type=int)
    ap.add_argument("--effects", action="store_true")
    ap.add_argument("--watch", type=float, default=0)
    args = ap.parse_args(argv)
    game = Game(args.pid)
    until, last = time.time() + args.watch, None
    while True:
        if args.effects:
            classes = {}
            systems = []
            for at in game.objects():
                kind = game.u64(at + 0x10)
                if classes.setdefault(kind, None) is None:
                    classes[kind] = game.object_name(kind)
                if classes[kind] == "NiagaraSystem":
                    systems.append(at)
            now = show_effects(game, systems)
        else:
            count = game.u32(game.base + COUNT)
            now = show_pending(game) if count != last else last
            now = count
        last = now
        if time.time() >= until:
            return 0
        time.sleep(1 if args.effects else .05)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
