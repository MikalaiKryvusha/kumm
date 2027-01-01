"""The heap of presents round the foot of the tree at one place: gifts_make.py X Y Z SIZE GROUND.txt UNDER.txt OUT.lua ["X,Y X,Y"]

X Y Z the trunk and its ground, SIZE the part of the full tree, GROUND.txt the answer of ground.lua for a square of at least 3.8 m to each side,
UNDER.txt the one of under.lua for the same square, OUT.lua the table for mod_make.py.
The last word names the points of the path grid that are off while the tree stands, grid.py, their lines are no way then.
By the samples of KRINIK, 1 January 2027, 13:54: boxes lie close at the edge of the lowest branches, small ones stand on large ones, red and white lead.
A box takes a circle of half its diagonal, no two circles meet on the ground, neighbours differ in paper. Centimetres from the trunk.
His question of 14:06: no present stands in the way of a citizen. The lines come from the path grid of the game, paths.py, a citizen is 34 cm to each side,
bodies.lua, and WAY keeps 16 cm more. A present lies along the ground under it, as on real snow, where that is
even within ROUGH and no steeper than STEEP. What lies higher than
LEDGE over the foot of the trunk is a wall or a roof and no ground. KRINIK at 14:46: no present and no bench stand in one another. So a present lies on
FLOOR alone and keeps APART to everything else a ray has met.
"""
import math
from pathlib import Path
import random
import re
import sys

import paths

X, Y, Z, SIZE = map(float, sys.argv[1:5])
said, under_said, OUT = Path(sys.argv[5]).read_text("utf8"), Path(sys.argv[6]).read_text("utf8"), Path(sys.argv[7])
WAY, STEEP, ROUGH, LEDGE, APART = 50, .5, 5, 45, 14
FLOOR = re.compile("Landscape|SnowPile|BrumaLedge|Rock_Dress|Steps")
rnd = random.Random(1224)
# paper and ribbon, the numbers of PAPER and RIBBON in the module: 1 red brocade, 2 violet blue, 3 green brocade, 4 navy, 5 plain red, 6 white linen; 1 gold, 2 red, 3 white
LOOKS = [(5, 3), (6, 2), (3, 1), (5, 1), (4, 1), (6, 2), (1, 1), (3, 2), (5, 3), (2, 1)]
CHESTS = [("orderedchest", 24, .32, 52), ("jewel", -14, 1.8, 36), ("upper", 66, .64, 46), ("jewel", 40, 1.5, 30)]
NEAR, FAR = 185*SIZE, 330*SIZE+(1-SIZE)*120

x0, step = map(float, re.search(r"x from (-?\d+) step (\d+)", said).groups())
GRID = {float(y): [None if h == "none" else float(h) for h in row.split()] for y, row in re.findall(r"(-?\d+):([-\d none]+?) \|", said)}
YS = sorted(GRID)
NAMES = dict(re.findall(r"([A-Z])=([^ ]+)", under_said))
u0, ustep = map(float, re.search(r"x from (-?\d+) step (\d+)", under_said).groups())
THINGS = [(u0+i*ustep-X, float(y)-Y) for y, row in re.findall(r"(-?\d+):([A-Z]+) ", under_said) for i, letter in enumerate(row) if not FLOOR.search(NAMES[letter])]
OFF = [tuple(map(float, q.split(","))) for q in (sys.argv[8].split() if len(sys.argv) > 8 else [])]
LINES = [(a, b) for a, b in paths.bruma()[1] if paths.far((X, Y), a, b) < 900 and not any(math.dist(q, e[:2]) < 3 for q in OFF for e in (a, b))]
taken, chests, refused = [], [], {"way": 0, "steep": 0, "thing": 0}


def ground(x, y):
    """Height over Z at a point counted from the trunk, between the four rays round it. None where a ray found nothing."""
    i, j = (X+x-x0)/step, (Y+y-YS[0])/step
    a, b = int(i), int(j)
    if not (0 <= b < len(YS)-1 and 0 <= a < len(GRID[YS[0]])-1):
        return None
    four = [GRID[YS[b+q]][a+p] for q in (0, 1) for p in (0, 1)]
    if None in four:
        return None
    u, v = i-a, j-b
    return four[0]*(1-u)*(1-v)+four[1]*u*(1-v)+four[2]*(1-u)*v+four[3]*u*v-Z


def even(x, y, size):
    """The ground under the middle of a round present and its rise to +x and +y, or None where no present lies well."""
    at = [(size*r*math.cos(k*math.pi/4), size*r*math.sin(k*math.pi/4)) for r in (.5, 1) for k in range(8)]
    under = [ground(x+u, y+v) for u, v in at]
    if None in under or max(under) > LEDGE:
        return None
    middle, square = sum(under)/16, sum(u*u for u, _v in at)
    east, south = (sum(q[k]*h for q, h in zip(at, under))/square for k in (0, 1))
    rough = max(abs(h-middle-east*u-south*v) for (u, v), h in zip(at, under))
    return None if rough > ROUGH or math.hypot(east, south) > STEEP else (middle, east, south)


