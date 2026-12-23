"""Every instruction of a code range that touches [register + offset] as a dword: komp_exe_field.py <exe> <offset hex> <low rva> <high rva> [write]

For the question «who writes this field of the class». Prints the address, the function around it and the instruction, with `write` only stores.
A hit names the offset, not the class: read the function with komp_exe_read.py. Tests every byte position, so confirm odd ones. Reads the file only.
Known answer to compare with: offset 90 between 6930000 and 6940000 shows 6937512, the kind of an enchantment compared with 2.
"""
from pathlib import Path
import runpy
import struct
import sys

import capstone

exe, field, low, high = sys.argv[1], *(int(x, 16) for x in sys.argv[2:5])
only = sys.argv[5:] == ["write"]
sys.argv = [exe, exe]
ns = runpy.run_path(str(Path(__file__).with_name("komp_exe_read.py")), run_name="x")
m, off, pd = ns["m"], ns["off"], ns["pd"]
rows = [struct.unpack_from("<III", m, off(pd[0]) + i * 12) for i in range(pd[1] // 12)]
starts = sorted(r[0] for r in rows)
code = m[off(low):off(low) + high - low]
cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
cs.detail = True
needle, at, seen = struct.pack("<I", field), code.find(struct.pack("<I", field)), set()
while at >= 0:
    for back in range(7, 1, -1):       # an optional prefix, the operation, ModRM and SIB stand before the offset
        if at < back:
            continue
        ins = next(cs.disasm(code[at - back:at + 12], low + at - back, 1), None)
        if not ins or ins.address + ins.disp_offset != low + at or ins.address in seen:
            continue
        op = next((o for o in ins.operands if o.type == capstone.x86.X86_OP_MEM), None)
        if not op or op.mem.disp != field or op.size != 4 or not op.mem.base:
            continue
        store = ins.operands[0].type == capstone.x86.X86_OP_MEM and ins.mnemonic.startswith("mov")
        if store or not only:
            seen.add(ins.address)
            around = [s for s in starts if s <= ins.address]
            print(f"{ins.address:x} in {around[-1] if around else 0:x}: {ins.mnemonic} {ins.op_str}")
        break
    at = code.find(needle, at + 1)
