"""The transparent settings of graphics in the open game, cases V1 to V8, V11 and V17 of TC_komp_transparent166.md.
[TESTED: 24 December 2026, runs r8a and r9a, cases V1 to V8 · NOT-TESTED: visits, danger]

  komp_view166.py put <run folder>     the module of the branch goes over the installed one and starts anew inside the running game, no restart of the game
  komp_view166.py cases <run folder>   the page is opened, a row is taken, let go, stepped, by the events of the game itself: every state as numbers and as a still
  komp_view166.py visits <run folder> [n]   the page is opened and closed n times, 8: each time the camera is the one of the hero and the water is there, V17
  komp_view166.py danger <run folder> [creature]   a creature attacks while the page is open, then the hero loses health: the world has to stand, V11
  komp_view166.py take [run folder]    the released files are back and compared, with a run folder the module starts anew too. Also with the game closed

Works behind komp_hidden.py --join: no mouse and no key is used. What a hand does is another proof, on a free screen. The hero stands outside by day, no enemy near.
The caller holds the lock of the game. The branch: KUMM .work/ft_transparent/github, another one by KOMP_VIEW_BRANCH.
"""
import hashlib
import os
from pathlib import Path
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE)]
from komp_options import Options, OPEN  # noqa: E402

BRANCH = Path(os.environ.get("KOMP_VIEW_BRANCH", KUMM / ".work/ft_transparent/github")) / "mods/KrinikOblivionGraphics/Scripts"
HOME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionGraphics/Scripts")
KEPT = KUMM / ".work/view166/kept"
RELEASED = "481cfbc08f7d4d6edaef7c527ffd0fd82ba6d3c9f92f30c8992b0f5f6076aae1"  # main.lua of build 11, packs 0.4.2 to 0.4.5
GRASS = "grass.DensityScale"
FIND = r"""
 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m:IsVisible() then menu=m end end
 local row,rows=nil,{}
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_SliderWidget_C") or {}) do
  if valid(w) and valid(w:GetParent()) then
   rows[#rows+1]=w
   if w.Slider.SettingData.CVAR:ToString()=="grass.DensityScale" then row=w end
  end
 end
"""
STATE = FIND + r"""
 if not menu then return "no page" end
 local p=FindFirstOf("WBP_ModernMenu_Player_C") local list=row:GetParent()
 local seen,gone=0,0
 for i=0,list:GetChildrenCount()-1 do local c=list:GetChildAt(i) if c:GetAddress()~=row:GetAddress() then if c:GetRenderOpacity()>0.99 then seen=seen+1 elseif c:GetRenderOpacity()<0.01 then gone=gone+1 end end end
 local f=FindFirstOf("VFreezeInMenuSubsystem")
 local pc=controller() local seen_by,hero=pc.PlayerCameraManager:GetCameraLocation(),pc:K2_GetPawn():K2_GetActorLocation()
 local far=math.sqrt((seen_by.X-hero.X)^2+(seen_by.Y-hero.Y)^2+(seen_by.Z-hero.Z)^2)
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local place=(" camera=%s water=%d enemies=%d health=%d"):format(far<1500 and "hero" or "box",k:GetConsoleVariableIntValue("r.Water.WaterMesh.Enabled"),#pc.HostileAIs,
  pc:K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(8))
 return ("row=%.2f others=%d seen=%d gone=%d header=%.2f footer=%.2f right=%.2f bar=%d locked=%s value=%.2f frozen=%s"):format(row:GetRenderOpacity(),list:GetChildrenCount()-1,seen,gone,
  p.modern_header:GetRenderOpacity(),p.modern_footer:GetRenderOpacity(),menu.DetailsSwitcher:GetRenderOpacity(),list.ScrollBarVisibility,tostring(menu.bIsSettingsLocked),row.Slider.SettingData.Value,tostring(f:IsFreezing()))..place
"""
WORLD = """local pc=controller() local a,b=pc.PlayerCameraManager:GetCameraLocation(),pc:K2_GetPawn():K2_GetActorLocation()
 local far=math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2)
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 return ("frozen=%s camera=%s water=%d"):format(tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()),far<1500 and "hero" or "box",k:GetConsoleVariableIntValue("r.Water.WaterMesh.Enabled"))
"""
PAGE = FIND + r""" if not menu then return "no page" end menu:NavigateToPage(tonumber(arg)) return "page "..arg"""
LIGHT = FIND + r""" row:OnFocus() row:GetParent():ScrollWidgetIntoView(row,false,2,0) return "lit """ + "\""
TAKE = FIND + r""" row.Slider["BndEvt__WBP_Modern_Settings_Slider_Slider_K2Node_ComponentBoundEvent_3_OnMouseCaptureBeginEvent__DelegateSignature"](row.Slider) return "taken" """
LET = FIND + r""" row.Slider["BndEvt__WBP_Modern_HorizontalSlider_Slider_K2Node_ComponentBoundEvent_1_OnMouseCaptureEndEvent__DelegateSignature"](row.Slider) return "let go" """
VALUE = FIND + r""" row:ApplyNewValue(tonumber(arg),false,false) row.Slider:SetValue(tonumber(arg)) return "value "..arg"""
ESCAPE = FIND + r""" local p=FindFirstOf("WBP_ModernMenu_Player_C") local v={} p:TriggerSettingsBackAction() return "back action" """
# The numbers of the player come back before the page is left, so the game asks nothing. A question that is open already gets the answer «Сбросить».
QUIT = FIND + r""" if not menu then return "no page" end
 if valid(menu.CurrentSettingsValidationPopup) then menu:CloseSettingsValidationPopup(1,true,false,0) return "question answered, quit" end
 menu:RevertAllSettings() menu:TryQuit() return "quit" """


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class View(Options):
    bad = 0

    def lua(self, body, arg="", label=None):
        """A fault inside an action would block the channel until the game exits, so it comes back as a text."""
        text = super().lua("local ok,v=pcall(function()" + chr(10) + body + chr(10) + "end) return ok and tostring(v) or 'FAULT '..tostring(v)", arg, label)
        if "FAULT" in text:
            print("FAULT", text[:300], flush=True)
        return text

    def again(self):
        """The module starts anew inside the game, its lines of the log tell whether it liked it."""
        log = HOME.parents[2] / "UE4SS.log"
        size = log.stat().st_size
        print(self.lua('RestartMod("KrinikOblivionGraphics") return "queued"'))
        time.sleep(2)
        with log.open("rb") as f:
            f.seek(size)
            for line in f.read().decode("utf-8", "replace").splitlines():
                if "Graphics" in line or "rror" in line:
                    print("  log", line[:260])

    def look(self, case, label, **want):
        text = self.lua(STATE, "", label)
        got = dict(x.split("=", 1) for x in text.replace("OK ", "").split() if "=" in x)
        if want.pop("rest", False):  # everything but the row
            want.update(gone="0", header="1.00", footer="1.00", right="1.00", locked="false", frozen="false", camera="hero", water="1")
        if want.pop("away", False):
            want.update(gone=got.get("others"), seen="0", row="1.00", header="0.00", footer="0.00", right="0.00", bar="2", locked="true", frozen="false", camera="hero", water="1")
        wrong = {k: (got.get(k), v) for k, v in want.items() if got.get(k) != v}
        self.bad += bool(wrong)
        print("FAIL" if wrong else "PASS", case, wrong or text[3:], flush=True)

    def cases(self):
        if "no page" not in self.lua(QUIT):  # left open by a run before
            time.sleep(2.5)
        self.lua(OPEN)
        time.sleep(2.5)
        print(self.lua(PAGE, "3"))
        time.sleep(1.5)
        print(self.lua(LIGHT))
        time.sleep(.6)
        own = float(self.lua(STATE).split("value=")[1].split()[0])
        self.look("the page at rest", "v0", rest=True)
        self.still("v0_rest", 1920)
        try:
            print(self.lua(TAKE))
            time.sleep(.8)
            self.look("V1 taken", "v1", away=True)
            for value in (0.2, 2.0):
                self.lua(VALUE, str(value))
                time.sleep(1.5)
                self.still(f"v1_held_{value}", 1920)
            print(self.lua(LET))
            time.sleep(.8)
            self.look("V2 let go", "v2", rest=True)
            self.still("v2_back", 1920)
            self.lua(VALUE, "1.0")
            time.sleep(.8)
            self.look("V3 one step", "v3", away=True)
            time.sleep(1.2)
            self.lua(VALUE, "1.05")
            time.sleep(2.2)
            self.look("V4 a second step two seconds later, 2.2 s on", "v4", away=True)
            time.sleep(1.6)
            self.look("V4 and back", "v4b", rest=True)
            self.lua(VALUE, "1.1")
            time.sleep(.6)
            print(self.lua(ESCAPE))
            time.sleep(.6)
            self.look("V6 the page is still there after the back action", "v6")
            time.sleep(3)
            self.look("V6 and whole", "v6b", rest=True)
            self.lua(VALUE, "0.9")
            time.sleep(.15)
            print(self.lua(PAGE, "2"))
            time.sleep(1.5)
            self.look("V8 the page of the sound in the middle of a fade, the world stands", "v8a", frozen="true", locked="false", camera="box")
            self.still("v8_sound", 1920)
            print(self.lua(PAGE, "3"))
            time.sleep(1)
            self.look("V8 and back to graphics", "v8", rest=True)
        finally:
            self.lua(LIGHT)
            self.lua(VALUE, str(own))
            time.sleep(4)
            print(self.lua(QUIT))
            time.sleep(2)
            text = self.lua(WORLD)
            gone = self.lua(STATE)
            fine = "frozen=false camera=hero water=1" in text and "no page" in gone
            self.bad += not fine
            print("PASS" if fine else "FAIL", "the page is closed and the world runs", text, gone[:60])
            self.still("v9_world", 1920)
        print("cases failed:", self.bad)

    def visits(self, times=8):
        """The window opens at the page of the last visit, and the camera of the game comes when its picture is ready. One visit proves nothing."""
        for i in range(1, times + 1):
            self.lua(OPEN)
            time.sleep(2.5)
            if i == 1:
                self.lua(PAGE, "3")
                time.sleep(1.5)
            self.look(f"V17 visit {i}", f"visit{i}", rest=True)
            self.still(f"visit{i}", 1280)
            if i % 2 == 0:  # away and back inside one visit
                self.lua(PAGE, "2")
                time.sleep(.1 * i)
                self.lua(PAGE, "3")
                time.sleep(1.5)
                self.look(f"V17 visit {i}, sound and back after {.1 * i:.1f} s", f"visit{i}b", rest=True)
            self.lua(QUIT)
            time.sleep(2)
            text = self.lua(WORLD)
            fine = "frozen=false camera=hero water=1" in text
            self.bad += not fine
            print("PASS" if fine else "FAIL", f"V17 the world after visit {i}", text, flush=True)
        print("visits failed:", self.bad)

    def danger(self, creature="0000C20D"):
        """The caller has the hero unhurt (tgm) and the creatures free (no tcai). The new one is disabled afterwards."""
        self.lua(OPEN)
        time.sleep(2.5)
        self.lua(PAGE, "3")
        time.sleep(1.5)
        self.look("V11 calm, the world lives", "d0", rest=True, enemies="0")
        try:
            self.cmd(f"placeatme {creature} 1 300 0")
            for _ in range(60):
                time.sleep(.25)
                text = self.lua(STATE)
                if "enemies=0" not in text:
                    break
            time.sleep(1)
            self.look("V11 attacked, the world stands and the menu is whole", "d1", frozen="true", camera="box", gone="0", header="1.00", locked="false")
            self.still("d1_attacked", 1920)
        finally:
            self.lua(QUIT)
            time.sleep(2)
            print(self.lua(WORLD), flush=True)
        print("danger failed:", self.bad)


