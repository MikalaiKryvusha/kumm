"""The difficulty slider on a pack that holds it, what run d1 left open: D3 to the right, D5 the restart, D10 in English. TC_komp_difficulty191.

    the step `slider` of komp-combat/run.py     a champion of the arena strikes the hero at six places of the scale, then the page is set to +50
                                                with the keyboard and a quicksave is made. The last step of its run
    blows.py again <run> <folder of that run>   a new start in English with that save and those settings: a spell before the page was ever opened,
                                                then the page as a picture. The English menu archive takes the place of the Russian one meanwhile
    blows.py stop <run>                         the end by hand after a failed case: quit, saves back, the archive back, the lock released

A blow varies with its kind, so the most frequent loss of health counts, all of them are printed. No legionary comes to the lake or the field
of komp-combat, on his bridge one stopped the world (run d1). [NOT-TESTED]
"""
import collections
import contextlib
import hashlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402
from komp_options import OPEN, Options  # noqa: E402

ROOT = HERE.parents[2]
RUNS, WHO, NAME = ROOT / ".work/difficulty191/runs", "kumm-difficulty", "KrinikOblivionDifficultySettings_P"
PAKS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/~mods")
MENU = ROOT / ".work/ft_difficulty_scale/_work/menu"
CVAR = "Altar.GameDamageDealtDifficulty"
PLACES = ((2, 0), (4, 50), (5, 100), (1, -50), (0, -100), (2, 0))
RIGHT, LEFT = 0x27, 0x25


def blows(g):
    from more import HEALTH, LAKE
    g.spot = g.spot or LAKE
    g.clear()
    g.crouch("off")
    g.console("set gamehour to 12")
    g.console("player.modav health 20000")
    g.console("tgm")  # More switches it on for its own cases, here the hero has to lose health
    g.ground(420)
    g.place()
    g.console("tcai")
    middle, bad = None, 0
    for stored, place in PLACES:
        g.console(f"{CVAR} {stored}")
        g.step(120)
        g.console(f"prid {g.state['target']}")
        g.console("startcombat player")
        last, lost, ends = int(g.ask(HEALTH)), [], time.time() + 30
        while time.time() < ends and len(lost) < 7:
            now = int(g.ask(HEALTH))
            if now < last:
                lost.append(last - now)
            last = now
        usual = collections.Counter(lost).most_common(1)[0][0] if lost else 0
        middle = middle or usual
        want = middle * 2 ** (place / 50)
        ok = len(lost) >= 3 and abs(usual - want) <= max(1.5, .1 * want)
        bad += not ok
        g.verdict(f"D3 place {place}", ok, "the hero lost", lost, "most often", usual, "expected", round(want, 1))
    g.console("tcai")
    g.console(f"{CVAR} 2")
    g.clear()
    g.console("tgm")
    return bad


def row(page):
    with contextlib.redirect_stdout(io.StringIO()):
        found = [r for r in page.rows() if r[0] == CVAR]
    return (found[0][1], found[0][3], found[0][-1]) if found else None


def opened(g, label):
    page = Options(str(g.run))
    page.focus()
    page.lua(OPEN)
    time.sleep(2)
    page.click(660 * 2.4, 97 * 2.4)  # the tab «Game»
    time.sleep(1.5)
    page.still(label, 1920)
    session.say("the row", row(page))
    return page


def first(g):
    blows(g)
    page = opened(g, "page_first")
    for _ in range(45):
        page.key(LEFT, .05)
    for _ in range(30):  # -100 to +50 in steps of five
        page.key(RIGHT, .05)
    time.sleep(.5)
    shown = row(page)
    page.key(ord("F"))
    time.sleep(1.2)
    page.still("page_applied", 1920)
    for _ in range(4):
        if not g.frozen():
            break
        g.key(27)
        time.sleep(1.2)
    g.verdict("D10 the page takes +50 by keyboard", bool(shown) and abs(float(shown[0]) - 4) < .01, shown)
    from komp_live import scene
    scene.send("quicksave")
    time.sleep(8)


def again(g):
    g.field()
    g.crouch("off")
    g.ground(420)
    g.place()
    g.step(350, "behind")
    taken = []
    for _ in range(3):
        before = g.look()
        g.spell()
        taken.append(int(before.split("health=")[1].split()[0]) - int(g.look().split("health=")[1].split()[0]))
    g.verdict("D5 after a restart, the page not opened yet", max(taken) == 32, "a spell of 64 took", taken, "expected 32 at +50")
    opened(g, "page_english")
    g.key(27)


def saves(old, folder):
    """The save and the settings the first run left behind, the language turned to English."""
    left = Path(old) / "after/SaveGames"
    folder.mkdir(parents=True, exist_ok=True)
    for name in ("quicksave.sav", "saves_meta.sav", "Save_Settings.sav"):
        shutil.copy2(left / name, folder)
    b = bytearray((folder / "Save_Settings.sav").read_bytes())
    i = b.index(b"culture=")
    j = b.index(b"ru\0", i)
    assert j - i < 64
    b[j:j + 2] = b"en"
    (folder / "Save_Settings.sav").write_bytes(b)
    return str(folder)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def archive(target, source, expected):
    """One language of the menu archive takes the place of another. Whatever else lies there is not ours and stops this."""
    for ext in (".pak", ".utoc", ".ucas"):
        there, new, old = target / (NAME + ext), source / (NAME + ext), expected / (NAME + ext)
        if digest(there) not in (digest(old), digest(new)):
            raise SystemExit(f"another archive: {there}")
    for ext in (".pak", ".utoc", ".ucas"):
        shutil.copyfile(source / (NAME + ext), target / (NAME + ext))
        assert digest(target / (NAME + ext)) == digest(source / (NAME + ext))
    session.say("the menu archive is now", source.name)


def finish(name):
    session.stop(RUNS / name)
    archive(PAKS, MENU / "ru", MENU / "en")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("again", "stop"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "stop":
        finish(sys.argv[2])
        subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)
        raise SystemExit
    from more import More
    with session.with_lock(WHO, "difficulty slider: restart and the English page", 15):
        overlay = saves(sys.argv[3], RUNS / "english")
        archive(PAKS, MENU / "en", MENU / "ru")
        session.start(RUNS / sys.argv[2], WHO, overlay, "en")
        game = More(RUNS / sys.argv[2])
        game.ready_up()
        again(game)
        finish(sys.argv[2])
    print("RESULT", game.result)
