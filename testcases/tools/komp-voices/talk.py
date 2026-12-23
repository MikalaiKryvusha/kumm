"""Talks with placed people in a game that is already running, the same steps as voices.py go. TC_komp043, T9 and V2 to V7.

  talk.py <run folder> <people of voices.py with commas> [seconds]   recording with sound, subtitles
  talk.py heard <run folder>                                         which sound file each recording holds, without the game

[NOT-TESTED]
"""
from pathlib import Path
import subprocess
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import voices  # noqa: E402
from king import TALK  # noqa: E402

# What the line of a case needs before the talk.
BEFORE = {"mouth": ("set ArenaIC.Victory to 1", "set ArenaIC.combatant1 to 0"), "ilav": ("setstage DEAk01 10",)}
# A line that no talk offers: the person says the topic himself, as a script does it.
SAID = {"mouth": "ICAnnouncer"}


def talk(run, people, seconds=20):
    from cases import Combat
    live = Combat(run)
    live.ready()
    if not live.state.get("look_off"):
        live.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        live.keep(look_off=True)
    for name in people.split(","):
        for line in BEFORE.get(name, ()):
            live.console(line)
        live.place(voices.PEOPLE[name][0], 110)
        live.say(name, live.ask(voices.FREEZE, live.state["target"]))
        live.step(110, "front")
        live.first_person()
        live.say(name, live.look())
        video = live.record(name, seconds)
        sound = subprocess.Popen([str(voices.SOUND), str(live.pid), str(seconds), str(live.run / (name + ".wav"))])
        time.sleep(1)
        if name in SAID:
            live.console("prid " + live.state["target"])
            live.console("say " + SAID[name])
        else:
            live.track("head", "Actions/IA_Game_Actions_Activate", 90, 93, 100)
        lines, end = [], time.time() + seconds - 5
        while time.time() < end:
            time.sleep(1)
            row = live.ask(TALK)
            if row not in lines:
                lines.append(row)
        (live.run / (name + ".txt")).write_text("\n".join(lines), "utf-8")
        live.say(name, "TALK" if any(row.startswith("speaker") for row in lines) else "NO TALK, the person is not heard", lines[-1:])
        live.say(name, live.ask(voices.CLOSE))
        assert video.wait(30) == 0 and sound.wait(30) == 0, "no recording"
        time.sleep(3)  # the person stays near until the game has closed the subtitles, bug 274
        live.console("prid " + live.state["target"])
        live.console("disable")
        time.sleep(1)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    if sys.argv[1] == "heard":
        folder = Path(sys.argv[2]).resolve()
        voices.RUNS = folder.parent
        voices.heard(folder.name)
    else:
        talk(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:4]))
