"""Launcher 0.5.6 by its buttons: komp056_window.py <folder for the pictures> [case] [dpi]

The small packs of komp_updates_install.py on a private Windows desktop, nothing appears on Nikolai's screen. Bugs 283 and 284 as a player meets them.
N1  0.4.4 is installed and a setting is changed. «Обновить сборку»: the question names the file and the folder of the copy. After «Да» 0.4.5 is installed,
    the copy is there, and the launcher asks about the folder of 0.4.4. «Да»: the folder is gone, the game plays.
N2  A setting is changed, «Настройки сборки», «Удалить сборку»: the message says where the file went, then the question about the setup files. «Нет»: they stay, and the
    launcher does not ask about them again after the next installation and removal.
N3  A library is changed. «Обновить сборку» refuses before any piece is fetched, by name. The way it advises is walked: «Настройки сборки»,
    «Проверить», «Да», then the update goes through.
Russian and English each. question_*.webp is the box of Windows, paper_*.webp the window with the launcher's own question: look at them, the text of a
paper question is painted and cannot be read by this stand. Needs the game closed. Exit 1 when a case fails.
"""
import ctypes as c
from ctypes import wintypes as wt
from pathlib import Path
import sys
import time

ARGS = sys.argv[1:]
OUT = Path(ARGS[0]).resolve()
sys.argv = [sys.argv[0], ARGS[0]]
import komp159_instance as win  # noqa: E402
import komp_updates_window as base  # noqa: E402
from komp042_window import click, controls  # noqa: E402

stand = base.stand
base.DPI = ARGS[2] if len(ARGS) > 2 else "96"
UPDATE, PLAY = base.UPDATE, base.PLAY
REMOVE = {"ru": "удалить сборку", "en": "remove mod pack"}
SETTINGS = {"ru": "настройки сборки", "en": "mod pack settings"}
VERIFY = {"ru": "проверить", "en": "verify"}
INSTALL = {"ru": "установить сборку", "en": "install mod pack"}
YES, NO, OK = {"да", "yes"}, {"нет", "no"}, {"ок", "ok"}
OLD, NEW = "Krinik_Oblivion_Mod_Pack_0_4_4", "Krinik_Oblivion_Mod_Pack_0_4_5"
KEPT = ".komp\\repair-backups"


def plain(caption):
    return caption.lower().replace("&", "").strip(" ?…:")


class Scene:
    """What the player sees at one moment, and his hand."""

    def __init__(self, frames):
        self.frames = frames
        self.pid = next(iter(win.processes))
        self.main = win.windows()[self.pid]
        self.box = None

        @win.callback
        def look(other, _):
            owner = wt.DWORD()
            win.user.GetWindowThreadProcessId(wt.HWND(other), c.byref(owner))
            if owner.value == self.pid and other != self.main.value and win.user.IsWindowVisible(wt.HWND(other)) and controls(wt.HWND(other)):
                self.box = wt.HWND(other)
            return True
        win.user.EnumDesktopWindows(win.desktop, look, 0)
        self.own = {plain(k): h for k, h in controls(self.main).items()}
        self.asked = {plain(k): h for k, h in controls(self.box).items()} if self.box else {}
        self.text = " ".join(controls(self.box)) if self.box else ""

    def press(self, names, where=None):
        """A button of the launcher is clicked, one of a Windows box gets its message."""
        names = {names} if isinstance(names, str) else names
        place = self.asked if self.box else self.own
        handle = next((h for k, h in place.items() if k in names), None)
        if handle is None:
            return False
        if self.box:
            win.user.PostMessageW(handle, 0xF5, 0, 0)
        else:
            click(handle)
        time.sleep(.3)
        return True

    def paper(self):
        """The launcher's own question is open: its two answers are there and no box of Windows."""
        return not self.box and YES & self.own.keys() and NO & self.own.keys()

    def shoot(self, name):
        base.still(self.box or self.main, self.frames / (name + ".webp"))


def scenario(name, lang, steps, before):
    """steps: a generator that gets a Scene at every look and yields until it returns its sentence."""
    frames = OUT / f"{name}_{lang}"
    state = {}

    def act(player, captions, asked, log):
        if "run" not in state:
            before(player)
            state["run"] = steps(player, asked, log)
            next(state["run"])
        try:
            state["run"].send(Scene(frames))
        except StopIteration as done:
            return done.value
        return None
    return base.walk(name, stand.app, lang, lambda run: [base.entry(base.number(stand.app))] + stand.feed_of(run, stand.VERSIONS[:5]), act)


def until(test):
    """Look again until the test gives something."""
    while True:
        scene = yield
        got = test(scene)
        if got:
            return scene


def lines(log):
    return log.read_text("utf-8-sig", errors="replace") if log.exists() else ""


