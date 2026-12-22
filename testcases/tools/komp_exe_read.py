# Disassemble game functions by RVA and resolve RTTI names of vtables.
# Usage: komp_exe_read.py <exe> <rva>[:<size>] ... | vt <rva> ... | calls <rva> ...  (disassembly, vtables, direct callers)
import mmap
import struct
import sys

import capstone
from capstone import x86

f = open(sys.argv[1], 'rb')
m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
pe = struct.unpack_from('<I', m, 0x3c)[0]
n = struct.unpack_from('<H', m, pe + 6)[0]
opt = struct.unpack_from('<H', m, pe + 20)[0]
base = struct.unpack_from('<Q', m, pe + 24 + 24)[0]
secs = []
for i in range(n):
    o = pe + 24 + opt + i * 40
    vs, va, rs, ro = struct.unpack_from('<IIII', m, o + 8)
    secs.append((bytes(m[o:o + 8]).rstrip(b'\0').decode('latin1'), va, vs, ro, rs))


def off(r):
    for nme, va, vs, ro, rs in secs:
        if va <= r < va + max(vs, rs):
            return ro + r - va if r - va < rs else None
    return None


def rd(r, k):
    o = off(r)
    return m[o:o + k] if o is not None else b''


def q(r):
    b = rd(r, 8)
    return struct.unpack('<Q', b)[0] if len(b) == 8 else 0


pd = struct.unpack_from('<II', m, pe + 24 + 112 + 3 * 8)


def func(r):
    lo, hi = 0, pd[1] // 12
    o = off(pd[0])
    while lo < hi:
        mid = (lo + hi) // 2
        b, e, u = struct.unpack_from('<III', m, o + mid * 12)
        if r < b:
            hi = mid
        elif r >= e:
            lo = mid + 1
        else:
            return b, e
    return None


def rtti(vt):
    c = q(vt - 8)
    if not c:
        return None
    c -= base
    b = rd(c, 24) if 0 < c < 0x10000000 else b''
    if len(b) < 24:
        return None
    sig, of, cd, td, chd, selfr = struct.unpack('<IIIIII', b)
    if sig != 1 or selfr != c:
        return None
    nm = bytes(rd(td + 16, 200)).split(b'\0')[0].decode('latin1')
    return nm + (f'+{of:x}' if of else '')


def cstr(r):
    b = bytes(rd(r, 100))
    s = b.split(b'\0')[0]
    if len(s) >= 4 and all(32 <= c < 127 for c in s):
        return repr(s.decode())
    w = b.decode('utf-16le', 'ignore').split('\0')[0]
    if len(w) >= 4 and all(32 <= ord(c) < 127 for c in w):
        return 'L' + repr(w)
    return None


def calls(targets):
    """Every direct call/jmp rel32 in the executable sections that lands on a target."""
    want = set(targets)
    for nme, va, vs, ro, rs in secs:
        if nme not in ('.text', '.textbss', '_TEXT_CN') and not nme.startswith('.text'):
            continue
        blob = m[ro:ro + rs]
        for op in (b'\xe8', b'\xe9'):
            i = blob.find(op)
            while i >= 0 and i + 5 <= len(blob):
                t = va + i + 5 + struct.unpack_from('<i', blob, i + 1)[0]
                if t in want:
                    fn = func(va + i)
                    print(f'{t:x} <- {va + i:x} {"call" if op == b"\xe8" else "jmp"} in {fn and hex(fn[0])}')
                i = blob.find(op, i + 1)


def main():
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    a = sys.argv[2:]
    if a[0] == 'vt':
        for x in a[1:]:
            r = int(x, 16)
            print(x, rtti(r), [hex(q(r + 8 * i) - base) for i in range(8)])
        return
    if a[0] == 'calls':
        calls([int(x, 16) for x in a[1:]])
        return
    for x in a:
        r, _, s = x.partition(':')
        r = int(r, 16)
        fn = func(r)
        end = r + int(s, 16) if s else fn[1]
        print(f'==== {r:x} pdata {fn and tuple(map(hex, fn))}')
        for i in md.disasm(bytes(rd(r, end - r)), r):
            t = ''
            for op in i.operands:
                if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
                    d = i.address + i.size + op.mem.disp
                    t = f' ; {d:x} {rtti(d) or cstr(d) or ""}'
            print(f'{i.address:x}: {i.mnemonic} {i.op_str}{t}')


if __name__ == '__main__':
    main()
