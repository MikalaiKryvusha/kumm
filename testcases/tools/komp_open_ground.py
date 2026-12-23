"""Open ground for a test: straight lines in Tamriel where one person sees another over a long distance. Reads Oblivion.esm, changes nothing.

    komp_open_ground.py [<length in units of the game> [<how many>]]        4000 and 12 without arguments

A line passes when the land under it is dry and even but not dead flat (such plates carry the walled towns), an eye 100 units above it sees another eye at the other end with 30 units to spare,
nothing that has a body stands within 220 units of it, no person or creature of the plugin within 2500, but one within 10000: where nobody
lives the map has ended. Above 2600 lie the plates of the Imperial City and the plateaus behind the southern border.
Printed: the cell for `cow Tamriel x y`, both ends in units of the game and in centimetres of Unreal (times 1.42875, y turned), the slope,
the nearest body. Grass is not in the data, it grows from the ground texture. Other plugins and the new meshes of the remaster are not read,
so the place has to be looked at once. [NOT-TESTED] in the game
"""
import math
from pathlib import Path
import struct
import sys
import zlib

import numpy as np

ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
TAMRIEL, CELL, STEP, SCALE = 0x3C, 4096, 128, 1.42875
BODIES, ALIVE = (b"REFR",), (b"ACHR", b"ACRE")


def fields(body):
    at, long = 0, None
    while at + 6 <= len(body):
        tag, n = struct.unpack_from("<4sH", body, at)
        at += 6
        if tag == b"XXXX":
            long = struct.unpack_from("<I", body, at)[0]
            at += n
            continue
        n, long = long or n, None
        yield tag, body[at:at + n]
        at += n


def walk(raw, at, end, world, out):
    """Records of the wanted worldspace. The land of a cell lies in the groups after its CELL record, so the last cell is remembered."""
    while at < end:
        tag, size = struct.unpack_from("<4sI", raw, at)
        if tag == b"GRUP":
            label, kind = struct.unpack_from("<4sI", raw, at + 8)
            inside = world
            if kind == 0 and label == b"LVLC":
                lists(raw, at + 20, at + size, out["lists"])
            if kind == 0 and label != b"WRLD":
                at += size
                continue
            if kind == 1:
                inside = struct.unpack("<I", label)[0]
                if inside != TAMRIEL:
                    at += size
                    continue
            walk(raw, at + 20, at + size, inside, out)
            at += size
            continue
        flags = struct.unpack_from("<I", raw, at + 8)[0]
        if world == TAMRIEL and tag in (b"CELL", b"LAND", *BODIES, *ALIVE):
            body = raw[at + 20:at + 20 + size]
            row = dict(fields(zlib.decompress(body[4:]) if flags & 0x40000 else body))
            if tag == b"CELL":
                out["cell"] = struct.unpack("<ii", row[b"XCLC"][:8]) if b"XCLC" in row else None
            elif tag == b"LAND":
                if out["cell"] and b"VHGT" in row:
                    out["land"][out["cell"]] = heights(row[b"VHGT"])
            elif b"DATA" in row:
                x, y, z = struct.unpack_from("<3f", row[b"DATA"])
                base = struct.unpack("<I", row[b"NAME"])[0]
                # A creature by the hero's level is placed as a plain thing whose base is a list. The lists come before the worlds in the file.
                out["alive" if tag in ALIVE or base in out["lists"] else "bodies"].append((x, y, z, base))
        at += 20 + size


def lists(raw, at, end, out):
    while at < end:
        size, _, form = struct.unpack_from("<3I", raw, at + 4)
        out.add(form)
        at += 20 + size


def heights(data):
    """33 x 33 points, each the difference to its left neighbour, the first column to the row below. One unit is eight of the game."""
    base = struct.unpack_from("<f", data)[0]
    d = np.frombuffer(data, np.int8, 33 * 33, 4).reshape(33, 33).astype(float)
    first = base + np.cumsum(d[:, 0])
    rest = np.cumsum(np.hstack([np.zeros((33, 1)), d[:, 1:]]), axis=1)
    return (first[:, None] + rest) * 8


