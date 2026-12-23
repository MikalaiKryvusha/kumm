"""The wood west of Skingrad, one camera, the same for every start: films and cost of testcases/TC_komp_foliage.md, G3 to G6.

  series.py go <run>                       immortal, 13:00, clear, the hero to the wood. Once after run.py start
  series.py films <run> [early] [late]     films at the clock 760 and 3700 s
  series.py cost <run>                     half a minute still, then three samples of ten seconds

The cost needs the game IN FRONT, without komp_hidden.py, for the time of the video card: on a hidden desktop MsGPUBusy is 0 and two equal starts differed
by 5.6 ms. Three starts, without, with, without again, all at the clock 760 s. [NOT-TESTED in this form, a scratch script with the same steps, place, camera and clocks shot the films of testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
import sys

import film as M

VIEW, PLACE = "-93859 -28570 8965 50 8", ("-65805", "20130", "6200")
CLOCK = dict(early=760, late=3700)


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
    M.age(name, CLOCK["early"])
    M.day(name)
    M.cost(name, "cost", VIEW)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("go", "films", "cost"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
