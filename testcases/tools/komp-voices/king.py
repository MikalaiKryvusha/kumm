"""The prison of a new game with every line played to its end: the Emperor speaks, nobody clicks him away. KUMM voice notes.

  king.py go <run> [<folder with test containers>]   lock, containers in, the game, a new game, the whole scene, quit, containers out
  king.py play <run>                                 the scene alone, the game waits at its title screen and the lock is held
  king.py stop <run> [<folder>]                      the same end by hand after a failure
  king.py lines <run>                                what was said and when, from <run>/talk.tsv

[OWNER] 22 December 2026 22:52 Minsk, verbatim in ideas/oblivion/russian-voice-coverage.md: he listens to the king and watches the
lips, no line is skipped. So nothing here calls the skip function of the menu. An answer is given only when the menu offers
answers and the speech has been silent for ANSWER_AFTER seconds. The game writes new saves, komp_run.ps1 takes them away. [NOT-TESTED]
"""
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "komp-combat")]
ROOT = HERE.parents[2]
RUNS = ROOT / ".work/voice_lipsync/runs"
SOUND = ROOT / ".work/voice_lipsync/bin/game_sound.exe"
MODS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/~mods")
WHO = "kumm-voices"
MOVIE, PRISON, ANSWER_AFTER = 260, 480, 2.5
TALK = """
 local vm=FindFirstOf("VDialogueMenuViewModel") if not valid(vm) then return "none" end
 local out={}
 vm.Responses:ForEach(function(_,e) local r=e:get() out[#out+1]=r.ResponseID.."="..r.ResponseText:ToString() end)
 return "speaker\\t"..vm.SpeakerName:ToString().."\\t"..tostring(vm.bSubtitleVisibility).."\\t"..vm.Subtitle:ToString():gsub("[\\r\\n\\t]+"," ").."\\t"..table.concat(out," / ")
"""
# arg: the ResponseID as TALK prints it. The game wants the place of the answer in the list, counted from 0: SendClickTopic of WBP_ModernMenu_Dialog sends its TopicIndex.
# An ID went in here until 25 December 2026, 106 of six answers. The game drops such a number and says nothing, so nobody was ever asked, run guild202439.
ANSWER = """
 local vm=FindFirstOf("VDialogueMenuViewModel") if not valid(vm) then return "none" end
 local n,at=0,nil
 vm.Responses:ForEach(function(_,e) if tostring(e:get().ResponseID)==arg then at=n end n=n+1 end)
 if not at then return "no answer "..arg end
 vm:RegisterSendClickedResponse(at) return "answered "..arg..", line "..at
"""
NAME = """
 local m=FindFirstOf("WBP_Modern_CharacterCreationMenu_C") if not valid(m) or not m:IsVisible() then return "no editor" end
 local vm=m.VRaceSexMenuViewModel vm:SetCurrentName(FText(arg)) return "name "..vm:GetCurrentName():ToString()
"""
DONE = """
 local m=FindFirstOf("WBP_Modern_CharacterCreationMenu_C") if not valid(m) or not m:IsVisible() then return "no editor" end
 m.VRaceSexMenuViewModel:RegisterSendDoneButtonHandler() return "done sent"
"""
WHERE = """
 local pc=controller() local p=pc:K2_GetPawn() local l=p:K2_GetActorLocation() local who={}
 for _,a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and a~=p then local b=a:K2_GetActorLocation() local d=math.sqrt((b.X-l.X)^2+(b.Y-l.Y)^2+(b.Z-l.Z)^2)
   if d<1500 then who[#who+1]=a:GetFName():ToString()..("@%.0f"):format(d) end end
 end
 return ("%.0f %.0f %.0f | "):format(l.X,l.Y,l.Z)..table.concat(who," ")
"""
# Read in the scripts of Oblivion.esm on 23 December 2026. Valen Dreth begins when the hero is closer than 610 units to
# CGValenDrethTauntMarker, and the hero starts 619 away: without a step nobody ever speaks. The guards open the door only when he stands
# in CGTriggerZoneCell by the window (stage 13 to 14). He looks at the grate from the start, so half a second of W wakes Dreth and three
# times 0.9 s of S lead to the window, as a player goes. A teleport to the middle of that trigger puts him behind the wall, he dies.
# [TESTED: 2026-12-23 08:10 · testcases/reports/2026-12-23_komp043_prison.md]
GUARDS_NEAR = 900
NEAREST = """
 local p=controller():K2_GetPawn() local l=p:K2_GetActorLocation() local best=99999
 for _,a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and a~=p and not a:GetFName():ToString():find("ValenDreth") then local b=a:K2_GetActorLocation() best=math.min(best,math.sqrt((b.X-l.X)^2+(b.Y-l.Y)^2+(b.Z-l.Z)^2)) end
 end
 return ("%.0f"):format(best)
"""


def containers(folder, into):
    """The test containers of a run go into the closed game and come out of it, by name."""
    for source in sorted(Path(folder).glob("KOMP_TEST_*")) if folder else []:
        target = MODS / source.name
        if into:
            assert not target.exists(), target
            shutil.copyfile(source, target)
        elif target.exists():
            target.unlink()
        print("in " if into else "out", source.name, flush=True)


