"""Read a library without its source: functions by .pdata, who names a string, who calls an import or a function, a listing with names. Epic 180.

komp_dll_read.py <dll> refs <text>            functions that name a string which contains the text
komp_dll_read.py <dll> imports <name>         functions that call an import, a pattern like CreateThread|Sleep
komp_dll_read.py <dll> callers <rva>          functions that call the function or take its address
komp_dll_read.py <dll> list <rva> [<lines>]   the listing of the function around the address, strings, imports and numbers named

One full pass over .text per call, about a second for a small mod. The listing knows no types and no C++ names, it is a map for the eye.
"""
import re
import struct
import sys

import capstone
import pefile
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_REG_RIP


class Dll:
    def __init__(self, path):
        self.pe = pefile.PE(path, fast_load=True)
        self.pe.parse_data_directories([1])
        self.image = self.pe.get_memory_mapped_image()
        base = self.pe.OPTIONAL_HEADER.ImageBase
        self.imports = {i.address - base: (i.name or b"#%d" % (i.ordinal or 0)).decode() for lib in self.pe.DIRECTORY_ENTRY_IMPORT for i in lib.imports}
        table = next(s for s in self.pe.sections if s.Name.startswith(b".pdata"))
        raw = self.image[table.VirtualAddress:table.VirtualAddress + table.Misc_VirtualSize]
        self.parts = sorted((b, e) for b, e, _ in struct.iter_unpack("<III", raw[:len(raw) // 12 * 12]) if b)
        text = next(s for s in self.pe.sections if s.Name.startswith(b".text"))
        self.text = (text.VirtualAddress, text.VirtualAddress + text.Misc_VirtualSize)
        self.md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
        self.md.detail = True

    def part(self, rva):
        return next(((b, e) for b, e in self.parts if b <= rva < e), None)

    def code(self, b, e):
        return self.md.disasm(self.image[b:e], b)

    def target(self, i):
        """The address an instruction names: a jump, a call, or memory relative to it."""
        for o in i.operands:
            if o.type == X86_OP_IMM and i.mnemonic[0] in "jc" and i.mnemonic != "cmp":
                return o.imm
            if o.type == X86_OP_MEM and o.mem.base == X86_REG_RIP and not o.mem.index:
                return i.address + i.size + o.mem.disp
        return None

    def string(self, rva):
        if not self.text[1] <= rva < len(self.image):
            return None
        raw = self.image[rva:rva + 160]
        plain = re.match(rb"[\x20-\x7e]{4,}", raw)
        if plain:
            return plain[0].decode()
        wide = re.match(rb"(?:[\x20-\x7e]\0){4,}", raw)
        return wide[0].decode("utf-16-le") if wide else None

    def number(self, rva, size):
        """A constant behind the code as the numbers it may be."""
        if not self.text[1] <= rva < len(self.image) - 8:
            return ""
        raw = self.image[rva:rva + 8]
        return f"f32 {struct.unpack_from('<f', raw)[0]:g}" if size == 4 else f"f64 {struct.unpack_from('<d', raw)[0]:g}" if size == 8 else ""

    def every(self, test):
        for b, e in self.parts:
            for i in self.code(b, e):
                t = self.target(i)
                if t is not None and test(t):
                    yield b, i, t

    def listing(self, rva, lines=400):
        b, e = self.part(rva) or (rva, rva + 0x200)
        print(f"function {b:X}..{e:X}")
        for n, i in enumerate(self.code(b, e)):
            if n >= lines:
                print("  ...")
                break
            t, note = self.target(i), ""
            if t is not None:
                note = self.imports.get(t) or (repr(self.string(t)) if self.string(t) else "")
                if not note and i.mnemonic not in ("lea", "call") and i.mnemonic[0] != "j":
                    note = self.number(t, next((o.size for o in i.operands if o.type == X86_OP_MEM), 0))
                note = f"; {t:X} {note}"
            print(f"  {i.address:X}  {i.mnemonic:8} {i.op_str:44} {note}".rstrip())


def main(path, what, arg, lines="400"):
    d = Dll(path)
    if what == "list":
        return d.listing(int(arg, 16), int(lines))
    if what == "refs":
        test = lambda t: arg in (d.string(t) or "")  # noqa: E731
    elif what == "imports":
        test = lambda t: re.fullmatch(arg, d.imports.get(t, "")) is not None  # noqa: E731
    else:
        wanted = int(arg, 16)
        test = lambda t: t == wanted  # noqa: E731
    for b, i, t in d.every(test):
        print(f"{b:X}  at {i.address:X}  {i.mnemonic} {i.op_str}  {d.imports.get(t) or d.string(t) or ''}"[:200])


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[2] not in ("refs", "imports", "callers", "list"):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
