"""Lays the ornaments over the branches and writes the table of the mod. dress_make.py IN.npy OUT.lua

Every place is a vertex of the spruce, so nothing floats. Neighbours are never of one kind where another is free.
Units: centimetres in the axes of the mesh. One row: kind, x, y, z, turn round the trunk in degrees.
"""
import math
import sys

import numpy as np

sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
v = np.load(sys.argv[1])
AXIS = np.array([-5.0, -3.0])
d = v[:, :2] - AXIS
r, a, z = np.hypot(d[:, 0], d[:, 1]), np.arctan2(d[:, 1], d[:, 0]), v[:, 2]


def turn(p, q):
    return np.abs((p-q+math.pi) % (2*math.pi)-math.pi)


outer, top = np.zeros(len(v), bool), np.zeros(len(v), bool)
for i in range(len(v)):
    if z[i] < 262 or r[i] < 22:
        continue
    if (np.linalg.norm(v-v[i], axis=1) < 60).sum() < 3:      # a lonely corner of the plain copy, no needles there
        continue
    near = (np.abs(z-z[i]) < 70) & (turn(a, a[i]) < .5)
    outer[i] = r[i] >= .58*r[near].max()
    close = np.linalg.norm(v[:, :2]-v[i, :2], axis=1) < 38
    top[i] = z[i] >= z[close & (np.abs(z-z[i]) < 60)].max() - 1e-3


def spread(idx, n, least, taken=()):
    pts, dist, out = v[idx], np.full(len(idx), 1e9), []
    for t in taken:
        dist = np.minimum(dist, np.linalg.norm(pts-v[t], axis=1))
    while len(out) < n:
        k = int(np.argmax(dist)) if (dist < 1e8).any() else int(np.argmax(z[idx]))
        if (out or len(taken)) and dist[k] < least:
            break
        out.append(int(idx[k]))
        dist = np.minimum(dist, np.linalg.norm(pts-pts[k], axis=1))
    return out


# The kinds and how many of a hundred hanging places each takes. The order is the order of KINDS in the mod.
SHARE = {"sigil": 24, "glyph_orange": 6, "glyph_red": 6, "glyph_green": 6, "glyph_blue": 6, "soul": 10, "black": 10, "varla": 9, "welkynd": 9, "ghost": 5, "great": 3, "diamond": 3}
candles = spread(np.flatnonzero(outer & top), 66, 30)
places = spread(np.flatnonzero(outer), 95, 25, candles)
names = list(SHARE)
left = {k: s*len(places)/sum(SHARE.values()) for k, s in SHARE.items()}
given = {}
for i in sorted(places, key=lambda q: (q*7919) % 1009):      # a fixed mixed order, so no kind gathers at one height
    def worth(k):
        same = [np.linalg.norm(v[i]-v[j]) for j, n in given.items() if n.split("_")[0] == k.split("_")[0]]
        return (left[k] > 0, min([*same, 260])*(.3+left[k]))
    k = max(names, key=worth)
    given[i], left[k] = k, left[k]-1

# The garland: a line down the cone, its radius is that of the branches at this height and side, smoothed.
garland, turns, count = [], 7.5, 250
for n in range(count):
    t = n/(count-1)
    h = 1175-(1175-285)*t**.82
    w = turns*2*math.pi*t**.9
    near = (np.abs(z-h) < 75) & (turn(a, (w+math.pi) % (2*math.pi)-math.pi) < .55) & (z > 170)
    wide = r[near].max() if near.sum() > 2 else 0
    garland.append([w, h, wide])
g = np.array(garland)
for _ in range(3):
    line = np.interp(g[:, 1][::-1], [200, 450, 800, 1180], [265, 270, 185, 30])[::-1]
    g[:, 2] = np.where(g[:, 2] < 25, line, g[:, 2])
    g[:, 2] = np.convolve(np.pad(g[:, 2], 4, "edge"), np.ones(9)/9, "valid")
sag = 6*np.abs(np.sin(np.arange(count)*math.pi/8))
rows = ["local PLACES = {"]
for i, k in sorted(given.items(), key=lambda q: -z[q[0]]):
    rows.append(f"  {{{names.index(k)+1}, {v[i,0]:.0f}, {v[i,1]:.0f}, {v[i,2]:.0f}, {math.degrees(a[i]):.0f}}},")
rows += ["}", "local CANDLES = {"]
for i in sorted(candles, key=lambda q: -z[q]):
    rows.append(f"  {{{v[i,0]:.0f}, {v[i,1]:.0f}, {v[i,2]:.0f}}},")
rows += ["}", "local GARLAND = {"]
for (w, h, wide), s in zip(g, sag):
    rows.append(f"  {{{AXIS[0]+wide*.93*math.cos(w):.0f}, {AXIS[1]+wide*.93*math.sin(w):.0f}, {h-s:.0f}}},")
rows.append("}")
open(sys.argv[2], "w", encoding="utf8", newline="\n").write("\n".join(rows)+"\n")
have = {k: list(given.values()).count(k) for k in names}
print("outer", outer.sum(), "candles", len(candles), "hanging", len(places), have, "garland", count)