def put(run):
    assert sha(HOME / "main.lua") == RELEASED or (KEPT / "main.lua").exists(), "another module than build 11 is installed"
    KEPT.mkdir(parents=True, exist_ok=True)
    if not (KEPT / "main.lua").exists():
        shutil.copy2(HOME / "main.lua", KEPT / "main.lua")
    for name in ("view.lua", "main.lua"):
        (HOME / name).write_bytes((BRANCH / name).read_bytes().replace(b"\r\n", b"\n"))
    View(run).again()


def take(run=None):
    if (KEPT / "main.lua").exists():
        shutil.copy2(KEPT / "main.lua", HOME / "main.lua")
        (HOME / "view.lua").unlink(missing_ok=True)
        (KEPT / "main.lua").unlink()
    fine = sha(HOME / "main.lua") == RELEASED and sorted(p.name for p in HOME.iterdir()) == ["main.lua"]
    if run:
        View(run).again()
    print("PASS" if fine else "FAIL", "the released module is back")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("put", "cases", "visits", "danger", "take"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "cases":
        View(sys.argv[2]).cases()
    elif sys.argv[1] == "visits":
        View(sys.argv[2]).visits(*map(int, sys.argv[3:4]))
    elif sys.argv[1] == "danger":
        View(sys.argv[2]).danger(*sys.argv[3:4])
    else:
        {"put": put, "take": take}[sys.argv[1]](*sys.argv[2:3])
