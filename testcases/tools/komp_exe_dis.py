"""Disassembly with the names and values of the game settings written beside: komp_exe_dis.py <exe> <rva>[:<size>] ... Reads the file only.
A setting is an object of 16 bytes: the value, then the pointer to its name (game map, 24 December 2026)."""
from pathlib import Path
import runpy, struct, sys
import capstone
from capstone import x86
TOOLS = Path(__file__).resolve().parent
args = sys.argv[2:]
sys.argv = sys.argv[:2]
ns = runpy.run_path(str(TOOLS / "komp_exe_read.py"), run_name="x")
rd, q, base, func, rtti, cstr = (ns[k] for k in ("rd", "q", "base", "func", "rtti", "cstr"))
def setting(d):
    p = q(d + 8)
    s = cstr(p - base) if p > base else None
    if s and not s.startswith("L"):
        return f"{s} file f={struct.unpack('<f', rd(d, 4))[0]:g} i={struct.unpack('<i', rd(d, 4))[0]}"
def const(d):
    b = rd(d, 4)
    return f"[{struct.unpack('<f', b)[0]:g}]" if len(b) == 4 else ""
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64); md.detail = True
SHORT = {"qword ptr ": "q", "dword ptr ": "d", "byte ptr ": "b", "xmmword ptr ": "x", "word ptr ": "w"}
for x in args:
    r, _, s = x.partition(":"); r = int(r, 16); fn = func(r)
    end = r + int(s, 16) if s else fn[1] if fn else r + 0x600   # a leaf has no entry, it ends at its first ret
    print(f"== {r:x} fn {fn and tuple(map(hex, fn))}")
    for i in md.disasm(bytes(rd(r, end - r)), r):
        if i.mnemonic in ("nop", "int3"): continue
        t = ""
        for op in i.operands:
            if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
                d = i.address + i.size + op.mem.disp
                t = f" ; {d:x} {setting(d) or rtti(d) or cstr(d) or (const(d) if 'ss' in i.mnemonic or 'ps' in i.mnemonic else '')}"
        o = i.op_str
        for a, b in SHORT.items(): o = o.replace(a, b)
        print(f"{i.address:x} {i.mnemonic} {o}{t}")
        if not fn and not s and i.mnemonic == "ret": break
