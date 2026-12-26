"""Launcher 0.6.0 by its buttons, KUMM bug 304: komp060_window.py <folder for the pictures> [case] [dpi]

    KOMP_LAUNCHER_TREE=<public tree> python -B -X utf8 komp060_window.py <folder>

The small packs of komp_updates_install.py on a private Windows desktop, nothing appears on Nikolai's screen. Loader and game are the stand-ins of
komp060_failed_start.py inside the game folder, a held start is a suspended process with a thread of the loader in it.
H1  A start hangs, «Играть»: the launcher asks. «Подождать» leaves both processes alone. «Играть» and «Завершить»: both are gone and the game starts.
H2  A start hangs, «Обновить сборку», «Завершить»: the update goes on to its own question and installs 0.4.5.
H3  A start hangs, «Настройки сборки», «Проверить», «Завершить»: the verification goes on and says its result.
H4  A start hangs, «Удалить сборку», «Завершить»: the removal goes on.
H5  An installation was cut off and a start hangs: «Восстановить», «Завершить»: the way back goes on.
F5  The same with the box of a failed start: «Восстановить» closes it without a question.
G1  The game runs: «Играть» says so in a box of Windows, no question to end it, the game stays.
G2  The game of another folder hangs behind its loader: «Играть» starts the game of this folder.
Russian and English each. paper_*.webp is the launcher's own question: look at it, its text is painted and cannot be read by this stand. Exit 1 when a case fails.
"""
import json
from pathlib import Path
import shutil
import subprocess as sp
import sys
import time

ARGS = sys.argv[1:]
OUT = Path(ARGS[0]).resolve()
sys.argv = [sys.argv[0], ARGS[0]]
import komp056_window as w  # noqa: E402
import komp060_failed_start as fakes  # noqa: E402

stand, base, win = w.stand, w.base, w.win
base.DPI = ARGS[2] if len(ARGS) > 2 else "96"
END, WAIT = {"завершить", "end it"}, {"подождать", "wait"}
RECOVER = {"ru": "восстановить", "en": "restore"}
GAME = fakes.GAME


class Start:
    """The two processes of a start, on the desktop of the launcher."""

    def __init__(self, player, kind, behind="game", where=None):
        self.there = (where or player.game) / "OblivionRemastered/Binaries/Win64"
        # The program of the game keeps its bytes, the stand-in lies in a folder of its own inside the same game.
        hidden = self.there / "standin"
        hidden.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stand.root / "fake.exe", hidden / GAME)
        shutil.copyfile(stand.root / "fake.exe", self.there / "obse64_loader.exe")
        if kind:
            self.first = win.start(self.there / "obse64_loader.exe", kind, behind, str(hidden))
        else:
            self.first = win.start(hidden / GAME)
        # The walker takes every process of this list for a launcher, this one belongs to the case.
        self.handles = {self.first: win.processes.pop(self.first)}
        time.sleep(1.5)
        find = f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={self.first}' | ForEach-Object {{ $_.ProcessId }}"
        self.pids = [self.first] + [int(x) for x in sp.run(["powershell", "-NoProfile", "-Command", find], capture_output=True, text=True).stdout.split()]
        assert len(self.pids) == (2 if kind and behind else 1), self.pids

    def alive(self):
        table = sp.run(["tasklist", "/NH", "/FO", "CSV"], capture_output=True).stdout.decode("cp866", "replace")
        running = {int(row.split('","')[1]) for row in table.splitlines() if row.count('","') > 2}
        return [pid for pid in self.pids if pid in running]

    def close(self):
        for pid in self.alive():
            sp.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)


def asked(scene):
    """The launcher's question about the start is open."""
    return not scene.box and END & scene.own.keys() and WAIT & scene.own.keys()


def ended(start):
    end = time.monotonic() + 8
    while start.alive() and time.monotonic() < end:
        time.sleep(.1)
    assert not start.alive(), "a process of the start is left"


def answered(start, scene_of, name):
    """The question comes, both processes are untouched until the answer. A picture, then «Завершить»."""
    scene = yield from w.until(asked)
    assert len(start.alive()) == len(start.pids), "ended without a word of the player"
    time.sleep(.5)
    scene.shoot("paper_" + name)
    scene.press(END)
    ended(start)
    return scene


def scenario(name, lang, steps, kind="held", before=None, where=None, behind="game", early=None):
    """before: once the launcher has started, early: while the game folder is made, so that the launcher finds it that way."""
    keep, plain_player = {}, stand.Player

    class Player(plain_player):
        def go(self, *args, **more):
            done = super().go(*args, **more)
            if early:
                early(self)
            return done

    def prepare(player):
        if before:
            before(player)
        keep["start"] = Start(player, kind, behind, where(player) if where else None)
    stand.Player = Player
    try:
        return w.scenario(name, lang, lambda player, a, log: steps(player, keep["start"], log), prepare)
    finally:
        stand.Player = plain_player
        if "start" in keep:
            keep["start"].close()


def played(player):
    """The game of the folder has been started by the launcher: its program is the stand-in, it is ended here."""
    exe = str(player.game / "OblivionRemastered.exe").replace("'", "''")
    find = f"Get-Process OblivionRemastered -ErrorAction SilentlyContinue | Where-Object {{ $_.Path -eq '{exe}' }} | ForEach-Object {{ $_.Id }}"
    end = time.monotonic() + 10
    while time.monotonic() < end:
        found = sp.run(["powershell", "-NoProfile", "-Command", find], capture_output=True, text=True).stdout.split()
        if found:
            for pid in found:
                sp.run(["taskkill", "/F", "/PID", pid], capture_output=True)
            return True
        time.sleep(.2)
    return False


