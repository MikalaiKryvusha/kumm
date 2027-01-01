"""Which presents the ways of the citizens come too near to, with some points of the grid off: room_ways.py NAME [OFF,OFF,...] [ROOM cm]   the names of spots.txt

A citizen cuts the corners of his way: on 1 January 2027 the people of Bruma walked up to 120 cm beside the line of the grid and through a row of presents that kept
50 cm to it, walkers.lua and walked.py. So every present, the chests and the one that opens keep ROOM to every line that stays, 130 by default.
Prints the lines that stay and come near, the presents each one of them loses, the longest detour and whether anybody is cut off.
"""
import math
import re
import sys
from pathlib import Path

import grid
import paths

HERE = Path(__file__).resolve().parent
name, off_said = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
ROOM = float(sys.argv[3]) if len(sys.argv) > 3 else 130
row = next(line.split() for line in (HERE/"spots/spots.txt").read_text("utf8").splitlines() if line.startswith(name + " "))
X, Y = float(row[1]), float(row[2])
off = {(0x30413, int(k)) for k in (off_said or row[5]).split(",")}
text = (HERE/"spots"/row[6]).read_text("utf8")
things = [(float(x), float(y), math.hypot(float(w), float(d))/2*.86, f"present {x} {y}") for x, y, w, d in re.findall(r"^  \{(-?\d+), (-?\d+), -?\d+, -?\d+, (\d+), (\d+),", text, re.M)]
SIZE = {"orderedchest": 52, "jewel": 36, "upper": 46}
things += [(float(x), float(y), SIZE[n], f"{n} {x} {y}") for n, x, y in re.findall(r'^  \{"(\w+)", (-?\d+), (-?\d+),', text, re.M)]
points, ways = grid.town()
lost, lines = {}, {}
for a in ways:
    for b in ways[a]:
        if a < b and a not in off and b not in off and paths.far((X, Y), points[a], points[b]) < 700:
            for x, y, r, what in things:
                room = paths.far((X+x, Y+y), points[a], points[b])-r
                if room < ROOM:
                    lines.setdefault((a[1], b[1]), []).append(f"{what} {room:.0f}")
                    lost[what] = min(room, lost.get(what, 999))
for line, what in sorted(lines.items(), key=lambda kv: -len(kv[1])):
    print("line", line, "at", round(paths.far((X, Y), points[0x30413, line[0]], points[0x30413, line[1]])), "cm:", "; ".join(what))
edge = {b for a in off for b in ways[a]}-off
start = max(points, key=lambda p: len(ways[p]) if p not in off and p not in edge else 0)
before, after = grid.reach(ways, start, set()), grid.reach(ways, start, off)
print("cut off:", [p[1] for p in before if p not in after and p not in off] or "nobody")
worst = (0, 0, 0)
for a in edge:
    old, new = grid.reach(ways, a, set()), grid.reach(ways, a, off)
    worst = max([worst]+[(new.get(b, math.inf)-old[b], old[b], new.get(b, math.inf)) for b in edge if b in old])
print(f"{name}: off {sorted(p[1] for p in off)}, {len(things)} things, too near {len(lost)}, longest detour {worst[0]/100:.1f} m, {worst[1]/100:.1f} before")
