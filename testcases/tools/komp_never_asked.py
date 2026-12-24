"""Which archives of a pack carry assets the game does not have? Such an asset is new, or it lies in the wrong folder and nobody ever asks for it, KUMM bug 293.

  komp_never_asked.py <folder with .utoc files or an installed ~mods> [<archive name part>]

One line for each archive with such assets: how many of how many, and whether a neighbour with the same file name stands in the game, that is the sign of a wrong
folder. LOOK says that a folder of the game was meant, bug 293, or that the game has exactly one asset of this name and it lies elsewhere, bug 294. With a part of a name all of its assets are listed. The number of an asset is a hash of its path, so nothing has to be opened. Reads only, half a minute.
"""
from collections import defaultdict
from pathlib import Path
import subprocess
import sys

RETOC = "D:/work/ai_sandbox/_tools/retoc-5.8/retoc.exe"
# Looked at by hand: an asset of a folder of its own that the archive itself asks for.
KNOWN = {"vanillagauntletsleevefix/mankar/bp_bdp_magearch_robe.uasset": "the four robes of Mankar in the same archive name it, 24 December 2026"}
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/OblivionRemastered-Windows.utoc")


def assets(utoc):
    """{number of the package: its path or ''}. A line of retoc: archive, chunk, kind, path."""
    done = subprocess.run([RETOC, "list", "--path", str(utoc)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = {}
    for line in done.stdout.splitlines():
        cells = line.split()
        at = next((i for i, c in enumerate(cells) if len(c) == 24 and all(x in "0123456789abcdef" for x in c)), None)
        if at is not None and cells[at + 1] == "ExportBundleData":
            path = line.split(cells[at + 1], 1)[1].strip()
            out[cells[at][:16]] = "" if path == "-" else path.split("Content/")[-1].lstrip("./")
    return out


def main(folder, only=""):
    game = assets(GAME)
    names = defaultdict(list)
    for path in game.values():
        names[path.rsplit("/", 1)[-1].lower()].append(path)
    print(len(game), "assets of the game")
    wrong = 0
    for utoc in sorted(Path(folder).rglob("*.utoc"), key=lambda p: p.name.lower()):
        mine = assets(utoc)
        new = {k: p for k, p in mine.items() if k not in game}
        if not new or only.lower() not in utoc.name.lower():
            continue
        twins = {p: names[p.rsplit("/", 1)[-1].lower()] for p in new.values() if p and names.get(p.rsplit("/", 1)[-1].lower())}
        share = len(twins) / len(new)
        # a folder that shares the end of its path with one of the game, two steps at least, was meant to be that one
        meant = [p for p, t in twins.items() if any(x.lower().split("/")[-3:] == p.lower().split("/")[-3:] for x in t)]
        meant += [p for p, t in twins.items() if len(t) == 1 and p not in meant and p.lower() not in KNOWN]
        wrong += bool(meant)
        print(f"{'LOOK' if meant else 'new '} {utoc.stem}: {len(new)} of {len(mine)} are not in the game, {len(twins)} have a namesake there, {len(meant)} are meant to be one of the game"
              + (f", for example {meant[0]}  <->  {twins[meant[0]][0]}" if meant else f", for example {next(iter(new.values())) or 'without a path'}"))
        if only:
            for p in sorted(new.values()):
                print("   ", p, "<->", (twins.get(p) or ["-"])[0])
    return wrong


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    raise SystemExit(bool(main(*sys.argv[1:])))