def over(x, y, z, east, south, up):
    """The point so many centimetres over another along the ground that leans."""
    n = math.sqrt(east*east+south*south+1)
    return x-east/n*up, y-south/n*up, z+up/n


def free(size):
    for _ in range(2500):
        a, r = rnd.random()*2*math.pi, math.sqrt(rnd.uniform(NEAR**2, FAR**2))
        x, y = r*math.cos(a), r*math.sin(a)
        if any(math.hypot(x-t[0], y-t[1]) <= size+t[2]+1 for t in taken):
            continue
        if any(paths.far((X+x, Y+y), p, q) < size+WAY for p, q in LINES):
            refused["way"] += 1
            continue
        if any(math.hypot(x-t[0], y-t[1]) < size+APART for t in THINGS):
            refused["thing"] += 1
            continue
        low = even(x, y, size)
        if low is None:
            refused["steep"] += 1
            continue
        return x, y, *low
    return None


for name, yaw, scale, size in CHESTS:
    spot = free(size)
    if spot:
        x, y, low, east, south = spot
        taken.append((x, y, size, None))
        chests.append((name, x, y, low-1, yaw+round(math.degrees(math.atan2(y, x))), scale, east, south))
wishes = [(rnd.uniform(66, 84), rnd.uniform(52, 64), rnd.uniform(38, 60)) for _ in range(9)] + [(rnd.uniform(44, 58), rnd.uniform(38, 48), rnd.uniform(26, 42)) for _ in range(14)] \
    + [(rnd.uniform(28, 36), rnd.uniform(24, 32), rnd.uniform(18, 26)) for _ in range(12)]
boxes = []
for w, d, h in wishes:
    half = math.hypot(w, d)/2*.86
    spot = free(half)
    if not spot:
        continue
    near = {t[3] for t in taken if t[3] is not None and math.hypot(spot[0]-t[0], spot[1]-t[1]) < 130}
    look = next((k for k in rnd.sample(range(len(LOOKS)), len(LOOKS)) if LOOKS[k][0] not in near), 0)
    taken.append((*spot[:2], half, LOOKS[look][0]))
    boxes.append((*spot[:2], spot[2]-1, rnd.randrange(-45, 45), w, d, h, look, *spot[3:]))
below = len(boxes)
for x, y, z, yaw, w, d, h, look, east, south in [b for b in boxes if b[4] > 60]:      # a smaller one on most of the large ones
    if rnd.random() < .8:
        other = rnd.choice([k for k in range(len(LOOKS)) if LOOKS[k][0] != LOOKS[look][0]])
        boxes.append((*over(x+rnd.uniform(-5, 5), y+rnd.uniform(-5, 5), z, east, south, h), yaw+rnd.randrange(15, 60), w*.6, d*.62, rnd.uniform(20, 32), other, east, south))
rows = [f"-- Written by testcases/tools/komp-tree/gifts_make.py of KUMM for {X:.0f} {Y:.0f}, do not edit. x, y, height, turn, width, depth, tall, paper, ribbon, rise to x, to y", "local BOXES = {"]
rows += [f"  {{{x:.0f}, {y:.0f}, {z:.0f}, {yaw}, {w:.0f}, {d:.0f}, {h:.0f}, {LOOKS[k][0]}, {LOOKS[k][1]}, {east:.2f}, {south:.2f}}}," for x, y, z, yaw, w, d, h, k, east, south in boxes]
rows += ["}", "-- mesh, x, y, height, turn, scale, rise to x, to y", "local CHESTS = {"] + [f'  {{"{n}", {x:.0f}, {y:.0f}, {z:.0f}, {yaw}, {s}, {east:.2f}, {south:.2f}}},' for n, x, y, z, yaw, s, east, south in chests] + ["}"]
OUT.write_text("\n".join(rows)+"\n", "utf8", newline="\n")
# The count of the finished table, not of the search: how near a present comes to a way, and the height between the lowest and the highest.
way = min((paths.far((X+t[0], Y+t[1]), p, q)-t[2] for t in taken for p, q in LINES), default=999)
quarters = [sum(1 for t in taken if (math.degrees(math.atan2(t[1], t[0])) % 360)//90 == k) for k in range(4)]
print(below, "on the ground", len(boxes)-below, "on others", len(chests), "chests, quarters", quarters, f"nearest way {way:.0f} cm, trunk {min((paths.far((X, Y), p, q) for p, q in LINES), default=999):.0f} cm, heights",
      f"{min(b[2] for b in boxes):.0f} to {max(b[2] for b in boxes[:below]):.0f}, refused for a way {refused['way']}, for the ground {refused['steep']}, for a thing {refused['thing']}")
