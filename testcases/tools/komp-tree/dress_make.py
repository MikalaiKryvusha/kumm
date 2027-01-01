"""Lays the dress evenly over the whole tree and writes the tables of the mod. dress_make.py IN.npy OUT.lua

By six samples of KRINIK, 1 January 2027, 13:54, and his words before: balls lead and hang about a ball apart from the lowest branches to the star, three
sizes mixed at every height, gold ties the colours together, soul gems hang between them like icicles, nothing has its like beside it.
How: places are thrown over the outline of the tree, the large things first, each keeps the room of its size free, so the small ones fill the gaps.
Then the kinds are shuffled until no thing has its like among its nearest neighbours, colours that are close count too.
Input: the vertices of one spruce, verts.py. The tree of the mod is several copies of it round one trunk, COPIES, so it is thick from every side.
Units: centimetres and degrees in the axes of the tree, the trunk at 0 0.
"""
import math
from pathlib import Path
import random
import sys

import numpy as np

COPIES = [(0, 1.0, 0), (128, .97, -12), (241, .94, -4)]      # turn, scale, height of its foot
TRUNK = np.array([-5.0, -3.0, 0])
# The order is the order of KINDS in the mod: red, green, violet, golden ball, blue and dark soul gem, Varla and Welkynd stone.
SHARE = [19, 17, 16, 22, 10, 9, 4, 3]
SIZES = [(60, 23), (150, 16), (330, 10.5)]      # how many at most, the half of a ball in centimetres
GAP = 1.75                                      # the room of a thing in its own halves
CANDLES, SPARKS = 84, 700
NEIGHBOURS, SECOND = 6, 14      # a like thing among the nearest is forbidden, among the next ones unwelcome, they can meet at the edge of the outline
ALIKE = {(2, 5): .35, (1, 4): .2, (4, 7): .3, (6, 7): .3}      # how much two kinds look alike, 1 is the same
LOW, HIGH = 268, 1216
# The outline of the needles by height, measured on m2_den_ot_vorot of run d40rutree62a against the sky.
SHAPE = ([240, 300, 400, 500, 600, 730, 780, 830, 900, 976, 1025, 1074, 1123, 1172, 1221], [270, 300, 318, 322, 312, 288, 272, 245, 205, 170, 152, 118, 86, 60, 40])

dice = np.random.default_rng(62)


def reach(h):
    return np.interp(h, *SHAPE)


def throw(count):
    """Places over the surface, every square metre has the same chance."""
    h = np.linspace(LOW, HIGH, 4000)
    area = np.cumsum(reach(h)+15)
    z, a = np.interp(dice.random(count)*area[-1], area, h), dice.random(count)*2*math.pi
    return z, a


def on(z, a, depth):
    return np.column_stack([reach(z)*depth*np.cos(a), reach(z)*depth*np.sin(a), z])


def spiral(count, low, high, shift, depth):
    """COUNT places with the same share of the surface each, by the golden angle. DEPTH: how much of the reach, one value after another."""
    h = np.linspace(low, high, 4000)
    area = np.cumsum(reach(h))
    z = np.interp((np.arange(count)+.5)/count*area[-1], area, h)
    a = np.radians(shift+np.arange(count)*137.50776)
    return on(z, a, np.resize(depth, count))


# A candle stands in the middle of a real branch, seats.npy holds every such place, crown.py. The candles choose first, KRINIK calls them alone important, and the
# balls keep away from them. Each next candle takes the seat that is farthest from all the others, until a seat would have a candle nearer than APART.
SEATS, APART, SEATS_SUM = np.load(Path(__file__).with_name("seats.npy")), 64, 477158
candles = SEATS[[SEATS[:, 3].argmax()], :3]
away = np.linalg.norm(SEATS[:, :3]-candles[0], axis=1)
while len(candles) < CANDLES and away.max() > APART:
    k = away.argmax()
    candles = np.vstack([candles, SEATS[k, :3]])
    away = np.minimum(away, np.linalg.norm(SEATS[:, :3]-candles[-1], axis=1))
# Looked at one by one on portraits of run d40rutree63c, KRINIK at 15:09: these still showed the lower edge, centimetres they go down, by their number in the
# table. The numbers hold as long as seats.npy is the same, the sum says whether it is.
BY_EYE = {2: 7, 7: 7, 8: 8, 14: 6, 18: 6, 26: 6, 29: 8, 46: 7, 47: 6, 51: 8, 54: 6, 61: 6, 63: 8}
assert round(float(SEATS.sum())) == SEATS_SUM, "other seats, look at every candle again"
for number, down in BY_EYE.items():
    candles[number-1, 2] -= down
# A candle is a line from its foot to the flame, 45 cm.


def from_candles(p):
    """Centimetres from a point to the nearest candle."""
    line = candles-p
    line[:, 2] += np.clip(-line[:, 2], 0, 45)
    return np.linalg.norm(line, axis=1).min()


