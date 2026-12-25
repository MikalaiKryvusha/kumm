"""Whole functions, chained parts included, with settings, texts and RTTI beside: komp_exe_full.py <exe> <rva> ...

komp_exe_dis.py stops at the end of one unwind entry, and the compiler of the game splits a function into several. This one walks the chained entries
back to the start and prints all parts in one piece. The padding between functions is left out. Reads the file only.
Trigger: by hand. Work: one pass over the unwind table, then only the functions asked for. [NOT-TESTED]
Known answer to compare with: 680cb60 prints from 680cb50 to 680cd30, three parts.
"""
from pathlib import Path
import runpy
import struct
import sys

import capstone
from capstone import x86

HERE = Path(__file__).resolve().parent
WANTED, sys.argv = sys.argv[2:], sys.argv[:2]
G = runpy.run_path(str(HERE / "komp_exe_read.py"), run_name="x")
m, off, pd, rd, q, base = (G[k] for k in ("m", "off", "pd", "rd", "q", "base"))
at, count = off(pd[0]), pd[1] // 12
ROWS = [struct.unpack_from("<III", m, at + i * 12) for i in range(count)]
MD = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
MD.detail = True
SHORT = {"qword ptr ": "q", "xmmword ptr ": "x", "dword ptr ": "d", "word ptr ": "w", "byte ptr ": "b"}


def root(row):
    while True:
        unwind = off(row[2])
        if not m[unwind] >> 3 & 4:
            return row[0]
        row = struct.unpack_from("<III", m, unwind + 4 + ((m[unwind + 2] + 1) & ~1) * 2)


def parts(rva):
    mine = next((r for r in ROWS if r[0] <= rva < r[1]), None)
    if not mine:
        return []
    top = root(mine)
    return sorted((r[0], r[1]) for r in ROWS if abs(r[0] - top) < 0x8000 and root(r) == top)


def beside(place):
    pointer = q(place + 8)
    name = G["cstr"](pointer - base) if pointer > base else None
    if name and not name.startswith("L"):
        value = rd(place, 4)
        return f"{name} = {struct.unpack('<f', value)[0]:g} / {struct.unpack('<i', value)[0]}"
    return G["rtti"](place) or G["cstr"](place) or ""


def show(low, high):
    for i in MD.disasm(bytes(rd(low, high - low)), low):
        if i.mnemonic in ("nop", "int3"):
            continue
        note = ""
        for op in i.operands:
            if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
                place = i.address + i.size + op.mem.disp
                text = beside(place)
                if not text and i.mnemonic[-2:] in ("ss", "ps") and len(rd(place, 4)) == 4:
                    text = f"[{struct.unpack('<f', rd(place, 4))[0]:g}]"
                note = f" ; {place:x} {text}"
        words = i.op_str
        for old, new in SHORT.items():
            words = words.replace(old, new)
        print(f"{i.address:x} {i.mnemonic} {words}{note}"[:170])


if __name__ == "__main__":
    for word in WANTED:
        rva = int(word, 16)
        found = parts(rva)
        print(f"== {rva:x}", " ".join(f"{a:x}-{b:x}" for a, b in found) or "a leaf without an unwind entry")
        for a, b in found:
            show(a, b)
        if not found:
            for i in MD.disasm(bytes(rd(rva, 0x400)), rva):
                show(i.address, i.address + i.size)
                if i.mnemonic in ("ret", "jmp"):
                    break
