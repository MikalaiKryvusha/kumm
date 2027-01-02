"""The hero goes through real doors and it is read where he stands behind each: door_walk.py RUN LIST [SECONDS]

LIST has one door a line: CELL PLUGIN:DOOR X Y Z [KEY] [| how high he has to stand]   CELL is the room for `coc`, X Y Z the place of the door in it, KEY a thing
PLUGIN:NUMBER he gets first, the height is the one of the marker behind the door in units of the game, komp_arrivals.py prints it.
For every door: travel into the room, stand before the door, look at it, walk up to it when it is too far, press by the words the game shows, read place, height and
water. One line in .work/SEAT/doors_RUN.tsv, a door that stands there is left out. SEAT as for step.sh. Two travels a door, 100 s.
[TESTED: 2027-01-02 · d63, doors of five mods · testcases/reports/2027-01-02_coord75.md#doors]
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
os.chdir(ROOT)
SEAT, RUN, STEP = os.environ["SEAT"], sys.argv[1], "testcases/tools/komp-scene/trial/step.sh"
OUT, PLAYS, UNIT = Path(f".work/{SEAT}"), Path(f".work/{SEAT}/plays"), 1.42875


def step(*words):
    return subprocess.run(["bash", STEP, RUN, *words], capture_output=True, text=True, encoding="utf8", errors="replace").stdout


def play(name, *lines):
    """(passed, last screen, text) of a play of these lines."""
    file = PLAYS / (name + ".play")
    file.write_text("\n".join(lines) + "\n", "utf8")
    said = step("p", file.as_posix())
    log = max(Path(f".work/plays/{RUN}").glob(name + "_[0-9]*.jsonl"), key=os.path.getmtime)
    seen = [json.loads(line)["screen"] for line in log.open(encoding="utf8") if '"screen"' in line]
    return "STOP" not in said and " exit 0" in said, seen[-1] if seen else {}, said


def before(door, place):
    """The screen with the door in the middle, or None. First as play.py does it, then by its place and a few steps."""
    passed, seen, _ = play("DNEAR", "near " + door, "window world")
    for walk in ("", "0.4", "0.5", "0.6"):
        focus = seen.get("focus") or {}
        if focus.get("ref", "")[2:] == door.split(":")[1].zfill(6).upper() and focus.get("words"):
            return seen
        if walk:
            play("DWALK", "walk " + walk)
        step("l", "testcases/tools/komp-scene/trial/look_at.lua", "{:.0f} {:.0f} {:.0f}".format(*place[:2], place[2] + 55))
        time.sleep(1)
        _, seen, _ = play("DLOOK", "window world")
    return None


def main():
    listing, limit, begin = sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1700, time.time()
    out = OUT / f"doors_{RUN}.tsv"
    done = {r.split("\t")[0] for r in out.read_text("utf8").splitlines()} if out.exists() else set()
    for line in Path(listing).read_text("utf8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        words, _, height = line.partition("|")
        cell, door, x, y, z, *key = words.split()
        if door in done or time.time() - begin > limit:
            continue
        row = [door, cell]
        passed, _, said = play("DGO", *[f"cmd player.additem {{{k}}} 1" for k in key], f"go coc {cell}")
        seen = before(door, (float(x), float(y), float(z))) if passed else None
        if not seen:
            row += ["not reached", said.strip().splitlines()[-2][:150] if not passed else ""]
        else:
            # The words of the prompt come in no fixed order, the title begins with the label of the door: a portal had its verb before its name, d64ruowners76a.
            shown = [w for w in seen["focus"]["words"] if w != "E"]
            title = next((w for w in shown if seen["focus"].get("label") and w.startswith(seen["focus"]["label"])), shown[0])
            verb = next((w for w in shown if w in ("Открыть", "Open", "Использовать", "Use", "Активировать", "Activate")), shown[-1])
            locked = bool(set(shown) - {title, verb})
            shown[0] = title
            passed, seen, said = play("DENTER", f"enter {door} | {title} | {verb}" + (" | key" if locked else ""), "dry", "window world")
            at = [round(v / UNIT) for v in seen.get("at", (0, 0, 0))]
            stop = next((s.strip() for s in said.splitlines() if "STOP" in s), "")
            row += [shown[0], f"{at[0]} {-at[1]} {at[2]}", f"{at[2] - 63 - float(height):+.0f}" if height.strip() else "", "WATER" if "dry" in stop else "", stop[:120]]
        with out.open("a", encoding="utf8") as h:
            h.write("\t".join(row) + "\n")
        print(time.strftime("%H:%M:%S"), *row, sep="  ", flush=True)
        if seen and seen.get("dead"):
            raise SystemExit("the hero is dead")


if __name__ == "__main__":
    main()
