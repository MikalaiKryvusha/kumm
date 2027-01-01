"""Writes the tables into the module, between --TABLES and --END of its main.lua: mod_make.py MAIN.lua SPOTS.txt [OUT.lua]

SPOTS.txt: one place a line, NAME X Y Z SIZE POINTS GIFTS.lua. X Y Z the ground of the place, SIZE the part of the full 12 metres, POINTS the points of the path
grid the tree switches off, grid.py, GIFTS.lua the table of gifts_make.py for that place, beside SPOTS.txt. OUT.lua leaves MAIN.lua as it is. krinik_tree.py of the
private pack reads the same table out of MAIN.lua: the chest «upper» becomes GIFT, the one that opens, its front to the gate. The star shows its flat side to the
gate at every place, KRINIK on 1 January 2027, 16:10.
"""
import math
import sys
from pathlib import Path

T = Path(__file__).resolve().parent
main, spots = Path(sys.argv[1]), Path(sys.argv[2])
GATE = 39852, -209596      # where the hero stands when he has come in by the main gate, XTEL of the door 3614 of Oblivion.esm


def dense(text):
    """Many short rows on one line, the file stays readable and half as long."""
    done, line = [], ""
    for row in text:
        if row.startswith("  {") and len(line)+len(row) < 200:
            line += (" " if line else "  ")+row.strip()
            continue
        if line:
            done.append(line)
            line = ""
        if row.startswith("  {"):
            line = "  "+row.strip()
        else:
            done.append(row)
    return done + [line] * bool(line)


rows = []
for line in spots.read_text("utf8").splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    name, x, y, z, size, points, gifts = line.split()
    to_gate = math.degrees(math.atan2(GATE[1]-float(y), GATE[0]-float(x)))
    text = (spots.parent/gifts).read_text("utf8").splitlines()
    assert f"for {x} {y}," in text[0], f"{name}: the presents belong to another place"
    boxes, chests = text.index("local BOXES = {"), text.index("local CHESTS = {")
    shut = text[chests+1:text.index('}', chests)]
    gift, = [row for row in shut if '"upper"' in row]
    gx, gy, gz, _turn, *rest = gift.strip(" {},").split(", ")[1:]
    # The lock of the chest is on its +Y side, so it stands a quarter turn behind the way to the gate.
    front = math.degrees(math.atan2(GATE[1]-float(y)-float(gy), GATE[0]-float(x)-float(gx)))-90
    rows += [f"  -- {name}", f" {{X = {x}, Y = {y}, Z = {z}, FACE = {round(to_gate) % 360}, SIZE = {size}, POINTS = {{{points}}}, GIFT = {{{', '.join([gx, gy, gz, str(round(front) % 360), *rest])}}}, BOXES = {{"]
    rows += dense(text[boxes+1:text.index('}', boxes)]) + [" }, CHESTS = {"] + dense([row for row in shut if row != gift]) + [" }},"]
head = ["-- The places, one of them for a year: the ground, the way the flat side of the star looks, to the main gate, the size against the full 12 metres,",
        "-- the points of the path grid that are off below the tree, the chest that opens, the presents and the chests that do not. POINTS and GIFT are for the plugin.",
        "-- A present is x, y, height, turn, width, depth, tall, paper, ribbon and the rise of the ground to x and to y. A chest is mesh, x, y, height, turn, scale and the rise, GIFT has no mesh.",
        "local SINK = 190      -- how deep the trunk stands in the ground", "local SOLID = true      -- the presents hold the hero, nothing on the branches does", "local SPOTS = {", *rows, "}"]
table = dense((T/"table.lua").read_text("utf8").splitlines())
s = main.read_text("utf8")
a, b = s.index("--TABLES\n"), s.index("--END\n")
out = Path(sys.argv[3]) if len(sys.argv) > 3 else main
out.write_text(s[:a]+"--TABLES\n"+"\n".join(head+table)+"\n"+s[b:], "utf8", newline="\n")
print(out.stat().st_size, "bytes")
