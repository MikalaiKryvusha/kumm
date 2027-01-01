"""Which points of the path grid a tree switches off, and whether everybody still gets everywhere: grid.py X Y [NEAR cm]   Unreal units.

A point inside NEAR of the trunk goes, 330 by default, and both ends of every line that passes the trunk closer than NEAR stay only when the line
still has room of TOUCH beside the presents. Prints the points by grid and index as PGRL wants them, the longest detour between two points that were
neighbours of a lost one, and every point that would be cut off. The joints between two cells come from PGRI.
"""
import heapq
import math
import struct
import sys

import paths
import pgrl

K = paths.K


def town(world=0x1C318):
    """Points {(grid, index): (x, y, z)} and neighbours {(grid, index): {(grid, index): cm}} of one world."""
    raw = [(number, cell, dict_first(f)) for kind, number, cell, w, f in pgrl.records(paths.ESM.read_bytes(), (b"PGRD",)) if w == world]
    points, ways, where = {}, {}, {}
    for number, cell, f in raw:
        data = f.get(b"PGRP", b"")
        for i in range(len(data)//16):
            x, y, z = struct.unpack_from("<3f", data, i*16)
            points[number, i] = (x*K, -y*K, z*K)
            where[round(x), round(y), round(z)] = (number, i)
            ways[number, i] = {}
    for number, cell, f in raw:
        data, at = f.get(b"PGRP", b""), 0
        for i in range(len(data)//16):
            for _ in range(data[i*16+12]):
                e = struct.unpack_from("<h", f[b"PGRR"], at)[0]
                at += 2
                if e >= 0:
                    join(points, ways, (number, i), (number, e))
        inter = f.get(b"PGRI", b"")
        for p in range(0, len(inter), 16):
            i, _pad, x, y, z = struct.unpack_from("<HHfff", inter, p)
            other = where.get((round(x), round(y), round(z)))
            if other:
                join(points, ways, (number, i), other)
    return points, ways


def dict_first(f):
    out = {}
    for k, v in f:
        out.setdefault(k, v)
    return out


def join(points, ways, a, b):
    if a != b:
        ways[a][b] = ways[b][a] = math.dist(points[a], points[b])


def reach(ways, start, off):
    """Shortest ways from one point over everything that stays."""
    far, heap = {start: 0.0}, [(0.0, start)]
    while heap:
        d, a = heapq.heappop(heap)
        if d > far[a]:
            continue
        for b, n in ways[a].items():
            if b not in off and d+n < far.get(b, math.inf):
                far[b] = d+n
                heapq.heappush(heap, (d+n, b))
    return far


def lost(points, ways, x, y, near):
    """The points inside the circle, and one end of every line through it that does not begin or end inside."""
    off = {p for p, q in points.items() if math.hypot(q[0]-x, q[1]-y) < near}
    through = [(a, b) for a in ways for b in ways[a] if a < b and a not in off and b not in off and paths.far((x, y), points[a], points[b]) < near]
    return off, through


if __name__ == "__main__":
    X, Y = float(sys.argv[1]), float(sys.argv[2])
    near = float(sys.argv[3]) if len(sys.argv) > 3 else 330
    points, ways = town()
    off, through = lost(points, ways, X, Y, near)
    print(len(points), "points, joined", sum(map(len, ways.values()))//2, "| inside", len(off))
    for p in sorted(off, key=lambda p: math.hypot(points[p][0]-X, points[p][1]-Y)):
        q = points[p]
        print(f"  {p[0]:X} {p[1]}  {q[0]:.0f} {q[1]:.0f} {q[2]:.0f}  {math.hypot(q[0]-X, q[1]-Y):.0f} cm, neighbours {len(ways[p])}")
    print("lines through it between two points outside:", *(f"{a[0]:X}:{a[1]}-{b[0]:X}:{b[1]} at {paths.far((X, Y), points[a], points[b]):.0f} cm" for a, b in through), sep="\n  ")
    edge = {b for a in off for b in ways[a]}-off
    start = max(points, key=lambda p: len(ways[p]) if p not in off and p not in edge else 0)
    before, after = reach(ways, start, set()), reach(ways, start, off)
    print("cut off:", [f"{p[0]:X}:{p[1]}" for p in before if p not in after and p not in off] or "nobody")
    worst = (0, 0, 0)
    for a in edge:
        old, new = reach(ways, a, set()), reach(ways, a, off)
        worst = max([worst]+[(new.get(b, math.inf)-old[b], old[b], new.get(b, math.inf)) for b in edge if b in old])
    print(f"longest detour {worst[0]:.0f} cm, {worst[1]:.0f} before, {worst[2]:.0f} then")
