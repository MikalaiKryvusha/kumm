"""Name the Unreal class of a vtable in the Oblivion Remastered executable: komp_exe_class.py <exe> <vtable rva | slot:rva of a function> ...

The game ships without RTTI for its Unreal classes. The way to the name: the vtable is written by the constructor, a small wrapper jumps to the
constructor, and the wrapper is handed to GetPrivateStaticClassBody together with the class name as wide text. So the tool walks the users of the
vtable up to four steps and prints the wide text beside them, nearest first. The class stands before its package «/Script/…».
`0xb8:0x3d7d930` first looks for the vtables that hold this function in that slot. 0xb8 is IsReadyForFinishDestroy, seen in the purge of the
garbage collector at 0x102EFC0. Reads the file only.
Trigger: by hand. Work: one pass over the code per step, about five seconds each.
Known answer to compare with: 0xb8:0x3d7d930 gives NiagaraSystem, bugs/202_komp_load_hang.md. [NOT-TESTED] on other classes
"""
from pathlib import Path
import runpy
import struct
import sys

import capstone
from capstone import x86

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_exe_refs  # noqa: E402

exe, wanted = sys.argv[1], sys.argv[2:]
sys.argv = [sys.argv[0], exe]
READ = runpy.run_path(str(HERE / "komp_exe_read.py"), run_name="x")
CODE = komp_exe_refs.Exe(exe)
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True


def tables(slot, function):
    """Vtable starts that hold the function in the slot."""
    want = struct.pack("<Q", READ["base"] + function)
    for name, va, _, raw, size in READ["secs"]:
        if name.startswith((".text", "_TEXT")):
            continue
        at = READ["m"].find(want, raw, raw + size)
        while at >= 0:
            yield va + at - raw - slot
            at = READ["m"].find(want, at + 8, raw + size)


def users(targets):
    """Starts of the functions that point at one of the addresses. A wrapper of a few bytes has no unwind entry, it starts at a multiple of 16."""
    found = set()
    for _, place, _ in CODE.refs(targets):
        o = CODE.offset(place)
        before = bytes(CODE.data[o - 3:o])
        if before[2] in (0xE8, 0xE9) or before[2] & 0xC7 == 0x05:
            part = READ["func"](place)
            found.add(part[0] if part else place & ~15)
    return found


def texts(function):
    """Wide text the function points at."""
    part = READ["func"](function)
    found = []
    for i in md.disasm(bytes(READ["rd"](part[0], part[1] - part[0])), part[0]) if part else ():
        for op in i.operands:
            if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
                text = READ["cstr"](i.address + i.size + op.mem.disp)
                if text and text.startswith("L"):
                    found.append(text)
    return found


def name(table):
    seen, now = set(), {table}
    for step in range(1, 5):
        now = users(now) - seen
        if len(now) > 40:  # a helper everybody calls leads nowhere
            break
        seen |= now
        for f in sorted(now):
            if found := texts(f):
                print(f"  step {step}  {f:x}  {' '.join(found[:6])}", flush=True)
                if any("/Script/" in t for t in found):
                    return


for item in wanted:
    slot, _, function = item.rpartition(":")
    for table in tables(int(slot, 16), int(function, 16)) if slot else [int(item, 16)]:
        print(f"vtable {table:x}", flush=True)
        name(table)
