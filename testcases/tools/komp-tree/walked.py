"""Did anybody walk through the trunk or a present: walked.py MAIN.lua PLACE CELLS.txt   CELLS is the answer of walkers.lua «cells» for that place.

Lays the cells of 20 cm people stood in over the presents and chests of the module and prints a small map of 6 m: T the trunk, letters the things, + walked, * walked
and a thing. A present is a turned box on the ground, one on another box counts too. A citizen is 34 cm to each side, so a cell beside a box is a touch and no fault.
"""
import math
import re
import sys
from pathlib import Path

lua, place, said = Path(sys.argv[1]).read_text("utf8"), int(sys.argv[2]), Path(sys.argv[3]).read_text("utf8")
parts = re.split(r"^  -- \w+$", lua[:lua.index("-- Written by testcases/tools/komp-tree/dress_make.py")], flags=re.M)[1:]
spot = parts[place - 1]
boxes = [tuple(map(float, r.split(", "))) for r in re.findall(r"\{(-?\d+, -?\d+, [^{}\"]*)\}", spot.split("BOXES = {")[1].split("CHESTS")[0])]
gift = list(map(float, re.search(r"GIFT = \{([^}]*)\}", spot)[1].split(", ")))
things = [(b[0], b[1], b[3], b[4], b[5]) for b in boxes] + [(gift[0], gift[1], gift[3], 129 * gift[4], 64 * gift[4])]
cells = {tuple(map(int, c.split(","))) for c in re.findall(r"-?\d+,-?\d+", said)}


def inside(x, y, thing, more=0):
    bx, by, yaw, w, d = thing
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    u, v = (x - bx) * c + (y - by) * s, -(x - bx) * s + (y - by) * c
    return abs(u) <= w / 2 + more and abs(v) <= d / 2 + more


through = {(i, j) for i, j in cells if any(inside(i * 20 + 10, j * 20 + 10, t) for t in things)}
for j in range(-22, 23):
    row = ""
    for i in range(-22, 23):
        x, y = i * 20 + 10, j * 20 + 10
        thing = next((n for n, t in enumerate(things) if inside(x, y, t)), None)
        walked = (i, j) in cells
        row += "T" if math.hypot(x, y) < 25 else "*" if walked and thing is not None else "+" if walked else "G" if thing == len(things) - 1 else "b" if thing is not None else "."
    print(row)
near = min((math.hypot(i * 20 + 10, j * 20 + 10) for i, j in cells), default=999)
print(len(cells), "cells walked, nearest to the trunk", round(near), "cm,", len(through), "cells lie on a thing:", sorted(through)[:20])
