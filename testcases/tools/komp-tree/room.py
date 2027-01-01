"""Where the tree has room: room.py X Y WIDE.txt [GAP cm] [WAY cm] [SIZES] [LOW.txt]   the nearest free spots to the wanted one, for four sizes of the tree or for 1,.9 as named.

WIDE.txt is the answer of ground.lua from high above, a square wider than the search by 3.5 m. A roof counts for the height it hangs at, EAVES thick, the
tree is narrow up there. LOW.txt is a second answer with its rays from 4 m over the ground: where such a ray begins inside a thing, there stands a wall. A branch keeps GAP to every wall and roof, 20 by default, and FIRE to every brazier, it may lie on a rock or on snow by DEEP. The trunk keeps
WAY to the lines of the citizens, 90 by default.
KRINIK at 14:31 on 1 January 2027: the tree under the attic window stood in the house. Until then only the ways had been measured and no wall.
"""
import math
from pathlib import Path
import re
import sys

import numpy as np

import paths

SINK = 190      # how deep the trunk stands in the ground, as in the module
SHAPE = ([240, 300, 400, 500, 600, 730, 780, 830, 900, 976, 1025, 1074, 1123, 1172, 1221], [270, 300, 318, 322, 312, 288, 272, 245, 205, 170, 152, 118, 86, 60, 40])      # dress_make.py
WALL, DEEP, FIRE, ROOF, EAVES = 170, 45, 55, 450, 110
SIZES = tuple(float(v) for v in sys.argv[6].split(",")) if len(sys.argv) > 6 else (1, .9, .8, .7)


def scan(file, walls=False):
    """Points x, y, height out of the answer of ground.lua, or with walls the points where its rays began inside something."""
    said = Path(file).read_text("utf8")
    x0, step = (float(v) for v in re.findall(r"x from (-?\d+) step (\d+)", said)[0])
    return np.array([(x0+i*step, float(y), float(h)) for y, row in re.findall(r"(-?\d+):([-\d none]+?) \|", said) for i, h in enumerate(row.replace("none", "-1").split()) if (h == "-1") == walls])


def widest(top, size):
    """The longest branch that is not higher than a thing of this height over the foot, for an array of heights."""
    hs = np.arange(SHAPE[0][0], 1290, 10.)
    grown = np.maximum.accumulate(np.interp(hs, *SHAPE))
    return np.where(top/size+SINK < hs[0], 0, grown[np.clip(((top/size+SINK-hs[0])/10).astype(int), 0, len(hs)-1)])*size


def room(p, fires, x, y, size, foot, walls=None):
    """Centimetres free beyond the branches: to the nearest wall or roof, to the nearest rock, to the nearest fire. 999 is nothing near."""
    d, top = np.hypot(p[:, 0]-x, p[:, 1]-y), p[:, 2]-foot
    near = d < 400
    wall, rock, roof = near & (top > WALL) & (top <= ROOF), near & (top > 55) & (top <= WALL) & (top > d*.45), near & (top > ROOF)
    free = [float((d[w]-widest(top[w], size)).min()) if w.any() else 999. for w in (wall, rock)]
    if roof.any():      # from 500 up the branches grow shorter, so the underside decides
        free[0] = min(free[0], float((d[roof]-np.interp((top[roof]-EAVES)/size+SINK, *SHAPE, right=25)*size).min()))
    if walls is not None and len(walls):
        free[0] = min(free[0], float(np.hypot(walls[:, 0]-x, walls[:, 1]-y).min())-322*size)
    return (*free, min((math.hypot(fx-x, fy-y)-60 for fx, fy in fires), default=999.)-322*size)


if __name__ == "__main__":
    X, Y = float(sys.argv[1]), float(sys.argv[2])
    GAP, WAY = (float(v) for v in (sys.argv[4:6]+["20", "90"][len(sys.argv[4:6]):]))
    p = scan(sys.argv[3])
    _worlds, lines, things = paths.bruma()
    lines = [(a, b) for a, b in lines if paths.far((X, Y), a, b) < 1400]
    fires = [q[:2] for name, _k, q in things if re.search("brai[sz]er|brazier|fire", name, re.I) and math.hypot(q[0]-X, q[1]-Y) < 1200]
    here = p[np.hypot(p[:, 0]-X, p[:, 1]-Y) < 45, 2].min()
    print(f"wanted {X:.0f} {Y:.0f} ground {here:.0f}, fires {len(fires)}, wall rock fire:", *(f"{s} " + " ".join(f"{v:.0f}" for v in room(p, fires, X, Y, s, here)) + ";" for s in SIZES))
    spots = []
    for x in np.arange(X-600, X+601, 20):
        for y in np.arange(Y-600, Y+601, 20):
            under = p[np.hypot(p[:, 0]-x, p[:, 1]-y) < 45, 2]
            ways = [(paths.far((x, y), a, b), (a[2]+b[2])/2) for a, b in lines]
            level = min((abs(under.mean()-z) for w, z in ways if w < 450), default=999) if len(under) else 999
            if len(under) and np.ptp(under) < 45 and level < 130 and (way := min(w for w, _z in ways)) >= WAY:
                spots.append((math.hypot(x-X, y-Y), x, y, under.min(), way))
    for size in SIZES:
        good = []
        for s in sorted(spots):
            free = room(p, fires, s[1], s[2], size, s[3])
            if free[0] >= GAP and free[1] >= -DEEP and free[2] >= FIRE:
                good.append((*s, *free))
        print(f"size {size}: {len(good)} spots")
        shown = []
        for g in good:
            if len(shown) < 4 and all(math.hypot(g[1]-q[1], g[2]-q[2]) > 90 for q in shown):
                shown.append(g)
        if good:
            shown.append(max(good, key=lambda g: min(g[5], 100)+min(g[4], 330)))
        for g in shown:
            print(f"  {g[1]:.0f} {g[2]:.0f} {g[3]:.0f}  moved {g[0]:.0f}, way {g[4]:.0f}, wall {g[5]:.0f}, rock {g[6]:.0f}, fire {g[7]:.0f}")
