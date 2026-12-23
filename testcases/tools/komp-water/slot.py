"""The run of the water in the installed game, one step per call so that each is read: slot.py <run> <step>. From KUMM. [NOT-TESTED]

  begin   lock, files in, game through Play, his view at the lake, the variables before anything is touched
  open    the page, a still, the rows, the variables with the page open, what differs
  on      one click, the log, the variables, back to the lake, a still with the rays
  off     the page, back to «off», the variables against `begin`
"""
import subprocess as sp
import sys
import time

RUN, step = sys.argv[1], sys.argv[2]
MENU = "testcases/tools/komp-water/menu.py"


def do(*a, tail=6, need=True):
    r = sp.run([sys.executable, "-B", "-X", "utf8", *a], capture_output=True, text=True, encoding="utf8", errors="replace")
    print(time.strftime("%H:%M:%S"), a[0].rsplit("/", 1)[-1], *a[1:], flush=True)
    rows = [x[:260] for x in (r.stdout + r.stderr).strip().splitlines() if " log [" not in x]
    print("\n".join("   " + x for x in rows[-tail:]), flush=True)
    if r.returncode and need:
        raise SystemExit("STOPPED at " + " ".join(a))


def menu(what, *more, **k):
    do(MENU, what, RUN, *more, **k)


if step == "begin":
    menu("start", tail=8)
    do(".work/save276/view.py", f".work/water_menu/runs/{RUN}", tail=2)
    menu("vars", "stock", tail=1)
    menu("log", tail=6)
elif step == "open":
    menu("page", "page_off", tail=3)
    menu("vars", "opened", tail=1)
    menu("diff", "stock", "opened", tail=20)
elif step == "on":
    menu("click", "on", tail=2)
    menu("vars", "on", tail=1)
    menu("log", tail=5)
    menu("diff", "stock", "on", tail=40)
elif step == "off":
    menu("click", "off", tail=2)
    menu("vars", "off", tail=1)
    menu("log", tail=3)
    menu("diff", "stock", "off", tail=20)
print("STEP DONE", step)
