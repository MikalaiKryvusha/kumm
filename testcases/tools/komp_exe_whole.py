"""The whole function around an address, its chained parts included: komp_exe_whole.py <exe> <rva> ... prints start, parts and direct callers."""
from pathlib import Path
import runpy
import struct
import sys

args = sys.argv[2:]
sys.argv = sys.argv[:2]
ns = runpy.run_path(str(Path(__file__).with_name("komp_exe_read.py")), run_name="x")
m, off, pd = ns["m"], ns["off"], ns["pd"]
o, n = off(pd[0]), pd[1] // 12
rows = [struct.unpack_from("<III", m, o + i * 12) for i in range(n)]


def root(row):
    while True:
        u = off(row[2])
        flags, codes = m[u] >> 3, m[u + 2]
        if not flags & 4:
            return row
        row = struct.unpack_from("<III", m, u + 4 + ((codes + 1) & ~1) * 2)


starts = []
for a in args:
    a = int(a, 16)
    mine = [r for r in rows if r[0] <= a < r[1]]
    if not mine:
        print(hex(a), "no unwind entry")
        continue
    top = root(mine[0])
    near = [r for r in rows if abs(r[0] - top[0]) < 0x4000]
    parts = [(hex(r[0]), hex(r[1])) for r in near if root(r)[0] == top[0]]
    print(hex(a), "belongs to", hex(top[0]), "parts", parts)
    starts.append(top[0])
ns["calls"](starts)
