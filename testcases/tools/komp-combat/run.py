"""Game runs of KrinikOblivionCombat as one command: run.py go|control|stop <run> <folder with both DLLs> [<step of cases.py>...].

go: lock kumm-combat, module and probe in, the game through Play, `first`, `twenty` heads and `loot` of cases.py, quit, DLLs out, lock back.
    With steps only these run after `ready_up`, for example `hidden_pair` for case C2 alone.
control: the same way with the probe alone, thirty arrows: the game's own numbers and how often its TES side counts first.
stop: the end by hand after a failed case. [NOT-TESTED]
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


def series(game):
    game.first()
    game.console("player.setav chameleon 0")
    film = game.record("twenty", 175)
    game.twenty()
    film.wait(200)
    game.loot("head9")


def alone(game):
    game.ready_up()
    game.control()


def chosen(steps):
    def play(game):
        game.ready_up()
        for step in steps:
            getattr(game, step)()
    return play


def go(run, dlls, *steps, module=True):
    with session.with_lock(WHO, "headshots, hidden spells, stealth: one run", 25):
        stand("install" if module else "control", dlls)
        session.start(RUNS / run, WHO)
        from cases import Combat
        (chosen(steps) if steps else series if module else alone)(Combat(RUNS / run))
        finish(run, dlls)
    session.say("DONE")


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] not in ("go", "control", "stop"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "stop":
        finish(*sys.argv[2:])
    else:
        go(*sys.argv[2:], module=sys.argv[1] == "go")
