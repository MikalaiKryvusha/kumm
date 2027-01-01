"""The chest that opens stands at the front, in sight of whoever comes from the gate: gift_front.py NAME GROUND.txt UNDER.txt [SCALE]

Nothing may stand between it and the gate, so a player sees at once which one is for him. The metal chest goes, it looks as if it opened and does not.
The ground, the evenness, the walls and ways are those of gifts_make.py, as in gifts_move.py. Of all free spots the one most to the gate wins, far from the trunk.
"""
import math
import re
import sys
from pathlib import Path

import grid

HERE = Path(__file__).resolve().parent
name, ground_file, under_file = sys.argv[1:4]
SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else .75
GATE = 39852, -209596      # mod_make.py
row = next(line.split() for line in (HERE/"spots/spots.txt").read_text("utf8").splitlines() if line.startswith(name + " "))
table = HERE/"spots"/row[6]
points, _ = grid.town()
make = (HERE/"gifts_make.py").read_text("utf8")
make = make[:make.index("for name, yaw, scale, size in CHESTS:")].replace("WAY, STEEP, ROUGH, LEDGE, APART = 50,", "WAY, STEEP, ROUGH, LEDGE, APART = 130,")
sys.argv = ["gifts_make.py", row[1], row[2], row[3], row[4], ground_file, under_file, "-", " ".join(f"{points[0x30413, int(k)][0]},{points[0x30413, int(k)][1]}" for k in row[5].split(","))]
G = {"__file__": str(HERE/"gifts_make.py"), "__name__": "moving"}
exec(compile(make, "gifts_make.py", "exec"), G)
X, Y = float(row[1]), float(row[2])
way = math.atan2(GATE[1]-Y, GATE[0]-X)
text = [line for line in table.read_text("utf8").splitlines() if not re.match(r'^  \{"(orderedchest|upper)"', line)]
others = []
for line in text:
    v = re.match(r'^  \{(?:"(\w+)", )?(.*)\},$', line)
    if v:
        num = [float(k) for k in v[2].split(", ")]
        others.append((num[0], num[1], 36 if v[1] else math.hypot(num[4], num[5])/2*.86, None))
size = 72*SCALE
best = None
for k in range(-70, 71, 2):
    for r in range(170, 330, 6):
        a = way+math.radians(k)
        x, y = r*math.cos(a), r*math.sin(a)
        if any(math.hypot(x-t[0], y-t[1]) < size+t[2]+2 for t in others):
            continue
        # What stands before it, seen from the gate: further out and not further aside than the chest is wide.
        u = lambda t: ((t[0]-x)*math.cos(way)+(t[1]-y)*math.sin(way), abs(-(t[0]-x)*math.sin(way)+(t[1]-y)*math.cos(way)))
        if any(u(t)[0] > 0 and u(t)[1] < size*.6+t[2] for t in others):
            continue
        if any(G["paths"].far((X+x, Y+y), p, q) < size+130 for p, q in G["LINES"]) or any(math.hypot(x-t[0], y-t[1]) < size+14 for t in G["THINGS"]):
            continue
        low = G["even"](x, y, size)
        if low is None:
            continue
        steep = math.hypot(low[1], low[2])
        score = abs(k)+120*steep+abs(r-235)*.12
        if best is None or score < best[0]:
            best = (score, x, y, low, k, r)
assert best, "no open spot before the tree"
_, x, y, (low, east, south), k, r = best
text.insert(text.index("local CHESTS = {")+1, f'  {{"upper", {x:.0f}, {y:.0f}, {low-1:.0f}, 0, {SCALE}, {east:.2f}, {south:.2f}}},')
table.write_bytes(("\n".join(text)+"\n").encode("utf8"))
print(f"{name}: the chest at {x:.0f} {y:.0f}, {k} degrees beside the way to the gate, {r} cm from the trunk, slope {math.hypot(east, south):.2f}, {len(others)} other things")
