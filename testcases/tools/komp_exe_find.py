"""Find a place in the game's executable by a name. Reads the file only, the companion of komp_exe_dis.py, which then shows the code.

  komp_exe_find.py <exe> names <regex>             texts of the file that match, ascii (a) and utf-16 (w), with their rva
  komp_exe_find.py <exe> native <name> ...         where Unreal registers a native function of this name: the thunk, its neighbours of the same class, the calls inside.
                                                   Of two pairs the second one with the small jumps leads to the C++ function itself
  komp_exe_find.py <exe> vtable <Class> <slot> ... the tables of a class by its RTTI name and the functions in these slots, offsets in hex
  komp_exe_find.py <exe> refs <rva> ...            every lea, mov, call and jmp relative to rip and every pointer that leads there

Tried on 27 December 2026 on answers read by hand, KUMM bug 206: ToggleDrawWeaponPressed to 489AF50, HighProcess slot 648 to 667C250, the callers of 65CBD90.
"""
from pathlib import Path
import re
import runpy
import struct
import sys

HERE = Path(__file__).resolve().parent
EXE, WHAT, *WORDS = sys.argv[1:] if len(sys.argv) > 3 else (None, None)
if WHAT not in ("names", "native", "vtable", "refs"):
    raise SystemExit(__doc__)
sys.argv = [sys.argv[0], EXE]
READ = runpy.run_path(str(HERE / "komp_exe_read.py"), run_name="x")
base, rd, q, func = (READ[k] for k in ("base", "rd", "q", "func"))
data = READ["m"][:]


def rva(offset):
    return next((va + offset - raw for _, va, _, raw, size in READ["secs"] if raw <= offset < raw + size), None)


def places(what, step=1):
    at = data.find(what)
    while at >= 0:
        yield at
        at = data.find(what, at + step)


def names(pattern):
    want, seen = re.compile(pattern), {}
    for kind, shape in (("a", rb"[\x20-\x7e]{5,200}"), ("w", rb"(?:[\x20-\x7e]\x00){5,200}")):
        for x in re.finditer(shape, data):
            text = (x.group() if kind == "a" else x.group()[::2]).decode()
            if want.search(text):
                seen.setdefault((text, kind), []).append(rva(x.start()))
    for (text, kind), at in sorted(seen.items()):
        print(kind, " ".join(f"{a:x}" for a in at[:4] if a), text)


def text(at):
    raw = rd(at, 120)
    end = raw.find(b"\0")
    return raw[:end].decode() if end > 0 and all(32 <= c < 127 for c in raw[:end]) else None


def native(name):
    import capstone
    for at in places(b"\0" + name.encode() + b"\0"):
        for pair in places(struct.pack("<Q", base + rva(at + 1)), 8):
            pair = rva(pair)
            fn = q(pair + 8) - base
            if not 0x1000 < fn < 0x9000000:
                continue
            near = ((text(q(pair + 16 * k) - base) if 0 < q(pair + 16 * k) - base < 0xa000000 else None, q(pair + 16 * k + 8) - base) for k in range(-10, 11))
            print(f"{name}: pair {pair:x}, thunk {fn:x}\n   beside:", " ".join(f"{n}@{f:x}" for n, f in near if n))
            end = (func(fn) or (0, fn + 0x20))[1]
            for i in capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64).disasm(bytes(rd(fn, end - fn)), fn):
                if i.mnemonic in ("call", "jmp"):
                    print(f"   {i.address:x} {i.mnemonic} {i.op_str}")


def vtable(name, *slots):
    kind = next(places(b".?AV" + name.encode() + b"@@\0"), None)
    if kind is None:
        raise SystemExit("no such class")
    for at in places(struct.pack("<I", rva(kind) - 16)):
        if at < 12 or struct.unpack_from("<I", data, at - 12)[0] != 1 or not rva(at):      # a complete object locator of 64 bits begins with 1
            continue
        for table in places(struct.pack("<Q", base + rva(at) - 12), 8):
            first = rva(table) + 8
            print(f"{name} table {first:x} for the part at +{struct.unpack_from('<I', data, at - 8)[0]:x}", " ".join(f"{s}={q(first + int(s, 16)) - base:x}" for s in slots))


def refs(*wanted):
    import numpy as np
    wanted, raw = [int(w, 16) for w in wanted], np.frombuffer(data, dtype=np.uint8)
    for name, va, _, start, size in READ["secs"]:
        part = raw[start:start + size]
        for shift in range(4):
            value = part[shift:shift + (len(part) - shift) // 4 * 4].view("<i4").astype(np.int64)
            behind = va + shift + 4 * np.arange(len(value), dtype=np.int64) + 4
            for goal in wanted:
                for i in np.nonzero(value + behind == goal)[0]:
                    at = int(behind[i]) - 4
                    if func(at) or name.startswith(".text"):
                        print(f"{goal:x} <- {at:x} behind {bytes(part[max(at - va - 3, 0):at - va]).hex()} in {func(at) and hex(func(at)[0])}")
        value = part[:len(part) // 8 * 8].view("<u8")
        for goal in wanted:
            for i in np.nonzero(value == base + goal)[0]:
                print(f"{goal:x} <- pointer at {va + 8 * int(i):x} {name}")


if WHAT == "native":
    for word in WORDS:
        native(word)
else:
    {"names": names, "vtable": vtable, "refs": refs}[WHAT](*WORDS)
