"""The exit codes of komp_wheel_slow.py, komp_brew_module.py and komp_trials.py without the game. Finding 5 of testcases/reports/2026-12-26_komp050_review4.md.

  PYTHONPATH=.work/poison255/python python -B -X utf8 testcases/tools/komp_review050/stand_exit.py        the brews ask for unicorn, which lies in that folder

Both halves of each stand are asked. The half behind the hidden desktop: with a red case it ends with 1, without one with 0. The half before it: the code of the other one is passed on, and a
start without its line RESULT is a 2, whatever the code says. The starts of the game and of the second process are replaced, nothing of the installation is touched.
"""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import types

TOOLS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
import komp_brew_module as brew  # noqa: E402
import komp_trials as tries  # noqa: E402
import komp_wheel_slow as wheel  # noqa: E402

GREEN, RED, BROKEN = "12:00:00 RESULT x nothing failed", "12:00:00 RESULT x FAILED: W1", "Traceback"
wrong = 0


def ask(what, want, call):
    global wrong
    said = io.StringIO()
    try:
        with contextlib.redirect_stdout(said):
            got = call()
    except SystemExit as e:
        got = e.code
    wrong += got != want
    print("ok   " if got == want else "WRONG", what, "->", got, "" if got == want else f"wanted {want}")


def second(text, code):
    """A process that writes its text into the output file, the last word before python in the command."""
    def run(command, **_):
        Path(command[command.index(sys.executable, 1) - 1]).write_text(text, "utf8")
        return types.SimpleNamespace(returncode=code)
    return types.SimpleNamespace(run=run)


with tempfile.TemporaryDirectory() as folder:
    folder = Path(folder)
    (folder / "runs").mkdir()
    # the wheel
    bad = []
    stand = types.SimpleNamespace(own_wheel=None, case=lambda name, body: None, bad=bad, blocked=())
    trials = types.SimpleNamespace(WORK=folder, os=types.SimpleNamespace(environ={}), turn=types.SimpleNamespace(WHO="", mine=lambda: None), session=types.SimpleNamespace(say=print))
    wheel.game = lambda: (trials, lambda _: stand)
    ask("wheel, inside, every case green", 0, lambda: wheel.main("inside", "x"))
    stand.blocked = ("W2",)
    ask("wheel, inside, missing kill credit", 2, lambda: wheel.main("inside", "x"))
    bad.append("W1 the wheel")
    ask("wheel, inside, failure outranks incomplete", 1, lambda: wheel.main("inside", "x"))
    stand.blocked = ()
    ask("wheel, inside, a red case", 1, lambda: wheel.main("inside", "x"))
    for what, text, code, want in (("green", GREEN, 0, 0), ("a red case", RED, 1, 1), ("no RESULT and code 0", BROKEN, 0, 2), ("no RESULT and code 1", BROKEN, 1, 2)):
        wheel.subprocess = second(text, code)
        ask("wheel, step, " + what, want, lambda: wheel.main("step", "nobody", "x"))

    # the trials, their `open` stands before the wheel
    tries.WORK, tries.turn = folder, types.SimpleNamespace(mine=lambda: None)
    tries.Trials, tries.session = lambda _: types.SimpleNamespace(bad=bad, case=lambda name, body: None, stones=None), types.SimpleNamespace(say=print)
    ask("trials, inside, a red trial", 1, lambda: tries.inside("x", "stones"))
    bad.clear()
    ask("trials, inside, every trial green", 0, lambda: tries.inside("x", "stones"))
    for what, label, text, code, want in (("open, green", "open", GREEN, 0, 0), ("open broke off, code 0", "open", BROKEN, 0, 2), ("a red step", "stones", RED, 1, 1), ("close, saves whole", "close", "verified 64", 0, 0),
                                          ("close, saves not whole", "close", "the saves are not verified", 1, 1)):
        tries.subprocess = second(text, code)
        ask("trials, " + what, want, lambda: tries.hidden("nobody", "x", label, "word"))

    # the brews
    game = folder / "game"
    game.mkdir()
    (game / "limit.esp").write_bytes(b"limit")
    (game / brew.NAME).write_bytes(b"module")
    (game / "plugins").mkdir()
    (game / "receipt.json").write_text('{"profile":"full","language":"ru"}', "utf8")
    brew.turn = types.SimpleNamespace(WHO="", mine=lambda: None, RECEIPT=game / "receipt.json", SAVES={("full", "ru"): None})
    brew.session = types.SimpleNamespace(running=lambda: False, say=print, start=lambda *_: None, stop=lambda _: None)
    brew.WORK, brew.PLUGINS, brew.LIMIT = folder / "brew", game / "plugins", game / "limit.esp"
    brew.runpy = types.SimpleNamespace(run_path=lambda _: {"repaired": lambda body: body})
    brew.swap = types.SimpleNamespace(swapped=lambda *_: contextlib.nullcontext())
    for what, text, code, want in (("green", GREEN, 0, 0), ("a red case", RED, 1, 1), ("no RESULT and code 0", BROKEN, 0, 2), ("no RESULT and code 1", BROKEN, 1, 2)):
        brew.subprocess = second(text, code)
        ask("brews, guest, " + what, want, lambda: brew.guest("nobody", game))
    assert not list((game / "plugins").iterdir()), "the module was left behind"

    class Brew:
        """Every step of the stand is there and does nothing. The first check is that of the log of the module, which is not there."""
        def __init__(self, _):
            self.bad, self.g = [], types.SimpleNamespace(ready=lambda: None, no_idle_camera=lambda: None, console=lambda _: None)

        def check(self, case, good, *_):
            self.bad += [] if good or not red else [case]

        def __getattr__(self, _):
            return lambda *_: None
    brew.Brew = Brew
    brew.os = types.SimpleNamespace(environ={"KOMP_LOCK_WHO": "nobody"})
    for red, want in ((True, 1), (False, 0)):
        ask("brews, inside, " + ("a red case" if red else "every case green"), want, lambda: brew.inside("x"))
print("FAILED" if wrong else "ALL PASS", wrong)
sys.exit(1 if wrong else 0)
