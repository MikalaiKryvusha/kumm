"""V1 to V11 of TC_komp043 as one queue. Every step is a process of its own, the remote speaks to one start of the game only.

  queue043.py go [before] [install] [talks] [prison] [control]   the steps in this order, all of them without a name
  queue043.py ends <run folder>                                  was every line heard to its last word, without the game

  before    published 0.4.2: frame times at the lake and during a talk, the greeting of V3            V10
  install   the pack with the voices by the launcher's own code, from 0.4.2                           V1
  talks     the same measurement, then one person of each kind, the longest lines, a fight            V2 to V7, V9, V10
  prison    a new game: the film, the editor, the whole scene with the Emperor                        V1, V8
  escape    only by its name, on whatever is installed: a player leaves with Esc in the middle of a line           bug 274
  control   the two old archives of the author instead of the repaired ones, the greeting of V3       V11

The lock is kumm-voices. A step that fails ends the queue, the lock stays taken when a game is left open. The runs lie in .work/komp043.
Nothing is taken for heard by the exit code: read heard.txt, ends.txt and the pictures.
Trigger: one manual run. Work: one recording per person, the comparison reads only the sounds of the line on the screen. [NOT-TESTED]
"""
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402
import voices  # noqa: E402

ROOT = HERE.parents[2]
RUNS = ROOT / ".work/komp043"
WHO = "kumm-voices"
PACK = ROOT / ".work/ft_build43/_work/cand4/Krinik_Oblivion_Mod_Pack_0_4_3"
AUTHOR = ROOT / ".work/voice_lipsync/src/OBVR_RU_Voices_Legacy_0.4/OblivionRemastered/Content/Dev/ObvData/Data"
SAVE = ROOT / ".work/save276/overlay_clean"
STEPS = ("before", "install", "talks", "prison", "control")
# Seconds of recording. Short lines need 20, the longest ones their own length and a margin.
PEOPLE = {"jailor": 20, "beggar": 20, "khajiit": 20, "argonian": 24, "orc": 20, "dunmer": 20, "thedret": 24, "sheogorath": 24, "ilav": 24,
          "adamus": 26, "mouth": 34}
NECROMANCER = "00009ADD"


def run(*args, limit=900):
    print(time.strftime("%H:%M:%S"), "STEP", *args, flush=True)
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), *map(str, args)], check=True, timeout=limit)


def start(name):
    os.environ["KOMP_CALM"] = "1"
    session.start(RUNS / name, WHO, SAVE)


def cost(name):
    """V10: 30 s of standing, then 10 s still and 10 s with a person talking, the game in front."""
    from cases import Combat
    live = Combat(RUNS / name)
    live.ready()
    live.focus()
    time.sleep(30)
    live.measure("cost_still")
    live.place(voices.PEOPLE["jailor"][0], 110)  # not adamus: his greeting of V3 comes at the first talk only, with any copy of him
    live.ask(voices.FREEZE, live.state["target"])
    live.step(110, "front")
    live.first_person()
    time.sleep(5)
    live.track("head", "Actions/IA_Game_Actions_Activate", 90, 93, 100)
    time.sleep(2.5)
    live.measure("cost_talk")
    live.say(live.ask(voices.CLOSE))
    time.sleep(3)
    live.console("prid " + live.state["target"])
    live.console("disable")


def person(name, who, seconds):
    from talk import talk
    talk(RUNS / name, who, int(seconds))


def fight(name):
    """V9: a mortal hero would end the case, so tgm. The enemy shouts while he fights, the sound is recorded."""
    from cases import Combat
    from king import both
    live = Combat(RUNS / name)
    live.ready()
    for line in ("tgm", "tcai", "tai"):  # komp_enter.py had switched both kinds of AI off
        live.console(line)
    live.console(f"player.placeatme {NECROMANCER} 1 300 0")
    parts = both(live, "fight", 40)
    assert all(p.wait(60) == 0 for p in parts), "no recording"
    live.still("fight")
    for line in ("tgm", "tcai", "tai"):
        live.console(line)


def leave(name, who):
    """Bug 274: the talk of an ordinary player who skips the line with E 5 s after its start, while the person speaks. Is the game alive after it?"""
    from cases import Combat
    from king import TALK
    live = Combat(RUNS / name)
    live.ready()
    live.place(voices.PEOPLE[who][0], 110)
    live.step(110, "front")
    live.first_person()
    live.say(live.look())
    who += time.strftime("_%H%M%S")  # the same person may be asked again in one game
    film = live.record("leave_" + who, 24)
    time.sleep(1)
    live.track("head", "Actions/IA_Game_Actions_Activate", 60, 63, 70)
    time.sleep(5)
    print("BEFORE ESC", live.ask(TALK)[:120], flush=True)
    # Esc does nothing while a person speaks, seen on 23 December 08:32. A player skips the line with E, and leaves with Esc at the answers.
    for pause in (1.2, .4, 1.5):  # in the middle of a line, then twice in a hurry
        live.key(0x45)
        time.sleep(pause)
        print("AFTER E", live.ask(TALK)[:110], flush=True)
    live.key(0x1B)
    time.sleep(2)
    alive = session.running()
    print("AFTER ESC, game", "ALIVE" if alive else "GONE", live.ask(TALK)[:120] if alive else "", flush=True)
    assert film.wait(40) == 0 and session.running(), "the game ended"
    live.still("left_" + who)


