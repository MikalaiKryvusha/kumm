"""Game run of the first-person marks as one command. Cases: ../../TC_komp_ssr_marks.md.

  run.py go <run> <Scripts of KrinikOblivionTweaks> <KrinikOblivionSSRFix.dll or none>
  run.py stop <run>

go: lock kumm-marks, both changed scripts, the new one and the plugin in, the game through Play, `cases.py first` (or
`control` without the plugin), quit, everything out to the byte, lock back. When a case fails the game stays open and the
lock stays taken: look with cases.py, then stop. [NOT-TESTED]
"""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import komp_dev_files as files  # noqa: E402
import komp_session as session  # noqa: E402

WHO = "kumm-marks"
RUNS = HERE.parents[2] / ".work/ssr_marks/runs"
CHANGED, NEW, PLUGIN = ("KrinikPlayerMeshes.lua", "KrinikStatus.lua"), "KrinikFirstPersonMarks.lua", "KrinikOblivionSSRFix.dll"


def install(scripts, dll):
    source = Path(scripts)
    added = {files.TWEAKS / NEW: (source / NEW).read_bytes()}
    if dll != "none":
        added[files.PLUGINS / PLUGIN] = Path(dll).read_bytes()
    files.install("marks", {files.TWEAKS / n: (source / n).read_bytes() for n in CHANGED}, added)


def remove(folder):
    files.remove("marks")
    # The log and the frame dumps of the plugin lie beside the DLL.
    files.keep("KrinikOblivionSSRFix*", folder)


def finish(run):
    session.stop(RUNS / run)
    remove(RUNS / run)


def go(run, scripts, dll):
    RUNS.mkdir(parents=True, exist_ok=True)
    with session.with_lock(WHO, "SSR marks on the hero's models: one run", 25):
        install(scripts, dll)
        try:
            session.start(RUNS / run, WHO)
        except BaseException:
            # The game never came up or the entry failed. With a running game the files have to stay until stop.
            if not session.running():
                remove(RUNS)
            raise
        from cases import Marks
        game = Marks(RUNS / run)
        good = game.control() if dll == "none" else game.first()
        if not good:
            raise SystemExit("cases failed, the game stays open: cases.py, then run.py stop " + run)
        finish(run)
    session.say("DONE")


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "go":
        go(*sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "stop":
        finish(sys.argv[2])
        subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)
    else:
        raise SystemExit(__doc__)
