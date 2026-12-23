"""How often does loading a save hang? komp_loads.py <name> <until HH:MM> [<folder with test saves>]     bug 202, first series of eight there.

One start after the other through Play and Continue, half a minute in the world, quit, until the clock says so. The lock is taken and given
back, the saves return after every start as in every run. A start that does not reach the world keeps its game open for the dumps
(tools/hang_dump.py) and ends the series. Every start is one line of .work/loads/<name>.txt: number, seconds to the world, result.
Trigger: by hand. Work: one start each, about two minutes.
"""
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_session as session  # noqa: E402

WHO = "kumm-loads"
name, until = sys.argv[1:3]
saves = sys.argv[3] if len(sys.argv) > 3 else ".work/save276/overlay_clean"
home = HERE.parents[1] / ".work/loads"
home.mkdir(parents=True, exist_ok=True)
report = home / (name + ".txt")


def one(n):
    """A process of its own: the remote refuses a second game in the process that spoke to the first one."""
    code = (f"import sys; sys.path.insert(0, {str(HERE)!r}); import komp_session as s; "
            f"s.start({str(home / f'{name}_{n}')!r}, {WHO!r}, {saves!r}); s.stop({str(home / f'{name}_{n}')!r})")
    began = time.time()
    with (home / f"{name}_{n}.log").open("wb") as log:
        done = subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", code], stdout=log, stderr=subprocess.STDOUT)
    return done.returncode, time.time() - began


with session.with_lock(WHO, "how often does a load hang, bug 202", 40):
    n = 0
    while time.strftime("%H:%M") < until:
        n += 1
        code, seconds = one(n)
        line = f"{time.strftime('%H:%M:%S')} start {n} {'ok' if code == 0 else 'FAILED, look before you close it'} {seconds:.0f} s"
        print(line, flush=True)
        with report.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
        if code:
            raise SystemExit(1)