def n1(lang):
    mine = b"; my own value"

    def steps(player, asked, log):
        profile = ("full", lang, player.state()["voice"])
        yield from until(lambda s: s.press(UPDATE[lang]))
        scene = yield from until(lambda s: s.box and YES & s.asked.keys())
        assert "tuning.ini" in scene.text and KEPT in scene.text and "marks.ini" not in scene.text and "0.4.5" in scene.text, scene.text
        assert not player.copies(), "a copy before the answer"
        scene.shoot("question_settings")
        said = scene.text
        scene.press(YES)
        scene = yield from until(lambda s: s.paper())
        player.is_on("0.4.5", profile, marks_ini=mine)
        assert player.copies() == [("tuning.ini", mine)] and (player.game / OLD).is_dir()
        time.sleep(.5)
        scene.shoot("paper_updated")
        scene.press(YES)
        yield from until(lambda s: not (player.game / OLD).exists() and plain(PLAY[lang]) in s.own and not s.paper())
        player.is_on("0.4.5", profile, marks_ini=mine)
        assert (player.game / NEW / "catalog.json").exists() and "old pack folder is deleted" in lines(log)
        return "the question: " + said.split("0.4.5?")[-1].strip()[:220]
    return scenario("N1", lang, steps, lambda p: (p.edit("tuning.ini", mine), p.edit("marks.ini", mine)))


def n2(lang):
    mine = b"; my own value"

    def remove(player, first):
        yield from until(lambda s: not s.box and s.press(SETTINGS[lang]))
        yield from until(lambda s: s.press(REMOVE[lang]))
        yield from until(lambda s: s.paper() and s.press(YES))
        if first:
            scene = yield from until(lambda s: s.box)
            assert "marks.ini" in scene.text and KEPT in scene.text, scene.text
            scene.shoot("question_removed")
            scene.press(OK)
            return scene.text
        return ""

    def steps(player, asked, log):
        said = yield from remove(player, True)
        scene = yield from until(lambda s: s.paper())
        assert player.state() is None and player.copies() == [("marks.ini", mine)] and not player.files()
        time.sleep(.5)
        scene.shoot("paper_removed")
        scene.press(NO)
        yield from until(lambda s: not s.paper())
        assert (player.game / OLD).is_dir()
        remembered = (player.here / "state/old_packs.txt").read_text("utf8")
        assert remembered.lower() == str(player.game / OLD).lower(), remembered
        return "«Нет» is kept · " + said[:200]
    return scenario("N2", lang, steps, lambda p: p.edit("marks.ini", mine))


def n3(lang):
    mine = b"patched"

    def steps(player, asked, log):
        profile = ("full", lang, player.state()["voice"])
        before = player.tree()
        yield from until(lambda s: s.press(UPDATE[lang]))
        scene = yield from until(lambda s: s.box)
        assert "hook.dll" in scene.text and {"ru": "«Проверить»", "en": "«Verify»"}[lang] in scene.text, scene.text
        assert not YES & scene.asked.keys(), "it asks instead of refusing"
        assert {k for k, _ in asked} <= stand.bookkeeping("0.4.5") and player.tree() == before, asked
        scene.shoot("question_refused")
        said = scene.text
        scene.press(OK)
        yield from until(lambda s: not s.box and s.press(SETTINGS[lang]))
        yield from until(lambda s: not s.box and s.press(VERIFY[lang]))
        scene = yield from until(lambda s: s.box and YES & s.asked.keys())
        assert KEPT in scene.text, scene.text
        scene.press(YES)
        yield from until(lambda s: s.box and s.press(OK))
        player.is_on("0.4.4", profile)
        assert player.copies() == [("hook.dll", mine)]
        yield from until(lambda s: not s.box and s.press(UPDATE[lang]))
        yield from until(lambda s: s.box and s.press(YES))
        yield from until(lambda s: s.paper())
        player.is_on("0.4.5", profile)
        return said[:260]
    return scenario("N3", lang, steps, lambda p: p.edit("hook.dll", mine))


if __name__ == "__main__":
    if stand.game_runs():
        raise SystemExit("The game runs, the launcher refuses to install beside it. Try again later.")
    failed = 0
    with stand.opened():
        for name, action in {"N1": n1, "N2": n2, "N3": n3}.items():
            for lang in ("ru", "en") if name.startswith(ARGS[1] if len(ARGS) > 1 else "") else ():
                try:
                    print("PASS", name, lang, "·", action(lang), flush=True)
                except Exception as error:  # noqa: BLE001 - every failure is printed with its case
                    failed += 1
                    print("FAIL", name, lang, "·", type(error).__name__, str(error)[:900], flush=True)
    print("pictures in", OUT)
    sys.exit(bool(failed))
