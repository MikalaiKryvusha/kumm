# Where small places lie from the towns, by the map markers of Oblivion.esm: komp_where.py NAME …   metres east and north of the nearest town and of the Imperial City
import math
import os
import runpy
import struct
import sys
from pathlib import Path

os.environ["KUMM_ROOT"] = "D:/work/ai_sandbox/KUMM"
A = runpy.run_path(".work/ft_060_d16/tools/pack050/author_scripts.py")
_, walk, _, fields, _ = A["tools"]()
DATA = Path(".work/coord50/stock/OblivionRemastered/Content/Dev/ObvData/Data")
TOWNS = ("anvil", "bravil", "bruma", "cheydinhal", "chorrol", "kvatch", "leyawiin", "skingrad")
marks = {}
for r in walk((DATA / "Oblivion.esm").read_bytes(), "Oblivion.esm"):
    if r.tag != b"REFR":
        continue
    rows = list(fields(r.body))
    got = dict(rows)
    if b"XMRK" in got and b"FULL" in got:
        name = got[b"FULL"].rstrip(b"\0").decode("cp1252")
        marks.setdefault(name, struct.unpack_from("<ff", got[b"DATA"]))
if not sys.argv[1:]:
    print(len(marks), sorted(marks)[:400])
METRE = 0.0142875      # a unit of the old game
SIDES = ("east", "north-east", "north", "north-west", "west", "south-west", "south", "south-east")


def side(a, b):
    dx, dy = (b[0] - a[0]) * METRE, (b[1] - a[1]) * METRE
    return f"{math.hypot(dx, dy):.0f} m {SIDES[round(math.atan2(dy, dx) / (math.pi / 4)) % 8]}"


towns = {n: p for n, p in marks.items() if any(t in n.lower() for t in TOWNS) and any(w in n.lower() for w in ("gate", "castle", "city", "marker")) or "imperial" in n.lower()}
for want in sys.argv[1:]:
    place = tuple(map(float, want.split(","))) if "," in want else None
    for name, p in ([(want, place)] if place else [(n, p) for n, p in marks.items() if want.lower() in n.lower()]):
        near = sorted(towns, key=lambda t: math.dist(towns[t], p))[:3]
        print(name, [round(x) for x in p], "·", " · ".join(f"{side(towns[t], p)} of {t}" for t in near))