things = np.zeros((0, 3))
half = np.zeros(0)
for most, size in SIZES:
    z, a = throw(26000)
    shell, got = on(z, a, .9), 0
    for p in shell:
        scale = np.interp(p[2], [900, 1216], [1, .72])      # the crown is slender, its things are a little smaller
        if got < most and from_candles(p) > size*scale+17 and (len(half) == 0 or (np.linalg.norm(things-p, axis=1) > GAP*(half+size*scale)).all()):
            things, half, got = np.vstack([things, p]), np.append(half, size*scale), got+1
# Large ones lie deeper and low, small ones at the ends of the branches.
deep = np.interp(half, [8, 23], [.97, .84])+dice.uniform(-.04, .04, len(half))
things[:, :2] *= (deep/.9)[:, None]


def colours(pts):
    """A kind for every thing in the given shares. Two things change their kinds as long as like things come apart by it."""
    rnd, n, total = random.Random(62), len(pts), sum(SHARE)
    kinds = [k for k, s in enumerate(SHARE) for _ in range(round(s*n/total))][:n]
    kinds += [3]*(n-len(kinds))
    rnd.shuffle(kinds)
    far = np.linalg.norm(pts[:, None]-pts[None], axis=2)
    order = np.argsort(far, axis=1)[:, 1:SECOND+1]
    close = [{} for _ in range(n)]
    for i in range(n):
        for rank, j in enumerate(order[i].tolist()):
            w = 1.0 if rank < NEIGHBOURS else .22
            close[i][j] = max(w, close[i].get(j, 0))
            close[j][i] = max(w, close[j].get(i, 0))
    look = [[1.0 if a == b else ALIKE.get((min(a, b), max(a, b)), 0) for b in range(len(SHARE))] for a in range(len(SHARE))]

    def cost(i, k):
        return sum(w*look[k][kinds[j]] for j, w in close[i].items())
    steps = 420000
    for step in range(steps):
        i, j = rnd.randrange(n), rnd.randrange(n)
        a, b = kinds[i], kinds[j]
        if a == b:
            continue
        before = cost(i, a)+cost(j, b)
        kinds[i], kinds[j] = b, a
        if cost(i, b)+cost(j, a) > before+max(0, .5*(1-step/(steps*.8))*rnd.random()):
            kinds[i], kinds[j] = a, b
    same = [w for i in range(n) for j, w in close[i].items() if j < i and kinds[i] == kinds[j]]
    return kinds, (sum(w == 1 for w in same), len(same))


kind, pairs = colours(things)


sparks = spiral(SPARKS, LOW-15, HIGH, 29, (.95, .72, .88, .64, 1.0, .80))
garland, turns, count = [], 8, 340      # a line down the cone with a little sag between two branches
for n in range(count):
    t = n/(count-1)
    h = 1200-(1200-275)*t**.80
    w, wide = turns*2*math.pi*t**.86, reach(h)*.97
    garland.append((wide*math.cos(w), wide*math.sin(w), h-7*abs(math.sin(n*math.pi/9))))

rows = ["-- Written by testcases/tools/komp-tree/dress_make.py of KUMM, do not edit. Centimetres in the axes of the tree, the trunk at 0 0.",
        "local COPIES = {" + ", ".join(f"{{{y}, {s}, {u}}}" for y, s, u in COPIES) + "}", "-- kind, x, y, z, turn, the half of a ball", "local PLACES = {"]
for i in np.argsort(-things[:, 2]):
    p = things[i]
    rows.append(f"  {{{kind[i]+1}, {p[0]:.0f}, {p[1]:.0f}, {p[2]:.0f}, {math.degrees(math.atan2(p[1], p[0])):.0f}, {half[i]:.0f}}},")
for name, table in (("CANDLES", candles), ("GARLAND", garland), ("SPARKS", sparks)):
    rows += ["}", f"local {name} = {{"] + [f"  {{{p[0]:.0f}, {p[1]:.0f}, {p[2]:.0f}}}," for p in table]
rows.append("}")
open(sys.argv[2], "w", encoding="utf8", newline="\n").write("\n".join(rows)+"\n")
band = np.histogram(things[:, 2], np.arange(250, 1251, 100))[0]
area = np.array([2*math.pi*reach(h+50)*1.05 for h in range(250, 1250, 100)])/100
quarter = np.bincount(((np.degrees(np.arctan2(things[:, 1], things[:, 0]))+360) % 360//90).astype(int), minlength=4)
print(len(things), "things, sizes", [int((np.abs(half-s) < 2.4).sum()) for _, s in SIZES], "kinds", np.bincount(kind).tolist(), "like among the nearest, among all near", pairs,
      "a square metre by height", (band/area).round(1).tolist(), "quarters", quarter.tolist(), "candles", len(candles), "bytes", sum(map(len, rows)))
