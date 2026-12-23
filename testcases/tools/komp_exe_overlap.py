"""Do two owners change the same place of the game file? Our native modules against each other and against OblivionPerfFix. Read only.

komp_exe_overlap.py <folder github/mods of a branch> [more source files with addresses]

Every address a source names counts, the read ones too, so a hit is a question and not yet a fault. OblivionPerfFix finds its places by patterns,
its own logs beside the game name them, exe+0x..., so a start of the game with the pack has to lie behind. Near means less than 0x40 bytes.
A module that finds its place by a pattern and writes no log is not seen here.
First use, for pack 0.4.5, result in plan 178 of OblivionRemastered, Risks: altars 0.2.0, soul gems 0.4.0, the 21 places of bug 280 and Performance Fix 2.0.2, one pair:
the block of the gems ends at 67C1871, the fee of the altars begins at 67C18A2, neighbours only; with 68E3BC5 put into a source of its own that pair is named.
"""
from itertools import combinations
from pathlib import Path
import re
import sys

WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
CODE, NEAR = range(0x1000, 0x7000000), 0x40


def named(text, pattern=r"0x([0-9a-fA-F]{6,8})\b"):
    return {n for n in (int(x, 16) for x in re.findall(pattern, text)) if n in CODE and n > 0x400000}


def main(mods, *more):
    owners = {}
    for file in [*sorted(Path(mods).glob("*/*.cpp")), *map(Path, more)]:
        found = named(file.read_text("utf8", "replace"))
        if found:
            owners.setdefault(file.parent.name if file.suffix == ".cpp" else file.name, set()).update(found)
    logs = sorted(WIN.glob("OblivionPerfFix*.log"))
    if not logs:
        raise SystemExit("no log of OblivionPerfFix, nothing judged")
    owners["OblivionPerfFix"] = set().union(*(named(f.read_text("utf8", "replace"), r"exe\+0x([0-9A-Fa-f]+)") for f in logs))
    for name, places in owners.items():
        print(f"{name}: {len(places)} places")
    red = 0
    for (a, one), (b, two) in combinations(owners.items(), 2):
        hits = sorted((x, y) for x in one for y in two if abs(x - y) < NEAR)
        red += bool(hits)
        if hits:
            print("LOOK", a, "and", b, ", ".join(f"{x:X}/{y:X}" for x, y in hits[:12]), f"({len(hits)})" if len(hits) > 12 else "")
    print("no two owners near each other" if not red else f"{red} pairs to look at")
    return bool(red)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
