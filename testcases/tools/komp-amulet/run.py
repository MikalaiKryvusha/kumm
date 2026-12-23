"""The amulet of the hero in the game: run.py go <run name> without|with [effects|after:<earlier run>]. Cases of testcases/TC_komp_amulet.md. Start it through komp_hidden.py. [NOT-TESTED]

`without` is the control: only watch.lua, so the fault of the game itself is seen. `with` adds the module. One start of the game each, the same steps.
`effects` shows the effects of effects.py after the cases, in the same game. main.lua of KrinikOblivionTweaks comes back byte for byte. Lock kumm-amulet. run.py stop <run name> finishes a run by hand.
"""
from pathlib import Path
import re
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[2]
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402

WORK = KUMM / ".work/amulet"
SCRIPTS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionTweaks/Scripts")
NEW = KUMM / ".work/ft_045/github/mods/KrinikOblivionTweaks/Scripts"  # main.lua of the branch: the released one loops on a second thread, bug 281
LOG = SCRIPTS.parents[2] / "UE4SS.log"
WHO = "kumm-amulet"
SAVES = KUMM / ".work/save276/overlay_clean"
AMULET = "0003802B"             # JewelryNecklace5Gold, a wide one that shows
NECRO = "000146C6"              # the amulet of the necromancer, a comment on the page of 5865 says it still sinks sometimes
# MiddleShirt08, LowerShirt06, UpperShirt02, MiddleShirt02, LowerShirt13, UpperShirt06: the stand takes the two whose numbers differ most.
SHIRTS = ("00064F77", "00028732", "0001C887", "0001C831", "0002C0F6", "00064FE5")
READ = """
 local p=controller():K2_GetPawn()
 local a,u=p.AmuletChildActorComponent.ChildActor,p.UpperBodyChildActorComponent.ChildActor
 if not valid(a) or not valid(u) then return "amulet "..tostring(valid(a)).." shirt "..tostring(valid(u)) end
 local want=p:GetSex()==1 and u.AmuletFemaleChestSnappingAlpha or u.AmuletChestSnappingAlpha
 return string.format("now %.3f want %.3f first=%s hidden=%s ignores=%s sex=%d shirt=%s",a.RootSkeletalMeshComponent:GetAnimInstance().ChestSnappingAlpha,want,
  tostring(p.bIsUsingFirstPersonMesh),tostring(u.bShouldHideAmulet),tostring(a.bIgnoreChestSnapping),p:GetSex(),u:GetClass():GetFName():ToString())
"""
# The camera before the chest of the hero, he stands still and does not turn with it.
FACE = """
 local pc=controller() local p=pc:K2_GetPawn()
 pc:SetIgnoreLookInput(true) pc.PlayerCameraManager:StopVanityCameraTimer()
 pc:SetControlRotation({Pitch=-8,Yaw=p:K2_GetActorRotation().Yaw+180,Roll=0}) return "from the front"
"""