def both(live, label, seconds):
    video = live.record(label, seconds)
    return video, subprocess.Popen([str(SOUND), str(live.pid), str(seconds), str(live.run / (label + ".wav"))])


def listen(live, seconds, until=None):
    """Writes every change of speaker, line or answers with the time since the start of the recording. Answers when asked.
    Steps back to the window once somebody has come to the door."""
    begin, last, since, looked, back = time.time(), None, time.time(), 0, False
    with (live.run / "talk.tsv").open("a", encoding="utf-8") as log:
        while time.time() - begin < seconds:
            row = live.ask(TALK)
            now = time.time()
            if not back and now - looked > 3:
                looked = now
                if int(live.ask(NEAREST)) < GUARDS_NEAR:
                    back = True
                    live.say("the guards are here")
                    for _ in range(3):
                        live.key(0x53, .9)
                        time.sleep(.3)
                    live.still("guards")
            if row != last:
                log.write(f"{now - begin:.1f}\t{row}\n")
                log.flush()
                print(f"{now - begin:6.1f} {row[:170]}", flush=True)
                last, since = row, now
            parts = row.split("\t")
            if len(parts) > 4 and parts[4].strip() and now - since > ANSWER_AFTER:
                first = parts[4].split(" / ")[0].split("=")[0]
                live.say(live.ask(ANSWER, first))
                since = now
            if until and until(row):
                return
            time.sleep(.4)


def launch(folder):
    """komp_run.ps1 without komp_enter.py: the title screen is as far as this goes."""
    import komp_session as session
    if session.running() or folder.exists():
        raise SystemExit("the game runs or the run name is taken")
    folder.parent.mkdir(parents=True, exist_ok=True)
    output = folder.with_suffix(".out.txt")
    with output.open("wb") as f:
        guard = subprocess.Popen(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE.parent / "komp_run.ps1"), "-Name", folder.name,
                                  "-Who", WHO, "-Out", folder.parent.as_posix()], stdout=f, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    for _ in range(120):
        if (folder / "game.txt").exists() and (folder / "game.txt").read_text().strip():
            return
        if guard.poll() is not None:
            raise SystemExit("no start: " + output.read_text("utf8", "replace"))
        time.sleep(1)
    raise SystemExit("no game")


def go(run, folder=None):
    import komp_session as session
    from cases import scene
    with session.with_lock(WHO, "the Emperor in the prison, a whole new game start", 25):
        containers(folder, True)
        launch(RUNS / run)
        scene.channel.wait(95)
        play(run)
        finish(run, folder)
    session.say("DONE")


def play(run):
    """From the title screen of a running game to the end of the scene. The lock is held."""
    from cases import Combat, scene
    from komp_enter import wait
    with (RUNS / run / "played.txt").open("w") as _:
        live = Combat(RUNS / run)
        wait("TitleScreen")
        opened = scene.channel.log.stat().st_size
        for action, line, pause in (("titleclick", "", 5), ("newgame", "", 3), ("message", "Начать новую игру", 1)):
            live.say(action, scene.send(action, line)[:80])
            time.sleep(pause)
        movie = both(live, "movie", MOVIE)
        # Bug 274: the editor is visible about 2 s before it is ready. A name written in between probably ended the game.
        with scene.channel.log.open("rb") as f:
            for _ in range(MOVIE + 90):
                f.seek(opened)
                if b"Character editor ready" in f.read():
                    break
                time.sleep(1)
            else:
                raise SystemExit("the editor never became ready")
        time.sleep(4)
        for _ in range(60):
            answer = live.ask(NAME, "Криник")
            if answer != "no editor":
                break
            time.sleep(1)
        live.say(answer)
        live.still("editor")
        assert all(p.wait(MOVIE + 60) == 0 for p in movie), "no recording of the movie"
        live.say(live.ask(DONE))
        time.sleep(2)
        live.say("asks", scene.send("message", "")[:120])
        live.still("after_done")
        # An empty text only reads the question. On 23 December the race question stayed open for eight minutes, no prison came.
        scene.send("message", "Вы уверены, что хотите выбрать")
        prison = both(live, "prison", PRISON)
        time.sleep(6)  # the editor closes
        live.key(0x57, .5)
        live.say(live.ask(WHERE))
        listen(live, PRISON - 10)
        assert all(p.wait(60) == 0 for p in prison), "no recording of the prison"


def finish(run, folder=None):
    import komp_session as session
    session.stop(RUNS / run)
    containers(folder, False)


def stop(run, folder=None):
    import komp_session as session
    finish(run, folder)
    subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)


def lines(run):
    print((RUNS / run / "talk.tsv").read_text("utf-8"))


if __name__ == "__main__":
    commands = {"go": go, "play": play, "stop": stop, "lines": lines}
    if len(sys.argv) < 3 or sys.argv[1] not in commands:
        raise SystemExit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
