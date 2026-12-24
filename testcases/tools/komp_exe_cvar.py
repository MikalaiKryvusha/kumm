# Who reads a console variable of the Oblivion Remastered executable. Companion of komp_exe_refs.py and komp_exe_read.py, reads files only.
# Usage: komp_exe_cvar.py <exe> <name> ...          every name in full, such as foliage.CullDistanceScale
#
# A name is registered once, at the start, by a small function that names the object, its text and, for a reference variable, the place of the number itself.
# All data addresses that function names are searched for in the whole code in one pass. A hit outside of the registration is a reader or a writer of the number.
#   ref      FAutoConsoleVariableRef: the number lies at the address printed as «number», code reads it there at once
#   object   TAutoConsoleVariable: code reads the pointer at object+8 and takes the number behind it
# A name that is used elsewhere is asked for by its text, FindConsoleVariable or a table of settings, printed as «by name».
# GAP: a number behind a delegate, or an object that is reached through a pointer alone, has no hit here.
import runpy
import sys
from pathlib import Path

import capstone
from capstone import x86

HERE = Path(__file__).resolve().parent
names, sys.argv = sys.argv[2:], sys.argv[:2]
refs = runpy.run_path(str(HERE / "komp_exe_refs.py"), run_name="refs")
read = runpy.run_path(str(HERE / "komp_exe_read.py"), run_name="read")
exe = refs["Exe"](sys.argv[1])
rd, func, cstr = read["rd"], read["func"], read["cstr"]
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True
code = [(va, va + size) for va, size, _ in exe.code]
CROWD = 40      # an address with more users than this is the console manager or a constant, not one variable
writable = [(va, va + size) for name, va, size, _, _ in read["secs"] if name == ".data"]


def body(at):
    lo, hi = func(at) or (at, at + 64)
    return list(md.disasm(bytes(rd(lo, hi - lo)), lo))


def target(ins):
    for op in ins.operands:
        if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
            return ins.address + ins.size + op.mem.disp


text = {}
for name in names:
    for rva, whole in refs["texts"](exe, name):
        if whole == name:
            text[rva] = name
users = {}
for place in exe.refs(text):
    fn = func(place[1])
    users.setdefault(place[0], set()).add(fn[0] if fn else place[1])
data, first = {}, {}
for rva, name in text.items():
    for fn in sorted(users.get(rva, ())):
        lo, hi = func(fn) or (fn, fn + 64)
        if hi - lo > 0x160:                # a big function asks for the name, it does not register it
            print(f"{name}: by name in {fn:x}, {hi - lo:x} bytes")
            continue
        print(f"{name}: registered in {fn:x}")
        for ins in body(fn):
            t = target(ins)
            if t is None or any(a <= t < b for a, b in code):
                continue
            said = cstr(t)
            note = said and said[:150]
            print(f"    {ins.address:x} {ins.mnemonic} {ins.op_str}  -> {t:x} {note or ''}")
            if not said and any(a <= t < b for a, b in writable):
                data[t] = data[t + 8] = name
                first.setdefault(name, set()).add(fn)
hits, found, crowd = {}, list(exe.refs(data)), {}
for where, _, _ in found:
    crowd[where] = crowd.get(where, 0) + 1
for where, place, tail in found:
    if crowd[where] > CROWD:
        continue
    for back in range(2, 10):
        ins = next(md.disasm(bytes(rd(place - back, 16)), place - back, 1), None)
        if ins and target(ins) == where:
            fn = func(place)
            fn = fn[0] if fn else place
            if fn not in first[data[where]]:
                hits.setdefault(data[where], {})[place] = f"    {where:x} <- {ins.address:x} in {fn:x}: {ins.mnemonic} {ins.op_str}"
            break
for name in names:
    print(f"== {name}: {len(hits.get(name, {}))} places")
    print("\n".join(line for _, line in sorted(hits.get(name, {}).items())))