def prison(name):
    import king
    king.RUNS, king.WHO = RUNS, WHO
    king.launch(RUNS / name)
    from cases import scene
    scene.channel.wait(95)
    king.play(name)


def swap(into):
    import komp_dev_files as dev
    dev.PACK, dev.RECIPE, dev.FILES = PACK, "7adb21c33264", 750
    dev.CATALOG = PACK / "catalog.json"
    if into == "in":
        data = dev.GAME / "OblivionRemastered/Content/Dev/ObvData/Data"
        dev.install("author_archives", {data / n: (AUTHOR / n).read_bytes() for n in ("Oblivion - Voices1.bsa", "Oblivion - Voices2.bsa")}, {})
    else:
        dev.remove("author_archives")


def heard(name):
    voices.RUNS = RUNS
    voices.heard(name)
    ends(RUNS / name)


def ends(folder):
    """The last 2.5 s of the sound that was named have to lie in the recording where the whole sound puts them."""
    folder, rows, who, best = Path(folder), [], "", False
    for line in (folder / "heard.txt").read_text("utf-8").splitlines():
        if not line.startswith("   "):
            who, best = line.split(":")[0], True
            continue
        if not best:
            continue
        best = False
        parts = line.split()
        at, language, number = float(parts[2]), parts[4].lower(), line.split("(")[1].split(")")[0]
        sound = voices.samples(voices.WORK / f"sounds/{number}_{language}.wav")
        record = voices.samples(folder / (who + ".wav"))
        tail = sound[-20000:]
        got, where = voices.likeness(record, tail)
        due = at + (len(sound) - len(tail)) / 8000
        whole = got > .2 and abs(where - due) < .15
        rows.append(f"{who}: {language} {number} {parts[0]}, {len(sound) / 8000:.2f} s, tail {got:.3f} at {where:.2f} s, due {due:.2f} s · "
                    + ("WHOLE" if whole else "NOT HEARD TO THE END"))
    (folder / "ends.txt").write_text("\n".join(rows) + "\n", "utf-8")
    print("\n".join(rows), flush=True)


def before():
    run("start", "v0")
    run("cost", "v0")
    run("person", "v0", "adamus", 26)
    run("stop", "v0")
    run("heard", "v0")


def install():
    subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE.parent / "komp_switch.ps1"), "-Pack", str(PACK),
                    "-Expect", "7c3aec8f4fc7", "-Backup", str(RUNS / "to_voices"), "-Apply"], check=True, timeout=1500)


def talks():
    run("start", "v1")
    run("cost", "v1")
    for who, seconds in PEOPLE.items():
        run("person", "v1", who, seconds)
    # Nobody may be missing, a silent person is a case that did not run.
    silent = [who for who in PEOPLE if "\ttrue\t" not in (RUNS / "v1" / (who + ".txt")).read_text("utf-8")]
    print("SILENT", silent, flush=True)
    run("fight", "v1")
    run("stop", "v1")
    run("heard", "v1")


def new_game():
    name = "prison_" + time.strftime("%H%M")
    run("prison", name, limit=1500)
    run("stop", name)


def escape():
    name = "esc_" + time.strftime("%H%M")
    run("start", name)
    for who in ("claudius", "jastira", "adamus"):
        run("leave", name, who)
    run("stop", name)


def control():
    run("swap", "in")
    try:
        run("start", "v3")
        run("person", "v3", "adamus", 26)
        run("stop", "v3")
    finally:
        # Only a closed game gives its files back. With an open one: stop v3, then swap out by hand.
        if not session.running():
            run("swap", "out")
    run("heard", "v3")


def go(*names):
    wanted = names or STEPS
    assert set(wanted) <= {*STEPS, "escape"}, STEPS
    parts = dict(before=before, install=install, talks=talks, prison=new_game, control=control, escape=escape)
    with session.with_lock(WHO, "0.4.3 with the voices, V1 to V11: " + " ".join(wanted), 90):
        for name in (*STEPS, "escape"):
            if name in wanted:
                print(time.strftime("%H:%M:%S"), "=====", name, flush=True)
                parts[name]()
    print(time.strftime("%H:%M:%S"), "DONE", *wanted, flush=True)


if __name__ == "__main__":
    single = dict(go=go, start=start, cost=cost, person=person, leave=leave, fight=fight, prison=prison, swap=swap, heard=heard, ends=ends,
                  stop=lambda name: session.stop(RUNS / name))
    if len(sys.argv) < 2 or sys.argv[1] not in single:
        raise SystemExit(__doc__)
    single[sys.argv[1]](*sys.argv[2:])
