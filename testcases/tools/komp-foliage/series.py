"""The wood west of Skingrad, one camera, the same for every start: films and cost of testcases/TC_komp_foliage.md, G3 to G6.

  series.py go <run>                       immortal, 13:00, clear, the hero to the wood. Once after run.py start
  series.py films <run> [early] [late]     films at the clock 760 and 3700 s
  series.py cost <run>                     half a minute still, then three samples of ten seconds
  series.py brazier <run>                  the same at a burning brazier of Fort Ash, for the wood of Nexus 5213, from a metre and a half
  series.py ab <run> <folder>              the cost of the archives in the folder in one go, the game IN FRONT: without, with, without, with, both places,
                                           about 25 minutes, then the table

The cost needs the game IN FRONT, without komp_hidden.py, for the time of the video card: on a hidden desktop MsGPUBusy is 0 and two equal starts differed
by 5.6 ms, in front by 0.05. The fault does not grow with the clock, G4 of the report, so every start is measured at the clock 170 s. [TESTED: 2026-12-24 · ab, four starts, two equal ones 0.05 ms apart · testcases/reports/2026-12-24_komp045_leaves_cost.md · films of 23 December by a scratch script with the same steps]
"""
import json
from pathlib import Path
import statistics
import subprocess
import sys

import film as M

VIEW, PLACE = "-93859 -28570 8965 50 8", ("-65805", "20130", "6200")
# The first Brazier02 of FortAsh01, (5009.9, 2766.8, 10.5) in the numbers of the game, looked at from 150 units and a little above.
BRAZIER = "7308 -3953 95 180 -22"
KEYS = "MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"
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


def brazier(name):
    g = M.game(name)
    print(M.scene.send("wcam", "stop"), M.scene.send("kcscmd", "coc FortAsh01"))
    M.time.sleep(50)        # the remote refuses commands for 45 s after a travel
    g.no_idle_camera()
    M.cost(name, "brazier", BRAZIER)
    g.still("brazier", 3840)


def ab(name, folder):
    """Every step is a process of its own, the remote refuses a second game in one process."""
    import run as R

    def step(file, *args):
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).with_name(file)), *args], check=True)
    rows = {}
    with R.session.with_lock(R.WHO, "the cost of the leaves and of the wood in braziers, the game in front, four starts", 35):
        for i, there in enumerate((False, True, False, True)):
            one = f"{name}{i}"
            if there:
                R.put(folder)
            step("run.py", "start", one)
            step("series.py", "go", one)
            step("series.py", "cost", one)
            step("series.py", "brazier", one)
            step("run.py", "stop", one)
            if there:
                R.out()
            for place in ("cost", "brazier"):
                data = json.loads((R.RUNS / one / f"{place}_cost.json").read_text())
                rows[place, one] = there, {k: statistics.median(r[k] for r in data) for k in KEYS}
                print("WITH   " if there else "WITHOUT", one, place, rows[place, one][1], flush=True)
    for place in ("cost", "brazier"):
        for key in KEYS:
            means = {there: [v[key] for (p, _), (t, v) in rows.items() if p == place and t == there] for there in (False, True)}
            print(f"RESULT {place} {key}: without {means[False]}, with {means[True]}, difference {statistics.mean(means[True]) - statistics.mean(means[False]):+.2f} ms, "
                  f"two equal starts differ by {max(abs(a - b) for a, b in means.values()):.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("go", "films", "cost", "brazier", "ab"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
