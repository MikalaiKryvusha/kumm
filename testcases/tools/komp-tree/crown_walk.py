"""How deep people go into the lower branches: crown_walk.py MAIN.lua CELLS.txt ...   CELLS is the answer of walkers.lua «cells», as for walked.py.

walked.py asks for the trunk and the presents, this one for the crown above them. Prints the radius of the dressing by height and the walked cells by their distance
from the trunk. A citizen is 180 cm tall and 34 cm to each side, so whoever walks nearer than the radius of the lower dressing stands between the branches.
[TESTED: 2027-01-02 · the cells of d44 and d48 at the chapel · testcases/reports/2027-01-02_coord70.md]
"""
import math
from pathlib import Path
import re
import sys

lua = Path(sys.argv[1]).read_text("utf8")
size = float(re.search(r"SIZE = ([\d.]+)", lua)[1])
at = lua.index("local PLACES")
rows = [tuple(map(float, r.split(", "))) for r in re.findall(r"\{(\d+, -?\d+, -?\d+, \d+, -?\d+, \d+)\}", lua[at:lua.index("\nlocal ", at + 1)])]
for low, high in ((0, 100), (100, 200), (200, 300), (300, 400), (400, 600)):
    far = sorted(math.hypot(x, y) * size for _, x, y, z, *_ in rows if low <= z * size < high)
    if far:
        print(f"dressing {low} to {high} cm up: {len(far)} things, {far[0]:.0f} to {far[-1]:.0f} cm from the trunk")
for name in sys.argv[2:]:
    cells = {tuple(map(int, c.split(","))) for c in re.findall(r"-?\d+,-?\d+", Path(name).read_text("utf8"))}
    away = [math.hypot(i * 20 + 10, j * 20 + 10) for i, j in cells]
    print(Path(name).name, len(away), "cells,", ", ".join(f"{sum(x < r for x in away)} within {r}" for r in (100, 150, 200, 250, 300, 350)))
