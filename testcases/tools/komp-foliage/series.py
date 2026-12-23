"""The wood west of Skingrad, one camera, the same for every start: films and cost of testcases/TC_komp_foliage.md, G3 to G6.

  series.py go <run>                       immortal, 13:00, clear, the hero to the wood. Once after run.py start
  series.py films <run> [early] [late]     films at the clock 760 and 3700 s
  series.py cost <run>                     half a minute still, then three samples of ten seconds
  series.py ab <run> <folder of the archive>   the cost in one go, the game IN FRONT: without, with, without, with, about 12 minutes, then the table

The cost needs the game IN FRONT, without komp_hidden.py, for the time of the video card: on a hidden desktop MsGPUBusy is 0 and two equal starts differed
by 5.6 ms. The fault does not grow with the clock, G4 of the report, so every start is measured at the clock 170 s. [NOT-TESTED in this form, a scratch script with the same steps, place, camera and clocks shot the films of testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
import json
from pathlib import Path
import statistics
import subprocess
import sys

import film as M

VIEW, PLACE = "-93859 -28570 8965 50 8", ("-65805", "20130", "6200")
CLOCK = dict(early=760, late=3700, cost=170)


def go(name):
    print(M.scene.send("kcscmd", "tgm"))       # a toggle, once for a start
    M.day(name)
    M.place(name, *PLACE)


def films(name, *labels):
    for label in labels or CLOCK:
        M.age(name, CLOCK[label] - 25)
        M.day(name)
        M.film(name, label, VIEW, 300, str(CLOCK[label]))


def cost(name):
    M.age(name, CLOCK["cost"])
    M.day(name)
    M.cost(name, "cost", VIEW)


def ab(name, folder):
    """Every step is a process of its own, the remote refuses a second game in one process."""
    import run as R

    def step(file, *args):
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).with_name(file)), *args], check=True)
    rows = {}
    with R.session.with_lock(R.WHO, "the cost of the leaves, the game in front, four starts", 18):
        for i, there in enumerate((False, True, False, True)):
            one = f"{name}{i}"
            if there:
                R.put(folder)
            step("run.py", "start", one)
            step("series.py", "go", one)
            step("series.py", "cost", one)
            step("run.py", "stop", one)
            if there:
                R.out()
            rows[one] = there, json.loads((R.RUNS / one / "cost_cost.json").read_text())
            middle = {k: statistics.median(r[k] for r in rows[one][1]) for k in ("MsBetweenPresents", "MsCPUBusy", "MsGPUBusy")}
            print("WITH   " if there else "WITHOUT", one, middle, flush=True)
    for key in ("MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"):
        means = {there: [statistics.median(r[key] for r in v) for t, v in rows.values() if t == there] for there in (False, True)}
        print(f"RESULT {key}: without {means[False]}, with {means[True]}, difference {statistics.mean(means[True]) - statistics.mean(means[False]):+.2f} ms, "
              f"two equal starts differ by {max(abs(a - b) for a, b in means.values()):.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("go", "films", "cost", "ab"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
