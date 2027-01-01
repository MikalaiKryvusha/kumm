"""Writes the tables into the module, between --TABLES and --END of its main.lua: mod_make.py MAIN.lua X Y Z FACE "HEIGHTS"

X Y Z the ground of the place, FACE the turn of the star, HEIGHTS the last words of gifts.lua, one for every present and chest, a chest begins with c.
"""
import sys
from pathlib import Path

T = Path(__file__).resolve().parent
main, x, y, z, face, heights = Path(sys.argv[1]), *sys.argv[2:6], sys.argv[6].split()
box, chest = [h for h in heights if h[0] != "c"], [h[1:] for h in heights if h[0] == "c"]
rows, out, kind = (T/"gifts_table.lua").read_text("utf8").splitlines(), [], None
for row in rows:
    if row.startswith("local "):
        kind = box if "BOXES" in row else chest
    if row.startswith("  {"):      # the height comes behind x and y
        part = row.strip()[1:].split(", ")
        at = 2 if kind is box else 3
        row = "  {" + ", ".join([*part[:at], kind.pop(0), *part[at:]])
    out.append(row.replace("-- x, y, turn", "-- x, y, height, turn").replace("-- mesh, x, y, turn", "-- mesh, x, y, height, turn"))
assert not box and not chest, "more heights than presents"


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


table = dense((T/"table.lua").read_text("utf8").splitlines()) + dense(out)
s = main.read_text("utf8")
a, b = s.index("--TABLES\n"), s.index("--END\n")
head = ["-- The place: the ground, how deep the trunk stands in it, the turn of the star towards those who come.", f"local X, Y, Z, SINK, FACE = {x}, {y}, {z}, 190, {face}",
        "local SOLID = true      -- the presents hold the hero, nothing on the branches does"]
main.write_text(s[:a]+"--TABLES\n"+"\n".join(head+table)+"\n"+s[b:], "utf8", newline="\n")
print(main.stat().st_size, "bytes")
