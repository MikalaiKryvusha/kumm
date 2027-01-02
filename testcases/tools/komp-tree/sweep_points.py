"""The points of a sweep: sweep_points.py MAIN.lua PLACE   a grid of 1 m inside 280 cm and the middle of every present and chest nearer than 300 cm. Prints X Y Z and the list."""
import math
import re
import sys
from pathlib import Path

s = Path(sys.argv[1]).read_text("utf8")
place = int(sys.argv[2])
site = s.split("{X = ")[place]
x, y, z = re.match(r"(-?[\d.]+), Y = (-?[\d.]+), Z = (-?[\d.]+)", site).groups()
boxes, chests = site.split("BOXES = {")[1].split("CHESTS = {")
points = [(a, b) for a in range(-200, 201, 100) for b in range(-200, 201, 100) if math.hypot(a, b) <= 280]
grid = len(points)
for row in re.findall(r"\{(-?[\d.]+), (-?[\d.]+), ", boxes) + re.findall(r'\{"\w+", (-?[\d.]+), (-?[\d.]+), ', chests.split("}}")[0]):
    p = tuple(map(float, row))
    if math.hypot(*p) < 300:
        points.append(p)
print(x, y, z, " ".join(f"{a:g},{b:g}" for a, b in points))
print(grid, "of the grid", len(points) - grid, "of presents", file=sys.stderr)
