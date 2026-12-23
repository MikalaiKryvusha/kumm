"""The difficulty slider, what run d1 left open: D3 to the right, D5 the restart, D10 in English. TC_komp_difficulty191.

    blows.py first <run> <worktree of feature/difficulty-scale>                a champion of the arena strikes the hero at six places of the scale,
                                                                              then the page is set to +50 with the keyboard, quicksave, quit
    blows.py again <run> <worktree of feature/difficulty-scale> <first run>    a new start in English with that save and those settings: one spell
                                                                              before the page was ever opened, then the page as a picture
    blows.py stop <run> <worktree>                                             the end by hand after a failed case

The stand is the lake of komp-combat, not his bridge: there a legionary came to arrest the hero and his talk stopped the world (run d1).
A blow varies with its kind, so the most frequent loss of health counts, all of them are printed. [NOT-TESTED]
"""
import collections
import contextlib
import io
from pathlib import Path
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402
import run as slider  # noqa: E402
from cases import FIRE  # noqa: E402
from komp_options import OPEN, Options  # noqa: E402
from more import HEALTH, LAKE, More  # noqa: E402

STAND = slider.RUNS.parents[1] / "combat_src/stand"
CVAR = "Altar.GameDamageDealtDifficulty"
PLACES = ((2, 0), (4, 50), (5, 100), (1, -50), (0, -100), (2, 0))
RIGHT, LEFT = 0x27, 0x25


def blows(g):
    g.spot = LAKE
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
        session.say("PASS" if ok else "FAIL", f"D3 place {place:4}: the hero lost {lost}, most often {usual}, expected {want:.1f}")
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


def first(g, name):
    bad = blows(g)
    page = opened(g, "page_first")
    for _ in range(45):
        page.key(LEFT, .05)
    for _ in range(30):  # -100 to +50 in steps of five
        page.key(RIGHT, .05)
    time.sleep(.5)
    session.say("set to", row(page))
    page.key(ord("F"))
    time.sleep(1.2)
    page.still("page_applied", 1920)
    for _ in range(4):
        if not g.frozen():
            break
        g.key(27)
        time.sleep(1.2)
    from komp_live import scene
    scene.send("quicksave")
    time.sleep(8)
    session.say("D3", "PASS" if not bad else f"{bad} wrong")


def again(g, name):
    g.spot = LAKE
    g.crouch("off")
    g.ground(420)
    g.place()
    g.step(350, "behind")
    taken = []
    for _ in range(3):
        before = g.look()
        g.spell(FIRE)
        taken.append(int(before.split("health=")[1].split()[0]) - int(g.look().split("health=")[1].split()[0]))
    session.say("PASS" if max(taken) == 32 else "FAIL", "D5 the spell of 64 after the restart, the page not opened yet:", taken, "expected 32 at +50")
    opened(g, "page_english")
    g.key(27)


def saves(old, folder):
    """The save and the settings the first run left behind, the language turned to English."""
    left = slider.RUNS / old / "after/SaveGames"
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


def finish(name, tree, lang):
    session.stop(slider.RUNS / name)
    slider.take(tree, lang)


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] not in ("first", "again", "stop"):
        raise SystemExit(__doc__)
    action, name, tree = sys.argv[1:4]
    language = "en" if action == "again" else "ru"
    if action == "stop":
        finish(name, tree, "en" if slider.there(tree, "en") else "ru")
        session.subprocess.run([*session.LOCK, "release", "--who", slider.WHO], check=True)
    else:
        with session.with_lock(slider.WHO, "difficulty slider: blows at the hero, restart, English page", 20):
            overlay = saves(sys.argv[4], slider.RUNS / "english") if action == "again" else STAND
            slider.put(tree, language)
            session.start(slider.RUNS / name, slider.WHO, overlay, language)
            game = More(slider.RUNS / name)
            game.ready_up()
            {"first": first, "again": again}[action](game, name)
            finish(name, tree, language)
        session.say("DONE")
