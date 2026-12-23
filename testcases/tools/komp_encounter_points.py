"""Where the game itself fills Tamriel with animals: points of leveled lists, cell by cell. Reads Oblivion.esm, changes nothing.

    komp_encounter_points.py <level of the hero> [<cell x> <cell y> <radius>]

A point counts when every creature its list can give at that level has no script, is not essential and is no horse: wolves, bears, goblins,
skeletons, rats. Printed per cell: how many such points, how many others, the species. The cell goes behind `cow Tamriel x y`. Only the list of
the point itself is followed, the chance of «nothing» of a list is shown as «or none». [NOT-TESTED] against a populated cell
"""
import collections
from pathlib import Path
import struct
import sys

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import komp_item_ties as ties  # noqa: E402
from komp_open_ground import CELL, ESM, TAMRIEL, fields, walk  # noqa: E402


def leaves(lists, animals, form, level, depth=0):
    """Every species a list can give at this level, None for what is not a plain animal."""
    if form in animals:
        return {animals[form]}
    if form not in lists or depth > 8:
        return {None}
    none, below, rows = lists[form]
    open_ = [r for r in rows if r[0] <= level]
    if not open_:
        return set()
    top = max(r[0] for r in open_)
    out = {"or none"} if none else set()
    for minimum, child in open_:
        if below or minimum == top:
            out |= leaves(lists, animals, child, level, depth + 1)
    return out


def main(level, *around):
    raw = ESM.read_bytes()
    start = 20 + struct.unpack_from("<I", raw, 4)[0]
    lists, animals = {}, {}
    for tag, _, form, row in ties.records(raw, start, len(raw), (b"LVLC", b"CREA")):
        data = dict(row)
        if tag == b"LVLC":
            flags = data.get(b"LVLF", b"\0")[0]
            lists[form] = (data.get(b"LVLD", b"\0")[0] & 0x7f, bool(flags & 1),
                           [struct.unpack_from("<h2xI", v) for t, v in row if t == b"LVLO"])
        else:
            essential = struct.unpack_from("<I", data[b"ACBS"])[0] & 2
            if b"SCRI" not in data and not essential and data[b"DATA"][0] != 4:
                animals[form] = ties.text(row)
    out = {"cell": None, "land": {}, "bodies": [], "alive": [], "lists": set()}
    walk(raw, start, len(raw), None, out)
    cells = collections.defaultdict(lambda: [0, 0, collections.Counter()])
    for x, y, _, base in out["alive"]:
        if base not in lists:
            continue
        cell = cells[int(x // CELL), int(y // CELL)]
        found = leaves(lists, animals, base, level)
        if found and None not in found:
            cell[0] += 1
            cell[2].update(found)
        else:
            cell[1] += 1
    rows = sorted(cells.items(), key=lambda c: (-c[1][0] + c[1][1], c[0]))
    if around:
        x, y, r = around
        rows = [c for c in rows if abs(c[0][0] - x) <= r and abs(c[0][1] - y) <= r]
    print(sum(c[1][0] for c in cells.items()), "points of plain animals at level", level, "in", len(cells), "cells of Tamriel", f"({TAMRIEL:08X})")
    for (x, y), (good, other, species) in rows[:25]:
        if good:
            print(f"cow Tamriel {x} {y} · plain {good} · others {other} ·", ", ".join(sorted(species)))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 5):
        raise SystemExit(__doc__)
    assert fields
    main(*map(int, sys.argv[1:]))
