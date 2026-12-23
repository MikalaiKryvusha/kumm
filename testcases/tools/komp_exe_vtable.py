"""Vtables of the old core by class name, and the slot of a function in them: komp_exe_vtable.py <exe> <class>[,<class>...] [<rva of a function> ...]

The TES classes of Oblivion Remastered keep their RTTI, the Unreal classes do not (komp_exe_class.py is for those). Prints every vtable of the
class with its offset inside the object, then the slot of each function. A slot is a byte offset, as in `call [rax + 0x310]`.
With a function given as slot:<hex> it prints what stands in that slot instead. Reads the file only.
Known answer to compare with: slot 0x310 of PlayerCharacter is the base form of a reference.
"""
from pathlib import Path
import struct
import sys

args = sys.argv[1:]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.argv = [sys.argv[0], args[0], "x"]
import komp_exe_read as g  # noqa: E402


def section(name):
    _, va, _, raw, size = next(s for s in g.secs if s[0] == name)
    return va, bytes(g.m[raw:raw + size])


(RVA, TEXT), (DVA, DATA) = section(".rdata"), section(".data")
CODE = next(s for s in g.secs if s[0] == ".text")


def places(blob, pattern, step):
    at = blob.find(pattern)
    while at >= 0:
        if at % step == 0:
            yield at
        at = blob.find(pattern, at + 1)


def vtables(name):
    at = DATA.find(f".?AV{name}@@".encode() + bytes(1))
    if at < 0:
        return []
    out = []
    for j in places(TEXT, struct.pack("<I", DVA + at - 0x10), 4):  # the type descriptor inside a complete object locator
        col = j - 0xc
        if col >= 0 and struct.unpack_from("<I", TEXT, col)[0] == 1:
            offset = struct.unpack_from("<I", TEXT, col + 4)[0]
            out += [(offset, RVA + v + 8) for v in places(TEXT, struct.pack("<Q", g.base + RVA + col), 8)]
    return sorted(out)


def slots(vtable):
    """slot -> function, as far as the pointers lead into the code."""
    out, slot = {}, 0
    while True:
        f = struct.unpack_from("<Q", TEXT, vtable + slot - RVA)[0] - g.base
        if not CODE[1] <= f < CODE[1] + CODE[2]:
            return out
        out[slot] = f
        slot += 8


for name in args[1].split(","):
    found = vtables(name)
    print(name, "no RTTI" if not found else "")
    for offset, vtable in found:
        table = slots(vtable)
        print(f"  at +{offset:x} of the object: vtable {vtable:x}, {len(table)} functions")
        for want in args[2:]:
            if want.startswith("slot:"):
                f = table.get(int(want[5:], 16))
                print(f"    {want} is {f:x}" if f else f"    {want} beyond the end")
            else:
                print(f"    {want} in slot", [hex(s) for s, f in table.items() if f == int(want, 16)] or "none")
