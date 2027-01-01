"""The places of the vertices of a cooked static mesh: every long run of float triplets inside the known box of the mesh. verts.py FOLDER HALFX HALFY HALFZ MIDX MIDY MIDZ OUT.npy"""
import sys
from pathlib import Path

import numpy as np

folder, out = Path(sys.argv[1]), sys.argv[8]
half, mid = np.array(sys.argv[2:5], float) + 4, np.array(sys.argv[5:8], float)
best = []
for file in sorted(folder.rglob("*")):
    if not file.is_file() or file.stat().st_size < 4096:
        continue
    raw = file.read_bytes()
    for shift in range(4):
        for phase in range(3):
            start = shift + 4*phase
            a = np.frombuffer(raw, "<f4", offset=start, count=(len(raw)-start)//12*3).reshape(-1, 3)
            with np.errstate(invalid="ignore"):
                good = np.isfinite(a).all(1) & (np.abs(a-mid) <= half).all(1) & (np.abs(a).max(1) > 1e-3)
            edge = np.flatnonzero(np.diff(np.concatenate([[0], good.view("i1"), [0]])))
            for b, e in zip(edge[::2], edge[1::2]):
                if e-b > 400:
                    span = np.ptp(a[b:e], axis=0)
                    if (span > half*1.2).all():
                        best.append((e-b, file.name, start+12*b, a[b:e].copy()))
best.sort(key=lambda r: -r[0])
for n, name, at, v in best[:8]:
    print(n, name, at, "min", v.min(0).round(), "max", v.max(0).round())
if best:
    np.save(out, best[0][3])
