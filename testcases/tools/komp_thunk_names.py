# Names of the UFUNCTIONs whose thunk calls or jumps to a native function (static, no game run). The way back of komp_native_func.py.
# Usage: komp_thunk_names.py <exe> <rva> ...
import mmap
import struct
import sys

import numpy as np

f = open(sys.argv[1], "rb")
m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
pe = struct.unpack_from("<I", m, 0x3c)[0]
count, opt = struct.unpack_from("<H", m, pe + 6)[0], struct.unpack_from("<H", m, pe + 20)[0]
base = struct.unpack_from("<Q", m, pe + 24 + 24)[0]
secs = []
for i in range(count):
    o = pe + 24 + opt + i * 40
    vs, va, rs, ro = struct.unpack_from("<IIII", m, o + 8)
    secs.append((m[o:o + 8].rstrip(b"\0"), va, rs, ro))


def offset(rva):
    return next((ro + rva - va for _, va, rs, ro in secs if va <= rva < va + rs), None)


_, tva, trs, tro = next(s for s in secs if s[0] == b".text")
text = np.frombuffer(m, np.uint8, trs, tro)
want = [int(a, 16) for a in sys.argv[2:]]
sites = {}
at = np.nonzero((text[:-5] == 0xE8) | (text[:-5] == 0xE9))[0]
rel = sum(text[at + 1 + k].astype(np.int64) << (8 * k) for k in range(4))
rel = np.where(rel >= 1 << 31, rel - (1 << 32), rel)
target = tva + at + 5 + rel
for w in want:
    for site in at[target == w]:
        sites[tva + int(site)] = w
for name, va, rs, ro in secs:
    if name not in (b".rdata", b".data"):
        continue
    q = np.frombuffer(m, np.uint64, rs // 8, ro)
    for site, w in sites.items():
        # A thunk is short: its start, the pointer in the table, lies at most 0x400 before the call (six arguments and a hit result take 0x244).
        for k in np.nonzero((q > base + site - 0x400) & (q <= base + site))[0]:
            p = offset(int(q[k - 1]) - base) if k else None
            if p is None:
                continue
            text8 = m[p:p + 80].split(b"\0")[0]
            if len(text8) > 2 and all(32 < c < 127 for c in text8):
                print(f"{w:x} thunk {int(q[k]) - base:x} call at {site:x} {text8.decode()}")
