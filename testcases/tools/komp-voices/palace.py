"""V2 and V6 of TC_komp043 in one game: the announcer of the Arena, then Sheogorath where he really stands. palace.py go <run>

The night before, a copy of Sheogorath placed at the lake opened the talk and said nothing. His own reference 00013641 stands in the cell
SENSCastleSheogorath, and the line of the case, SE08ObeliskTopic 00091351, has no condition at all (.work/komp043/sheo.py reads both from
Oblivion.esm). So the hero goes to him, talks by the key of a player, and then the line of the case is spoken as a script speaks it.
Every recording is compared with its sound file afterwards, heard.txt and ends.txt of the run. The pack with the voices has to be installed.
Trigger: by hand. Work: one start of the game, three recordings. [NOT-TESTED]
"""
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402
import queue043  # noqa: E402
import talk as talks  # noqa: E402
import voices  # noqa: E402
from king import TALK  # noqa: E402

HIM, CELL = "00013641", "SENSCastleSheogorath"
voices.PEOPLE["sheogorath_greets"] = ("00013640", "sheogorath_m")


def listen(live, name, seconds, begin):
    """Record picture and sound, let the talk begin, keep every subtitle, wait for silence."""
    video = live.record(name, seconds)
    sound = subprocess.Popen([str(voices.SOUND), str(live.pid), str(seconds), str(live.run / (name + ".wav"))])
    time.sleep(1)
    begin()
    lines, end = [], time.time() + seconds - 5
    while time.time() < end:
        time.sleep(1)
        row = live.ask(TALK)
        if row not in lines:
            lines.append(row)
    (live.run / (name + ".txt")).write_text("\n".join(lines), "utf-8")
    live.say(name, "TALK" if any(r.count("\t") > 2 and r.split("\t")[3] for r in lines) else "NO SUBTITLE", lines[-1:])
    live.still(name)
    assert video.wait(40) == 0 and sound.wait(40) == 0, "no recording"


def palace(run, travel=True):
    from cases import Combat
    live = Combat(run)
    if travel:
        live.console("coc " + CELL)
        # The remote refuses the console for about 45 s after a travel, 23 December 12:12, although looking around works before.
        time.sleep(50)
    talks.continued(live)
    live.ready()
    live.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
    live.keep(target=HIM, look_off=True)
    live.say("he", live.ask(voices.FREEZE, HIM))
    for side in ("front", "behind", "front"):
        live.step(110, side)
        time.sleep(.5)
        if float(live.look().split("distance=")[1].split()[0]) < 180:
            break
    else:
        raise RuntimeError("no room beside him")
    live.first_person()
    live.say(live.look())

    def spoken():
        live.console("prid " + HIM)
        live.console("say SE08ObeliskTopic")
    listen(live, "sheogorath", 24, spoken)
    listen(live, "sheogorath_greets", 34, lambda: live.track("head", "Actions/IA_Game_Actions_Activate", 90, 93, 100))


def go(name):
    folder = queue043.RUNS / name
    with session.with_lock(queue043.WHO, "V2 and V6 of 0.4.3: the announcer and Sheogorath", 20):
        queue043.start(name)
        for step in (lambda: talks.talk(folder, "mouth", 34), lambda: palace(folder)):
            try:
                step()
            except (AssertionError, RuntimeError, SystemExit, subprocess.SubprocessError) as error:
                session.say("STEP FAILED", type(error).__name__, error)
            if not session.running():
                session.say("THE GAME IS GONE")
                break
        session.stop(folder)
    voices.RUNS = queue043.RUNS
    voices.heard(name)
    queue043.ends(folder)


def greet(run, name, quests, seconds):
    """The way of a player: the quest has come to a stage at which he greets, the hero stands before him and presses the key of a talk."""
    from cases import Combat
    live = Combat(run)
    live.ask(voices.CLOSE)
    for one in quests.split(","):
        live.console(one.replace("+", " "))
        time.sleep(2)
        talks.continued(live)
    live.keep(target=HIM)
    live.ask(voices.FREEZE, HIM)
    live.step(110, "front")
    live.first_person()
    live.say(live.look())
    voices.PEOPLE[name] = voices.PEOPLE["sheogorath"]
    listen(live, name, int(seconds), lambda: live.track("head", "Actions/IA_Game_Actions_Activate", 90, 93, 100))


def quest(run, name, who, quests, topic, seconds):
    """A line belongs to a quest, and a person has nothing to say while that quest does not run: Sheogorath opened an empty talk on
    23 December 12:14, SE08 had not begun. So the quests are started first. `who` is a reference, or a base form to be placed."""
    from cases import Combat
    live = Combat(run)
    if who in voices.PEOPLE:
        live.place(voices.PEOPLE[who][0], 110)
        live.ask(voices.FREEZE, live.state["target"])
        live.step(110, "front")
        live.first_person()
        who = live.state["target"]
    for one in filter(None, quests.split(",")):
        live.console(one.replace("+", " "))
        time.sleep(1.5)
        talks.continued(live)

    def spoken():
        live.console("prid " + who)
        live.console("say " + topic)
    listen(live, name, int(seconds), spoken)
    record = voices.samples(live.run / (name + ".wav"))
    loud = [round(float((record[i:i + 8000] ** 2).mean() ** .5), 3) for i in range(0, len(record), 8000)]
    live.say(name, "loudness of every second", loud)


if __name__ == "__main__":
    if sys.argv[1] == "quest":
        quest(queue043.RUNS / sys.argv[2], *sys.argv[3:])
    elif sys.argv[1] == "greet":
        greet(queue043.RUNS / sys.argv[2], *sys.argv[3:])
    elif sys.argv[1] == "stay":  # the hero is in the palace already, the lock is held
        palace(queue043.RUNS / sys.argv[2], travel=False)
    else:
        go(sys.argv[2])
