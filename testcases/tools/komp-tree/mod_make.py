"""Writes the tables into the module, between --TABLES and --END of its main.lua: mod_make.py MAIN.lua SPOTS.txt [OUT.lua]

SPOTS.txt: one place a line, NAME X Y Z FACE SIZE GIFTS.lua. X Y Z the ground of the place, FACE the turn of the star, SIZE the part of the full 12 metres,
GIFTS.lua the table of gifts_make.py for that place, beside SPOTS.txt. OUT.lua leaves MAIN.lua as it is. The order is the one of krinik_tree.py in the private pack.
"""
import sys
from pathlib import Path

T = Path(__file__).resolve().parent
main, spots = Path(sys.argv[1]), Path(sys.argv[2])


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
    return done


rows = []
for line in spots.read_text("utf8").splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    name, x, y, z, face, size, gifts = line.split()
    text = (spots.parent/gifts).read_text("utf8").splitlines()
    assert f"for {x} {y}," in text[0], f"{name}: the presents belong to another place"
    boxes, chests = text.index("local BOXES = {"), text.index("local CHESTS = {")
    rows += [f"  -- {name}", f" {{X = {x}, Y = {y}, Z = {z}, FACE = {face}, SIZE = {size}, BOXES = {{"] + dense(text[boxes+1:text.index('}', boxes)]) + [" }, CHESTS = {"] + dense(text[chests+1:text.index('}', chests)]) + [" }},"]
head = ["-- The places, one of them for a year: the ground, the turn of the star towards those who come, the size against the full 12 metres, the presents and chests.",
        "-- A present is x, y, height, turn, width, depth, tall, paper, ribbon and the rise of the ground to x and to y. A chest is mesh, x, y, height, turn, scale and the rise.",
        "local SINK = 190      -- how deep the trunk stands in the ground", "local SOLID = true      -- the presents hold the hero, nothing on the branches does", "local SPOTS = {", *rows, "}"]
table = dense((T/"table.lua").read_text("utf8").splitlines())
s = main.read_text("utf8")
a, b = s.index("--TABLES\n"), s.index("--END\n")
out = Path(sys.argv[3]) if len(sys.argv) > 3 else main
out.write_text(s[:a]+"--TABLES\n"+"\n".join(head+table)+"\n"+s[b:], "utf8", newline="\n")
print(out.stat().st_size, "bytes")
