"""First game run of KrinikOblivionCombat as one command: run.py go <run> <folder with both DLLs>, or run.py stop <run> <folder>.

go: lock kumm-combat, module and probe in, the game through Play, `cases.py first`, quit, both DLLs out, lock back.
stop: the same end by hand after a failed case. [NOT-TESTED]
"""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import komp_session as session  # noqa: E402

WHO = "kumm-combat"
RUNS = HERE.parents[2] / ".work/combat_src/runs"


def stand(*arguments):
    subprocess.run([sys.executable, "-X", "utf8", str(HERE / "stand.py"), *arguments], check=True)


def finish(run, dlls):
    session.stop(RUNS / run)
    stand("remove", dlls)


def go(run, dlls):
    with session.with_lock(WHO, "headshots, hidden spells, stealth: one run", 20):
        stand("install", dlls)
        session.start(RUNS / run, WHO)
        from cases import Combat
        Combat(RUNS / run).first()
        finish(run, dlls)
    session.say("DONE")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("go", "stop"):
        raise SystemExit(__doc__)
    (go if sys.argv[1] == "go" else finish)(*sys.argv[2:])
