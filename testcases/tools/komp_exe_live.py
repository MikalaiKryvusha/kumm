"""Who has changed the code of the running game: komp_exe_live.py <pid> <rva> [<rva> ...] · komp_exe_live.py <pid> all [<from> <to>]

Reads the open game from outside and compares its code with the game file, nothing is asked of the game and nothing is written.
A place: the bytes of the file, the bytes in memory, and when they lead away, the library they end in. all: every changed stretch of the code.
Made on 24 December 2026 for a library that refused with «armor rating call not found» although the call stands in the file.
"""
import ctypes as ct
import ctypes.wintypes as wt
from pathlib import Path
import struct
import sys

import capstone
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_exe_refs import Exe  # noqa: E402

k32, psapi = ct.WinDLL("kernel32", use_last_error=True), ct.WinDLL("psapi", use_last_error=True)
k32.OpenProcess.restype = wt.HANDLE
k32.ReadProcessMemory.argtypes = [wt.HANDLE, ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.POINTER(ct.c_size_t)]
psapi.EnumProcessModulesEx.argtypes = [wt.HANDLE, ct.c_void_p, wt.DWORD, ct.POINTER(wt.DWORD), wt.DWORD]
psapi.GetModuleFileNameExW.argtypes = [wt.HANDLE, ct.c_void_p, wt.LPWSTR, wt.DWORD]


class Info(ct.Structure):
    _fields_ = [("base", ct.c_void_p), ("size", wt.DWORD), ("entry", ct.c_void_p)]


psapi.GetModuleInformation.argtypes = [wt.HANDLE, ct.c_void_p, ct.POINTER(Info), wt.DWORD]


class Game:
    def __init__(self, pid):
        self.h = k32.OpenProcess(0x0410, False, pid)       # query and read, no right to write
        if not self.h:
            raise ct.WinError(ct.get_last_error())
        found, need = (ct.c_void_p * 1024)(), wt.DWORD()
        if not psapi.EnumProcessModulesEx(self.h, found, ct.sizeof(found), ct.byref(need), 3):
            raise ct.WinError(ct.get_last_error())
        self.modules = []
        for m in found[:need.value // 8]:
            info, name = Info(), ct.create_unicode_buffer(600)
            psapi.GetModuleInformation(self.h, m, ct.byref(info), ct.sizeof(info))
            psapi.GetModuleFileNameExW(self.h, m, name, 600)
            self.modules.append((info.base, info.size, Path(name.value)))
        self.base = self.modules[0][0]
        self.exe = Exe(str(self.modules[0][2]))

    def read(self, address, size):
        out, got = ct.create_string_buffer(size), ct.c_size_t()
        k32.ReadProcessMemory(self.h, address, out, size, ct.byref(got))
        return out.raw[:got.value]

    def owner(self, address):
        for base, size, path in self.modules:
            if base <= address < base + size:
                return f"{path.name}+{address - base:x}"
        return ""

    def leads(self, address, steps=6):
        """Follows jumps and calls from an address until a library owns it."""
        way = []
        for _ in range(steps):
            code = self.read(address, 16)
            if code[:1] in (b"\xe8", b"\xe9"):
                address += 5 + struct.unpack_from("<i", code, 1)[0]
            elif code[:2] in (b"\xff\x25", b"\xff\x15"):
                slot = address + 6 + struct.unpack_from("<i", code, 2)[0]
                address = struct.unpack("<Q", self.read(slot, 8))[0]
            elif code[:2] == b"\x48\xb8":                   # mov rax, address
                address = struct.unpack_from("<Q", code, 2)[0]
            else:
                break
            way.append(self.owner(address) or f"{address:x} (memory of its own)")
            if way[-1].split("+")[0] not in (self.modules[0][2].name,) and "own" not in way[-1]:
                break
        if way and "own" in way[-1]:                        # a stub: which libraries stand in its first bytes
            code = self.read(address, 160)
            inside = {self.owner(struct.unpack_from("<Q", code, i)[0]) for i in range(len(code) - 8)} - {""}
            way.append("in the stub: " + ", ".join(sorted(inside)))
        return " -> ".join(way)

    def place(self, rva):
        file, live = bytes(self.exe.data[self.exe.offset(rva):][:16]), self.read(self.base + rva, 16)
        md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
        now = next(md.disasm(live, rva), None)
        print(f"{rva:x}", "same" if file == live else "CHANGED", "| file", file.hex(), "| memory", live.hex(), "|", f"{now.mnemonic} {now.op_str}" if now else "?", "|", self.leads(self.base + rva))

    def changed(self, begin=0, end=1 << 40):
        for va, size, raw in self.exe.code:
            for start in range(0, size, 1 << 22):
                n = min(1 << 22, size - start)
                if va + start + n <= begin or va + start >= end:
                    continue
                live = np.frombuffer(self.read(self.base + va + start, n), np.uint8)
                file = np.frombuffer(self.exe.data[raw + start:raw + start + len(live)], np.uint8)
                differ, last = np.nonzero(live[:len(file)] != file)[0], -99
                for i in differ:
                    if i - last > 12 and begin <= va + start + i < end:
                        yield va + start + int(i)
                    last = i


def main(pid, *what):
    game = Game(int(pid))
    if what[0] == "all":
        rows = list(game.changed(*(int(x, 16) for x in what[1:])))
        print(len(rows), "changed stretches")
        for rva in rows:
            for back in range(4):                           # the first byte that differs may lie inside the new jump
                if game.read(game.base + rva - back, 1) in (b"\xe8", b"\xe9", b"\xff"):
                    rva -= back
                    break
            game.place(rva)
    else:
        for x in what:
            game.place(int(x, 16))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