class Run:
    def __init__(self, folder):
        from cases import Combat, VIEW
        self.g, self.view, self.bad, self.stills = Combat(folder), VIEW, [], 0
        self.g.no_idle_camera()

    def person(self, want):
        for _ in range(5):
            pov = int(re.search(r"pov (\d)", self.g.ask(self.view))[1])
            if pov == want:
                time.sleep(1.5)
                return
            self.g.press("Actions/IA_Game_Actions_TogglePOV", 1)
            time.sleep(1.5)
        raise AssertionError(f"no view {want}")

    def look(self, name, picture=True):
        answer = self.g.ask(READ)
        m = re.match(r"now ([\d.]+) want ([\d.]+)", answer)
        ok = bool(m) and abs(float(m[1]) - float(m[2])) < 1e-3
        session.say("PASS" if ok else "FAIL", name, answer)
        if not ok:
            self.bad.append(name)
        if picture and "first=false" in answer:
            self.g.ask(FACE)
            time.sleep(1.2)
            self.stills += 1
            self.g.still(f"{self.stills:02d}_{name.split()[0]}", 3840)

    def cases(self):
        g = self.g
        for line in ("tgm", "tcai", "set gamehour to 12", "set timescale to 0", f"player.additem {AMULET} 1", *(f"player.additem {s} 1" for s in SHIRTS)):
            g.console(line)
        self.person(1)
        shown = {}
        for shirt in SHIRTS:
            g.console("player.equipitem " + shirt)
            g.console("player.equipitem " + AMULET)
            time.sleep(2.5)
            answer = g.ask(READ)
            if "hidden=false" in answer:
                shown[shirt] = float(re.search(r"want ([0-9.]+)", answer)[1])
        session.say("shirts that show an amulet", shown)
        # In m3 both shirts wanted 0.900, so a number left over from one could not be told from the right one of the other.
        first = max(shown, key=shown.get)
        second = min(shown, key=shown.get)
        assert shown[first] - shown[second] > .1, "no two shirts want different numbers"
        shown = [first, second]
        g.console("player.equipitem " + shown[0])
        time.sleep(3)
        self.look("A1 a shirt put on under the amulet")
        g.console("player.unequipitem " + AMULET)
        time.sleep(2)
        g.console("player.equipitem " + AMULET)
        time.sleep(3)
        self.look("A2 the amulet put on")
        g.console("player.equipitem " + shown[1])
        time.sleep(3)
        self.look("A3 another shirt")
        self.person(0)
        self.look("A4a in the first person", False)
        self.person(1)
        self.look("A4 back from the first person")
        g.console("coc RobbersGlenCave")
        time.sleep(50)      # REMOTE.md: no command within 45 s of a travel
        self.person(1)
        self.look("A5 after a door into a cave")
        g.console("coc BrumaExterior")
        time.sleep(55)
        self.person(1)
        self.look("A6 after a travel into a town")
        time.sleep(60)      # people come and go, the cost of the module among them
        self.look("A7 a minute later", False)
        g.console(f"player.additem {NECRO} 1")
        g.console("player.equipitem " + NECRO)
        time.sleep(3)
        self.look("A10 the amulet of the necromancer")
        g.console("player.equipitem " + AMULET)
        time.sleep(2)
        sys.path.append(str(HERE.parent / "komp-souls"))
        from souls import Souls
        Souls.save(g)               # for A8, a start of its own: go <name> without after:<this run>
        self.result()

    def loaded(self):
        self.person(1)
        self.look("A8 a save made with the amulet on, after a new start")
        self.result()

    def result(self):
        session.say("RESULT", "all pass" if not self.bad else "FAILED: " + ", ".join(self.bad))


def restore(keep):
    main = SCRIPTS / "main.lua"
    if (keep / "main.lua").exists():
        shutil.copyfile(keep / "main.lua", main)
        session.say("main.lua back", main.read_bytes() == (keep / "main.lua").read_bytes())
    for name in ("KrinikAmulet.lua", "KrinikAmuletWatch.lua"):
        (SCRIPTS / name).unlink(missing_ok=True)


def go(name, mode, more=""):
    folder, keep = WORK / "runs" / name, WORK / "his"
    assert mode in ("with", "without") and not folder.exists()
    keep.mkdir(parents=True, exist_ok=True)
    with session.with_lock(WHO, f"the amulet of the hero, {mode} the module", 14):
        main = SCRIPTS / "main.lua"
        assert not (SCRIPTS / "KrinikAmulet.lua").exists(), "the module is installed already"
        shutil.copyfile(main, keep / "main.lua")
        try:
            shutil.copyfile(HERE / "watch.lua", SCRIPTS / "KrinikAmuletWatch.lua")
            if mode == "with":
                shutil.copyfile(NEW / "KrinikAmulet.lua", SCRIPTS / "KrinikAmulet.lua")
            # watch.lua loads the module itself, it times its callbacks.
            ours = (NEW / "main.lua").read_bytes().replace(b'require("KrinikAmulet")', b"")
            main.write_bytes(ours + f'\nAMULET_FIX = {"true" if mode == "with" else "false"}\nrequire("KrinikAmuletWatch")\n'.encode())
            before = more[6:] if more.startswith("after:") else ""
            session.start(folder, WHO, WORK / "runs" / before / "after/SaveGames" if before else SAVES)
            run = Run(folder)
            run.loaded() if before else run.cases()
            if more == "effects":
                import effects
                effects.show(run.g, session.say)
        finally:
            lines = [x for x in LOG.read_text("utf8", "replace").splitlines() if "[AmuletWatch]" in x or "amulet: " in x or "KrinikAmulet" in x]
            (WORK / f"{name}.log").write_text("\n".join(lines), "utf8")
            session.say(len(lines), "lines of the log in", f"{name}.log")
            session.stop(folder)
            restore(keep)


if __name__ == "__main__":
    if sys.argv[1] == "go":
        go(*sys.argv[2:5])
    else:
        session.stop(WORK / "runs" / sys.argv[2])
        restore(WORK / "his")
