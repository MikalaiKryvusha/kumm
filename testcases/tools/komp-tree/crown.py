"""The places where a candle stands in the middle of a real branch: crown.py FOLDER EYE_Z FOV FOOT_Z SIZE OUT.npy

KRINIK on 1 January 2027: 14:57, no candle hangs in the air, its foot is hidden in the needles. 15:11, a branch touched at its side is no success, the candle
stands in the middle of the branch. FOLDER holds the depth pictures of depth.lua over the bare tree, each named by the height above which everything was left
out. FOOT_Z is the height the origin of the tree stands at, SIZE its size.

Where a branch ends, the picture falls by more than EDGE or there is no needle at all. So every square centimetre has a distance to the edge of its branch, and
the middle of a branch is where this distance is the largest around. A seat is such a middle, INNER from every edge at least, near the end of a branch, with
nothing above it up to the flame. Round the candle lie eight sides, and the lowest of them decides: the foot goes
SUNK below the middle needle of that side, so the needles close it wherever one looks from. KRINIK at 15:26, candle 30, had them on one side alone.
OUT.npy: x, y, height of the foot, distance to the edge of the branch, in the axes of the tree.
"""
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import subprocess
import sys

import numpy as np

SEAT, SUNK, FREE, STEP = 9, 5, 42, 50      # the round, how deep, the room up to the flame, the distance of two pictures
EDGE, INNER, SHOWN, THICK = 13, 13, 13, .74            # a step that ends a branch, the least half width of one, so much of the 30 cm of a candle stands out, the part of the round with needles of its own
SHAPE = ([240, 300, 400, 500, 600, 730, 780, 830, 900, 976, 1025, 1074, 1123, 1172, 1221], [270, 300, 318, 322, 312, 288, 272, 245, 205, 170, 152, 118, 86, 60, 40])      # dress_make.py
HALF = 360


def heights(file, top, fov, foot, size):
    """The highest needle over every square centimetre, h[row x, column y]. Minus infinity is no needle."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(file), "-f", "rawvideo", "-pix_fmt", "gbrapf16le", "-"], capture_output=True, check=True).stdout
    side = int(math.sqrt(len(raw)//8))
    depth = np.frombuffer(raw, "<f2").reshape(4, side, side)[2].astype("f4")
    k = math.tan(math.radians(fov/2))*2/side
    row, col = np.mgrid[0:side, 0:side]
    x, y, z = -(row-(side-1)/2)*k*depth/size, (col-(side-1)/2)*k*depth/size, (top-depth-foot)/size
    h = np.full((2*HALF, 2*HALF), -np.inf, "f4")
    use = (np.abs(x) < HALF-1) & (np.abs(y) < HALF-1) & (np.hypot(x, y) < np.interp(z, *SHAPE)*1.12) & (z > 236)      # the lowest branches begin at 240, below them lies the ground
    np.maximum.at(h, ((x[use]+HALF).astype(int), (y[use]+HALF).astype(int)), z[use])
    return h


def around(a, r):
    """The array moved by every step inside a square of half r, as one stack."""
    return np.stack([np.roll(a, (i, j), (0, 1)) for i in range(-r, r+1) for j in range(-r, r+1)])


def cover(h):
    """The branches without the small gaps between their needles: every point takes the middle needle of its square when half of the square has needles."""
    near = around(h, 2)
    have = np.isfinite(near).sum(0)
    near.sort(axis=0)      # no needle is minus infinity, so the needles lie at the end
    at = np.clip(25-have+have//2, 0, 24)
    return np.where(have >= 13, np.take_along_axis(near, at[None], 0)[0], np.nan)


def inward(edge):
    """Centimetres to the nearest edge, by straight and slanting steps, up to 40."""
    d = np.where(edge, 0., 99.).astype("f4")
    for _ in range(40):
        best = d
        for i, j, n in ((0, 1, 1), (0, -1, 1), (1, 0, 1), (-1, 0, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
            best = np.minimum(best, np.roll(d, (i, j), (0, 1))+n)
        if (best == d).all():
            break
        d = best
    return d


def seats(h, cut):
    c = cover(h)
    near = around(np.where(np.isfinite(c), c, -999), 2)
    d = inward(~np.isfinite(c) | (near.max(0)-near.min(0) > EDGE))
    top = np.max(np.stack([np.roll(d, (i, j), (0, 1)) for i in range(-8, 9, 2) for j in range(-8, 9, 2)]), axis=0)
    px, py = np.nonzero((d >= INNER) & (d >= top-.5))
    inside = np.hypot(px-HALF, py-HALF) < HALF-30
    px, py = px[inside], py[inside]
    if not len(px):
        return np.zeros((0, 4))
    step = np.arange(-SEAT, SEAT+1)
    gu, gv = np.meshgrid(step, step)
    u, v = gu[np.hypot(gu, gv) <= SEAT], gv[np.hypot(gu, gv) <= SEAT]
    most = np.nanpercentile(c[px[:, None]+u, py[:, None]+v], 95, axis=1)
    sides = []
    for side in range(8):
        turn, far = (q.ravel() for q in np.meshgrid(np.radians(side*45+np.array([-15, -5, 5, 15])), (8, 10, 12)))
        part = h[px[:, None]+np.rint(far*np.cos(turn)).astype(int), py[:, None]+np.rint(far*np.sin(turn)).astype(int)]
        sides.append(np.sort(part, axis=1)[:, part.shape[1]//2-1])      # a gap is minus infinity and counts as open
    lowest = np.min(sides, axis=0)
    x, y, foot = px-HALF, py-HALF, np.where(np.isfinite(lowest), lowest, 0)-SUNK
    r, reach = np.hypot(x, y), np.interp(foot, *SHAPE)
    thick = np.isfinite(h[px[:, None]+u, py[:, None]+v]).mean(1)
    good = (thick > THICK) & (most < foot+30-SHOWN) & (foot > 255) & (foot < 1150) & (foot <= cut-FREE) & (foot > cut-FREE-STEP) & (r > .66*reach) & (r < 1.0*reach)
    return np.column_stack([x, y, foot, d[px, py]])[good]


def picture(job):
    file, given = job
    return seats(heights(file, *given), (float(file.stem)-given[2])/given[3])


if __name__ == "__main__":
    folder, given, out = Path(sys.argv[1]), list(map(float, sys.argv[2:6])), sys.argv[6]
    with ProcessPoolExecutor(6) as pool:
        every = np.vstack(list(pool.map(picture, [(f, given) for f in sorted(folder.glob("*.exr"))])))
    np.save(out, every.astype("f4"))
    print(len(every), "seats by height", np.histogram(every[:, 2], range(250, 1251, 100))[0].tolist(), "half width of the branch, least, middle, largest", np.percentile(every[:, 3], [0, 50, 100]).round(1).tolist())
