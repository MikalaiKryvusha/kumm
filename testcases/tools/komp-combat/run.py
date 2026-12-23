"""Game runs of KrinikOblivionCombat and KrinikOblivionStealth as one command:
run.py go|newer|combat|stealth|control|english|stop <run> <folder of stand.py build> [<step of cases.py>...].

go: lock kumm-combat, modules and probe in, the game through Play, `first`, `twenty` heads and `loot` of cases.py, quit, DLLs out, lock back.
    With steps only these run after `ready_up`, for example `hidden_pair` for case C2 alone. Steps of more.py count too.
    A step that breaks is reported and the next one goes on, the last line names all that broke. Before each step the world has to run:
    a window of a quest is closed and kept as a picture. Before the game starts no item of the steps may hang on a quest (EXP-0769).
newer: like go, with the modules of the folder in place of another build in the installed pack. The pack's own come back at the end.
combat, stealth: like newer with that module alone, for the step `apart`.
control: the same way with the probe alone, thirty arrows: the game's own numbers and how often its TES side counts first. Steps as with go.
english: like go, in English: the settings of the owner with another language, for this run only.
stop: the end by hand after a failed case. [NOT-TESTED]
"""
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import komp_session as session  # noqa: E402

WHO = "kumm-combat"
RUNS = HERE.parents[2] / ".work/combat_src/runs"
# His save at the lake Rumare and his settings without the water by rays, as a player of 0.4.3 has them. His newest save changes from
# day to day. Made from .work/save276/overlay_clean and .work/water_menu/settings_before.
STAND = RUNS.parent / "stand"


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
        broken = []
        for step in steps:
            session.say("STEP", step)
            try:
                game.world()
                getattr(game, step)()
            except (Exception, SystemExit) as e:  # a stand that slips in one case must not cost the others, but a dead game ends all
                broken.append(step)
                print("BROKEN", step, type(e).__name__, str(e)[:300], flush=True)
                if not session.running():
                    raise
        print("RESULT", sum(ok for _, ok in game.result), "of", len(game.result), "pass, failed", [n for n, ok in game.result if not ok],
              "broken", broken, flush=True)
    return play


def english(folder):
    """The saves of the stand with the other language, komp_run.ps1 takes them for one run and returns the owner's."""
    b = bytearray((STAND / "Save_Settings.sav").read_bytes())
    i = b.index(b"culture=")
    j = b.index(b"ru\0", i)
    assert j - i < 64
    b[j:j + 2] = b"en"
    folder.mkdir(parents=True, exist_ok=True)
    for save in STAND.glob("*.sav"):
        shutil.copy2(save, folder)
    (folder / "Save_Settings.sav").write_bytes(b)
    return str(folder)


def go(run, dlls, *steps, way="install", lang="ru"):
    from komp_item_ties import tied
    from more import GIVEN, More
    if found := tied(GIVEN):
        raise SystemExit(f"an item of the steps hangs on a quest or a script: {found}")
    with session.with_lock(WHO, "headshots, hidden spells, stealth: one run", 25 + 3 * len(steps)):
        stand(way, dlls)
        session.start(RUNS / run, WHO, english(RUNS.parent / "english") if lang == "en" else STAND, lang)
        (chosen(steps) if steps else alone if way == "control" else series)(More(RUNS / run))
        finish(run, dlls)
    session.say("DONE")


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] not in ("go", "newer", "combat", "stealth", "control", "english", "stop"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "stop":
        finish(*sys.argv[2:])
    else:
        # English runs take the newer module too while the pack has an older one, `newer` is harmless when both are the same file.
        go(*sys.argv[2:], way={"go": "install", "english": "newer"}.get(sys.argv[1], sys.argv[1]), lang="en" if sys.argv[1] == "english" else "ru")
