"""Moves the presents that lie too near to a way, the others stay as they are: gifts_move.py NAME OFF,OFF GROUND.txt UNDER.txt [ROOM cm] [CELLS.txt ...]

NAME a place of spots.txt, OFF the points of the grid its tree switches off. The ground, the evenness and the room to walls and benches are those of gifts_make.py,
its first half is run here, with ROOM in the place of its WAY. A present that stands on another one moves with it. The chest that opens never moves by itself.
CELLS.txt are answers of walkers.lua «cells» for that place: the game straightens a way between two points that see each other, so people walk where the grid has
no line. A present keeps BODY to every cell somebody has walked on, half a citizen and ten centimetres.
Writes the table of the place and the points into spots.txt. What finds no place is taken away and named.
"""
import math
import re
import sys
from pathlib import Path

import grid
import paths

HERE = Path(__file__).resolve().parent
name, off_said, ground_file, under_file = sys.argv[1:5]
ROOM = float(sys.argv[5]) if len(sys.argv) > 5 else 130
BODY = 44
CELLS = {tuple(map(int, c.split(","))) for f in sys.argv[6:] for c in re.findall(r"-?\d+,-?\d+", Path(f).read_text("utf8"))}
listing = HERE/"spots/spots.txt"
row = next(line.split() for line in listing.read_text("utf8").splitlines() if line.startswith(name + " "))
table = HERE/"spots"/row[6]
points, ways = grid.town()
off = {(0x30413, int(k)) for k in off_said.split(",")}
make = (HERE/"gifts_make.py").read_text("utf8")
make = make[:make.index("for name, yaw, scale, size in CHESTS:")].replace("WAY, STEEP, ROUGH, LEDGE, APART = 50,", f"WAY, STEEP, ROUGH, LEDGE, APART = {ROOM},")
sys.argv = ["gifts_make.py", row[1], row[2], row[3], row[4], ground_file, under_file, "-", " ".join(f"{points[p][0]},{points[p][1]}" for p in sorted(off))]
G = {"__file__": str(HERE/"gifts_make.py"), "__name__": "moving"}
exec(compile(make, "gifts_make.py", "exec"), G)
X, Y = float(row[1]), float(row[2])
SIZE = {"orderedchest": 52, "jewel": 36, "upper": 46}

text = table.read_text("utf8").splitlines()
things = []      # [line, x, y, radius, the line of the thing below it or None]
for n, line in enumerate(text):
    v = re.match(r'^  \{(?:"(\w+)", )?(.*)\},$', line)
    if not v:
        continue
    num = [float(k) for k in v[2].split(", ")]
    r = SIZE[v[1]] if v[1] else math.hypot(num[4], num[5])/2*.86
    below = next((t[0] for t in things if not v[1] and not t[5] and math.hypot(t[1]-num[0], t[2]-num[1]) < 22 and num[2] > t[6]+15), None)
    things.append([n, num[0], num[1], r, below, v[1], num[2]])


def room(x, y, r):
    """The room to the lines of the grid, and nothing where somebody has walked."""
    if any(math.hypot(i*20+10-x, j*20+10-y) < r+BODY for i, j in CELLS):
        return 0
    return min((paths.far((X+x, Y+y), points[a], points[b])-r for a in ways for b in ways[a] if a < b and a not in off and b not in off), default=999)


def place_for(r):
    """A free spot of gifts_make.py that nobody has walked on."""
    for _ in range(60):
        spot = G["free"](r)
        if not spot:
            return None
        if room(spot[0], spot[1], r) > 0:
            return spot
    return None


moved = gone = 0
for t in [t for t in things if t[4] is None]:
    n, x, y, r, _, kind, z = t
    if room(x, y, r) >= ROOM:
        continue
    G["taken"][:] = [(u[1], u[2], u[3], None) for u in things if u is not t and u[4] is None and text[u[0]]]
    spot = None if kind == "upper" else place_for(r)
    riders = [u for u in things if u[4] == n]
    if not spot:
        if kind == "upper":
            print("the chest that opens stands on a way, run gift_front.py")
            continue
        for u in (t, *riders):
            text[u[0]] = ""
            gone += 1
        continue
    nx, ny, low, east, south = spot
    for u in (t, *riders):
        head, num = re.match(r'^  \{((?:"\w+", )?)(.*)\},$', text[u[0]]).groups()
        v = num.split(", ")
        v[0], v[1], v[2] = f"{nx+u[1]-x:.0f}", f"{ny+u[2]-y:.0f}", f"{low-1+u[6]-z:.0f}"
        v[-2], v[-1] = f"{east:.2f}", f"{south:.2f}"
        text[u[0]] = "  {" + head + ", ".join(v) + "},"
        u[1], u[2] = nx+u[1]-x, ny+u[2]-y
    moved += 1
table.write_bytes(("\n".join(line for line in text if line)+"\n").encode("utf8"))
row[5] = off_said
listing.write_bytes(("\n".join(" ".join(row) if line.startswith(name + " ") else line for line in listing.read_text("utf8").splitlines())+"\n").encode("utf8"))
print(name, "moved", moved, "taken away", gone, "of", len(things))