def program(player):
    """«Играть» starts OblivionRemastered.exe of the made-up game. It gets a program that can run, its bytes are not part of the pack."""
    shutil.copyfile(stand.root / "fake.exe", player.game / "OblivionRemastered.exe")


def h1(lang):
    play = w.plain(w.PLAY[lang])

    def steps(player, start, log):
        yield from w.until(lambda s: s.press(play))
        scene = yield from w.until(asked)
        time.sleep(.5)
        scene.shoot("paper_play")
        scene.press(WAIT)
        yield from w.until(lambda s: not asked(s) and play in s.own)
        assert len(start.alive()) == 2, "«Подождать» ended something"
        yield from w.until(lambda s: s.press(play))
        yield from answered(start, None, "play_again")
        assert played(player), "the game was not started after the answer"
        return "asked, «Подождать» leaves both, «Завершить» ends both, the game starts"
    return scenario("H1", lang, steps, before=program)


def h2(lang):
    def steps(player, start, log):
        profile = ("full", lang, player.state()["voice"])
        yield from w.until(lambda s: s.press(w.UPDATE[lang]))
        yield from answered(start, None, "update")
        scene = yield from w.until(lambda s: s.box and w.YES & s.asked.keys())
        assert "0.4.5" in scene.text, scene.text
        scene.press(w.YES)
        yield from w.until(lambda s: (player.state() or {}).get("version") == "0.4.5" and (s.paper() or w.plain(w.PLAY[lang]) in s.own))
        player.is_on("0.4.5", profile)
        return "the update goes on by itself, 0.4.5 is installed"
    return scenario("H2", lang, steps)


def h3(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: not s.box and s.press(w.SETTINGS[lang]))
        yield from w.until(lambda s: not s.box and s.press(w.VERIFY[lang]))
        yield from answered(start, None, "verify")
        scene = yield from w.until(lambda s: s.box)
        said = scene.text
        scene.press(w.OK)
        assert player.state()["version"] == "0.4.4"
        return "the verification goes on: " + said[:120]
    return scenario("H3", lang, steps)


def h4(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: not s.box and s.press(w.SETTINGS[lang]))
        yield from w.until(lambda s: s.press(w.REMOVE[lang]))
        yield from w.until(lambda s: s.paper() and s.press(w.YES))
        yield from answered(start, None, "remove")
        yield from w.until(lambda s: player.state() is None and not player.files())
        return "the removal goes on by itself"
    return scenario("H4", lang, steps)


def cut(player):
    """What a power cut leaves after the first file of an update: the new file stands, the old one waits under its number, the record says how to go back."""
    file, work = player.game / stand.DATA / "tuning.ini", player.game / ".komp/transaction"
    old, new = file.read_bytes(), b"half an update"
    work.mkdir(parents=True)
    file.rename(work / "0.previous")
    file.write_bytes(new)
    row = dict(path=stand.DATA + "tuning.ini", before=stand.digest(old), after=stand.digest(new))
    (work / "undo.json").write_text(json.dumps([row]), "utf8")


def restored(player):
    """The way back has gone through: the record is gone and the files are those of 0.4.4."""
    if (player.game / ".komp/transaction/undo.json").exists():
        return False
    state = player.state()
    player.is_on("0.4.4", (state["profile"], state["language"], state["voice"]))
    return True


def h5(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: s.press(RECOVER[lang]))
        yield from answered(start, None, "recover")
        yield from w.until(lambda s: restored(player) and w.plain(w.PLAY[lang]) in s.own)
        return "the way back goes on by itself"
    return scenario("H5", lang, steps, early=cut)


def f5(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: s.press(RECOVER[lang]))
        yield from w.until(lambda s: restored(player) and w.plain(w.PLAY[lang]) in s.own)
        ended(start)
        return "the box of the loader is answered, the way back goes through"
    return scenario("F5", lang, steps, kind="OBSE64 Loader", early=cut)


def g1(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: s.press(w.plain(w.PLAY[lang])))
        scene = yield from w.until(lambda s: s.box or asked(s))
        assert scene.box and not END & scene.own.keys(), "a running game must not be offered for ending"
        assert len(start.alive()) == 1
        said = scene.text
        scene.press(w.OK)
        return said[:160]
    return scenario("G1", lang, steps, kind=None)


def g2(lang):
    def steps(player, start, log):
        yield from w.until(lambda s: s.press(w.plain(w.PLAY[lang])))
        assert played(player), "the game of another folder blocks this one"
        assert len(start.alive()) == 2, "a start of another folder was ended"
        return "the game of this folder starts, the other start is left alone"
    return scenario("G2", lang, steps, before=program, where=lambda player: player.here / "another game")


CASES = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, F5=f5, G1=g1, G2=g2)

if __name__ == "__main__":
    # No question for a running game: since 0.6.0 the launcher goes by the folder, the installed game of another seat may run beside this stand.
    w.OUT = OUT
    failed = 0
    with stand.opened():
        fakes.compile_fakes(stand.build["find_csc"](), stand.root)
        for name, action in CASES.items():
            for lang in ("ru", "en") if name.startswith(ARGS[1] if len(ARGS) > 1 else "") else ():
                try:
                    print("PASS", name, lang, "·", action(lang), flush=True)
                except Exception as error:  # noqa: BLE001 - every failure is printed with its case
                    failed += 1
                    print("FAIL", name, lang, "·", type(error).__name__, str(error)[:900], flush=True)
    print("launcher", stand.digest(stand.app.read_bytes())[:12], "pictures in", OUT)
    sys.exit(bool(failed))
