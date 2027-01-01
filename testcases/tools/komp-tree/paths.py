"""Path grid and placed things of the world of Bruma round one point, out of Oblivion.esm. paths.py X Y RADIUS, Unreal units, X Y as in the game.

Says how far the way of the citizens runs from a place for the tree: the nearest lines between two points of the grid.
"""
import math
import struct
import sys
import zlib
from pathlib import Path

ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
K = 1.42875
NAMED = (b"STAT", b"ACTI", b"WRLD", b"TREE", b"DOOR", b"LIGH", b"FURN", b"CONT")


def fields(data):
    i, big = 0, 0
    while i + 6 <= len(data):
        kind, n = data[i:i+4], struct.unpack_from("<H", data, i+4)[0]
        if kind == b"XXXX":
            big = struct.unpack_from("<I", data, i+6)[0]
            i += 6 + n
            continue
        n, big = big or n, 0
        yield kind, data[i+6:i+6+n]
        i += 6 + n


def load():
    """Names of the base things, references (number, base, place, world) and path grids (number, points, edges, world)."""
    b, names, refs, grids = ESM.read_bytes(), {}, [], []

    def walk(i, end, world):
        while i < end:
            kind, size, flags, number = struct.unpack_from("<4sIII", b, i)
            if kind == b"GRUP":
                walk(i+20, i+size, flags if number == 1 else world)
                i += size
                continue
            data = b[i+20:i+20+size]
            if flags & 0x40000:
                data = zlib.decompress(data[4:])
            if kind in NAMED:
                names[number] = dict(fields(data)).get(b"EDID", b"").rstrip(bytes(1)).decode("latin1")
            elif kind == b"REFR" and world:
                f = dict(fields(data))
                if b"DATA" in f:
                    refs.append((number, struct.unpack("<I", f[b"NAME"])[0], struct.unpack("<6f", f[b"DATA"]), world))
            elif kind == b"PGRD" and world:
                f = {}
                for k, v in fields(data):
                    f.setdefault(k, v)
                raw = f.get(b"PGRP", b"")
                points = [struct.unpack_from("<3fB", raw, p) for p in range(0, len(raw), 16)]
                edges, at = [], 0
                for a, p in enumerate(points):
                    for _ in range(p[3]):
                        e = struct.unpack_from("<h", f[b"PGRR"], at)[0]
                        at += 2
                        if e >= 0:
                            edges.append((a, e))
                grids.append((number, points, edges, world))
            i += size + 20
    walk(0, len(b), None)
    return names, refs, grids


def to_game(p):
    return p[0]*K, -p[1]*K, p[2]*K


def far(p, a, b):
    """Distance on the ground from p to the line a b."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = dx*dx + dy*dy
    t = 0 if not n else max(0, min(1, ((p[0]-a[0])*dx + (p[1]-a[1])*dy)/n))
    return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dy)


def bruma():
    names, refs, grids = load()
    worlds = {k for k, v in names.items() if v.lower().startswith("bruma") and "world" in v.lower()}
    lines = []
    for _number, points, edges, world in grids:
        if world in worlds:
            g = [to_game(p) for p in points]
            lines += [(g[a], g[e]) for a, e in edges]
    things = [(names.get(r[1], f"{r[1]:X}"), r[0], to_game(r[2])) for r in refs if r[3] in worlds]
    return {f"{k:X}": names[k] for k in worlds}, lines, things


if __name__ == "__main__":
    X, Y, R = map(float, sys.argv[1:4])
    worlds, lines, things = bruma()
    print(worlds, len(lines), "lines", len(things), "things")
    for d, a, b in sorted(((far((X, Y), a, b), a, b) for a, b in lines), key=lambda r: r[0])[:12]:
        print(f"way {d:5.0f} cm  from {a[0]:.0f} {a[1]:.0f} {a[2]:.0f} to {b[0]:.0f} {b[1]:.0f} {b[2]:.0f}")
    for d, n, k, p in sorted((math.hypot(p[0]-X, p[1]-Y), n, k, p) for n, k, p in things):
        if d < R:
            print(f"{d:5.0f}  {k:08X} {n}  {p[0]:.0f} {p[1]:.0f} {p[2]:.0f}")