def main(length=4000, many=12):
    raw = ESM.read_bytes()
    out = {"cell": None, "land": {}, "bodies": [], "alive": [], "lists": set()}
    head = struct.unpack_from("<I", raw, 4)[0]
    walk(raw, 20 + head, len(raw), None, out)
    # The land goes on far behind the border of the map, nobody can stand there.
    land = {c: h for c, h in out["land"].items() if -45 <= c[0] <= 45 and -40 <= c[1] <= 38}
    print(len(land), "cells with land,", len(out["bodies"]), "things,", len(out["alive"]), "people and creatures", flush=True)
    x0, y0 = min(c[0] for c in land), min(c[1] for c in land)
    x1, y1 = max(c[0] for c in land), max(c[1] for c in land)
    ground = np.full(((y1 - y0 + 1) * 32 + 1, (x1 - x0 + 1) * 32 + 1), np.nan)
    for (x, y), h in land.items():
        ground[(y - y0) * 32:(y - y0) * 32 + 33, (x - x0) * 32:(x - x0) * 32 + 33] = h

    def near(points, radius):
        """How far the nearest of these points is from each point of the ground, counted up to the radius."""
        far = np.full(ground.shape, float(radius))
        r = int(radius // STEP) + 1
        for px, py, *_ in points:
            col, row = (px - x0 * CELL) / STEP, (py - y0 * CELL) / STEP
            a, b = max(0, int(row) - r), min(far.shape[0], int(row) + r + 2)
            c, d = max(0, int(col) - r), min(far.shape[1], int(col) + r + 2)
            if a < b and c < d:
                rows, cols = np.mgrid[a:b, c:d]
                far[a:b, c:d] = np.minimum(far[a:b, c:d], np.hypot(rows - row, cols - col) * STEP)
        return far

    body, life = near(out["bodies"], 700), near(out["alive"], 12000)
    n = int(length // STEP)
    found = []
    for turn in range(0, 180, 30):
        dx, dy = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        k = np.arange(n + 1)
        rows, cols = np.rint(k * dy).astype(int), np.rint(k * dx).astype(int)
        height, width = ground.shape
        r0 = np.arange(max(0, -rows.min()), height - max(0, rows.max()), 6)
        c0 = np.arange(max(0, -cols.min()), width - max(0, cols.max()), 6)
        R, C = np.meshgrid(r0, c0, indexing="ij")
        line = ground[R[..., None] + rows, C[..., None] + cols]
        ok = np.isfinite(line).all(-1) & (line.min(-1) > 60)
        eye = line[..., :1] + 100 + (line[..., -1:] - line[..., :1]) * k / n
        spare = (eye - line).min(-1)
        steep = np.abs(np.diff(line, axis=-1)).max(-1) / STEP
        free = body[R[..., None] + rows, C[..., None] + cols].min(-1)
        lonely = life[R[..., None] + rows, C[..., None] + cols].min(-1)
        ok &= (spare > 30) & (steep > 0) & (steep < .25) & (free > 220) & (lonely >= 2500) & (lonely < 10000) & (line.max(-1) < 2600)
        for i, j in np.argwhere(ok):
            a = ((x0 * 32 + C[i, j]) * STEP, (y0 * 32 + R[i, j]) * STEP, line[i, j, 0])
            b = (a[0] + cols[-1] * STEP, a[1] + rows[-1] * STEP, line[i, j, -1])
            found.append((free[i, j] - 400 * steep[i, j], a, b, free[i, j], steep[i, j], lonely[i, j], turn))
    found.sort(key=lambda f: -f[0])
    print(len(found), "lines of", length)
    shown = []
    for _, a, b, free, steep, lonely, turn in found:
        if any(math.dist(a[:2], s[:2]) < 6000 for s in shown):
            continue
        shown.append(a)
        unreal = [tuple(round(v * SCALE) for v in (p[0], -p[1], p[2])) for p in (a, b)]
        print(f"cow Tamriel {int(a[0] // CELL)} {int(a[1] // CELL)} · from {tuple(map(int, a))} to {tuple(map(int, b))} · unreal {unreal[0]} {unreal[1]}"
              f" · steepest {steep:.2f} · nearest body {free:.0f} · nearest life {lonely:.0f}")
        if len(shown) >= many:
            break


if __name__ == "__main__":
    main(*map(int, sys.argv[1:]))
