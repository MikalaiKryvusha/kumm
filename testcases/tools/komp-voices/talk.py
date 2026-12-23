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
BEFORE = {"adamus": ("stopquest NQDGuard", "startquest ImperialLegionDialogue"),  # the common lines of the guards rank above his own
          "mouth": ("set ArenaIC.Victory to 1", "set ArenaIC.combatant1 to 0"), "ilav": ("setstage DEAk01 10",)}
# A line that no talk offers: the person says the topic himself, as a script does it.
SAID = {"mouth": "ICAnnouncer"}

# `prid` and `disable` do not reach a placed person: on 23 December ten of them stood at the shore, the hero had no room in front of the
# next one and pressed Activate at a neighbour. So whoever has spoken is moved out of the way. His movement is off, he stays there.
AWAY = """
 local n=0
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and (("%08x"):format(o.FormIDInstance)==arg or arg=="all" and o.FormIDInstance>=0xff000000) then
    local t=p:K2_GetActorLocation() n=n+1
    p.CharacterMovement:StopMovementImmediately() p.CharacterMovement:DisableMovement()
    p:K2_TeleportTo({X=t.X+n*400,Y=t.Y,Z=t.Z+9000},p:K2_GetActorRotation())
   end
  end
 end
 return n.." moved away"
"""
# The window of a new quest stops the world. Its second button is «Continue».
CONTINUE = """
 for _,b in ipairs(FindAllOf("WBP_ModernMenu_Quest_Popup_C") or {}) do if valid(b) and b:IsVisible() then return "quest window" end end
 return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())
"""


def continued(live):
    """Click through the windows of new quests, the taller one has its button lower."""
    for y in (595, 661, 628, 595):
        if live.ask(CONTINUE) == "false":
            return
        live.click(1059 * 2.4, y * 2.4)
        time.sleep(1.5)
    raise RuntimeError("a window stays open")


def talk(run, people, seconds=20):
    from cases import Combat
    live = Combat(run)
    continued(live)
    live.ready()
    if not live.state.get("look_off"):
        live.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        live.keep(look_off=True)
    for name in people.split(","):
        for line in BEFORE.get(name, ()):
            live.console(line)
            time.sleep(1.5)
            continued(live)
        live.place(voices.PEOPLE[name][0], 110)
        live.say(name, live.ask(voices.FREEZE, live.state["target"]))
        # A teleport into water, a slope or a neighbour does nothing and says nothing, so the distance is read after it.
        for side in ("front", "behind", "front"):
            live.step(110, side)
            time.sleep(.5)
            if float(live.look().split("distance=")[1].split()[0]) < 180:
                break
        else:
            raise RuntimeError("no room beside " + name)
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
        live.say(name, "TALK" if any(row.count("\t") > 2 and row.split("\t")[3] for row in lines) else "NO TALK, the person is not heard", lines[-1:])
        # The game ended on 23 December 04:42 when the menu was closed in the middle of a line (bug 274, the same three addresses as on the 22nd).
        quiet = 0
        for _ in range(90):
            row = live.ask(TALK).split("\t")
            quiet = quiet + 1 if len(row) < 3 or row[2] != "true" else 0
            if quiet >= 3:
                break
            time.sleep(1)
        live.say(name, live.ask(voices.CLOSE))
        assert video.wait(30) == 0 and sound.wait(30) == 0, "no recording"
        time.sleep(3)  # the person stays near until the game has closed the subtitles, bug 274
        live.say(live.ask(AWAY, live.state["target"]))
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
