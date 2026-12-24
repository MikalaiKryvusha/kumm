"""The separate transparent menu «Графика» of plan 166 in the game, cases of testcases/TC_komp_menu166.md. [TESTED in part: 24 December 2026, run m166a, look and cases · danger NOT-TESTED · testcases/reports/2026-12-24_komp046_menu.md]

  komp_menu166.py in <folder with the three package files>   the game is closed: package and scripts of the branch go over the installed ones, the old ones are kept with their digests
  komp_menu166.py out                                        the game is closed: everything back and compared
  komp_menu166.py put <run folder>                           the scripts of the branch once more, the module starts anew inside the open game
  komp_menu166.py look <run folder> [name]                   the page is opened, the button is pressed: one still of the page, one of the menu, one after the return. For work on the look
  komp_menu166.py cases <run folder>                         the order of Nikolai sentence by sentence, every state as numbers and as a still
  komp_menu166.py danger <run folder>                        a creature attacks while the menu is open, then the hero loses health

A Full edition from 0.4.2 on is installed. Works behind komp_hidden.py --join: no mouse and no key is used, the events of the widgets are called. A hand with a mouse, keys and a
gamepad is another proof. The page before the first press and after every return is read as one long text of all its places, sizes, opacities and visibilities: the two have to be equal.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE)]
import komp_view166 as V  # noqa: E402

BRANCH = KUMM / ".work/ft_transparent/github/mods/KrinikOblivionGraphics/Scripts"
PAKS = V.HOME.parents[6] / "OblivionRemastered/Content/Paks/~mods"
KEPT = KUMM / ".work/menu166/kept"
SCRIPTS = ("main.lua", "menu.lua")

FIND = r"""
 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m.IsInPlayerMenu and m:IsActivated() then menu=m end end
 local page for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and menu and valid(w.SettingsMenu) and w.SettingsMenu:GetAddress()==menu:GetAddress() then page=w end end
 if not menu or not page then return "no page" end
 local list=menu.PageSwitcher:GetSwitcher():GetActiveWidget():GetScrollBox()
 local rows={} for n=0,list:GetChildrenCount()-1 do rows[#rows+1]=list:GetChildAt(n) end
 local function class(w) return w:GetClass():GetFName():ToString() end
 local function cvar(w) return class(w)=="WBP_Modern_Settings_SliderWidget_C" and w.Slider.SettingData.CVAR:ToString() or "" end
 local box=menu.PageTitle:GetParent():GetParent():GetParent() local half=box:GetParent()
 local button,grass
 for _,w in ipairs(rows) do
  if class(w)=="WBP_Modern_Settings_ButtonWidget_C" and #w:GetSettingRow().ButtonProperties.Commands==0 then button=w end
  if cvar(w)=="grass.DensityScale" then grass=w end
 end
"""
# Everything the module may touch, one line a widget.
SNAP = FIND + r"""
 local out={}
 local function n(x) return ("%.3f"):format(x) end
 local function say(name,w)
  if not valid(w) then return end
  local t=w.RenderTransform
  local line=name.." vis="..w:GetVisibility().." op="..n(w:GetRenderOpacity()).." tr="..n(t.Translation.X)..","..n(t.Translation.Y)..","..n(t.Scale.X)..","..n(t.Scale.Y)..","..n(t.Angle).." pv="..n(w.RenderTransformPivot.X)..","..n(w.RenderTransformPivot.Y)
  local s=w.Slot
  if valid(s) and class(s)=="CanvasPanelSlot" then local o,a,l=s:GetOffsets(),s:GetAnchors(),s:GetAlignment()
   line=line.." at="..n(o.Left)..","..n(o.Top)..","..n(o.Right)..","..n(o.Bottom).." an="..n(a.Minimum.X)..","..n(a.Minimum.Y)..","..n(a.Maximum.X)..","..n(a.Maximum.Y).." al="..n(l.X)..","..n(l.Y) end
  out[#out+1]=line
 end
 say("menu",menu) say("header",page.modern_header) say("footer",page.modern_footer)
 for _,name in ipairs({"Header","PageIcon","PageTitle","SSDWarning","PageSwitcher","version","DetailsSwitcher","Footer","MainMenuBackground"}) do say(name,menu[name]) end
 say("half",half) say("box",box) for i=0,menu.MainMenuBackground:GetChildrenCount()-1 do say("ground "..i,menu.MainMenuBackground:GetChildAt(i)) end
 local keys=menu.Footer.BA_Box:GetParent() say("line",keys:GetChildAt(0)) say("dark",keys:GetParent():GetParent():GetChildAt(0))
 out[#out+1]="width="..n(box.WidthOverride).." lock="..tostring(menu.bIsSettingsLocked).." bar="..list.ScrollBarVisibility.." hints="..menu.Footer.BA_Box:GetChildrenCount()
 for i,w in ipairs(rows) do say(i.." "..class(w):sub(21,-9),w)
  local ok,plate=pcall(function() return w.WidgetTree.RootWidget:GetChildAt(0):GetChildAt(0) end) if ok and valid(plate) then say(i.." plate",plate) end
  local ok2,light=pcall(function() return w.FocusBackground end) if ok2 and valid(light) then out[#out+1]=i.." light op="..n(light:GetRenderOpacity()) end end
 local layer=FindFirstOf("VAltarUISubsystem"):GetPrimaryGameLayout()
 out[#out+1]="band="..n(layer.Blur:GetChildAt(0):GetChildAt(0):GetRenderOpacity()).." blur="..n(layer.Blur.BlurStrength)
 return table.concat(out,"\n")
"""
STATE = FIND + r"""
 local f=FindFirstOf("VFreezeInMenuSubsystem") local pc=controller()
 local shown,seen,lit=0,0,"-"
 for _,w in ipairs(rows) do if w:GetVisibility()~=1 then shown=shown+1 if w:GetRenderOpacity()>0.99 then seen=seen+1 end
  local ok,light=pcall(function() return w.FocusBackground end) if ok and valid(light) and light:GetVisibility()~=1 then lit=lit=="-" and (cvar(w)~="" and cvar(w) or class(w):sub(21,-9)) or lit.."+" end end end
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 return ("whole=%.2f rows=%d seen=%d grass=%.2f title=%.2f keys=%.2f bar=%d lit=%s left=%.0f scale=%.2f lock=%s value=%.2f engine=%.2f frozen=%s camera=%s water=%d dirty=%d"):format(
  menu:GetRenderOpacity(),shown,seen,grass:GetRenderOpacity(),menu.PageTitle:GetRenderOpacity(),menu.Footer:GetRenderOpacity(),list.ScrollBarVisibility,lit,half.Slot:GetOffsets().Left,
  half.RenderTransform.Scale.X,tostring(menu.bIsSettingsLocked),grass.Slider.SettingData.Value,k:GetConsoleVariableFloatValue("grass.DensityScale"),tostring(f:IsFreezing()),
  pc:GetViewTarget():GetFullName():find("Box") and "box" or "hero",k:GetConsoleVariableIntValue("r.Water.WaterMesh.Enabled"),#menu.ModifiedSettingWidgets)
"""
PRESS = FIND + r""" if not button then return "NO BUTTON" end
 button["BndEvt__WBP_Modern_VideoSettings_Button_SettingsButton_K2Node_ComponentBoundEvent_1_OnButtonClickedEvent__DelegateSignature"](button) return "pressed" """
BACK = FIND + r""" page:TriggerSettingsBackAction() return "back" """
RESET = FIND + r""" menu:TryResetCurrent() return "reset" """
NAMES = FIND + r""" local out={} for _,w in ipairs(rows) do if w:GetVisibility()~=1 then local c=class(w) out[#out+1]=c:find("Category") and "## ".."heading" or w:GetSettingRow().Name:ToString() end end return table.concat(out,"; ") """


class Menu(V.View):
    def state(self, case, label=None, **want):
        text = self.lua(STATE, "", label)
        got = dict(x.split("=", 1) for x in text.replace("OK ", "").split() if "=" in x)
        if want.pop("alone", False):
            want.update(seen="1", grass="1.00", title="0.00", keys="0.00", bar="2")
        if want.pop("open", False):
            want.update(whole="1.00", lock="true", frozen="false", camera="hero", water="1", scale="0.74", left="23")
        if want.pop("page", False):
            want.update(whole="1.00", lock="false", frozen="true", camera="box", scale="1.00", left="10")
        wrong = {k: (got.get(k), v) for k, v in want.items() if got.get(k) != v}
        self.bad += bool(wrong)
        print("FAIL" if wrong else "PASS", case, wrong or text[3:], flush=True)
        return got

    def snap(self, case, before=None):
        text = self.lua(SNAP)
        if before is not None:
            a, b = before.splitlines(), text.splitlines()
            wrong = [(x, y) for x, y in zip(a, b) if x != y] or ([(len(a), len(b))] if len(a) != len(b) else [])
            self.bad += bool(wrong)
            print("FAIL" if wrong else "PASS", case, f"{len(b)} widgets", "", flush=True)
            for x, y in wrong[:12]:
                print("   was", x, "\n   now", y)
        return text

    def page(self):
        if "no page" not in self.lua(V.QUIT):
            time.sleep(2.5)
        self.lua(V.OPEN)
        time.sleep(2.5)
        self.lua(V.PAGE, "3")
        time.sleep(1.5)

    def look(self, name="look"):
        self.page()
        self.still(name + "_page", 1920)
        before = self.snap("")
        print(self.lua(PRESS))
        time.sleep(2.2)
        self.state("the menu", open=True)
        print(self.lua(NAMES)[:900])
        self.still(name + "_menu", 3840)
        print(self.lua(BACK))
        time.sleep(1.6)
        self.state("the page again", page=True)
        self.snap("the page is the one of before", before)
        self.still(name + "_after", 1920)
        self.lua(V.QUIT)
        time.sleep(2)
        print(self.lua(V.WORLD))

    def core(self):
        said = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_menu_stack.py"), self.run.name], capture_output=True, text=True, encoding="utf8").stdout
        return said.splitlines()[-1].split("stack ['")[1].split("'")[0] if "stack ['" in said else said[-200:]

    def cases(self):
        self.page()
        own = self.state("M1 the page before the press", page=True)["value"]
        before = self.snap("")
        self.still("m1_page", 1920)
        for turn in (1, 2):
            print(self.lua(PRESS))
            time.sleep(2.2)
            self.state(f"M2.{turn} the button opens the menu, the world lives", open=True, lit="grass.DensityScale", title="1.00")
            self.still(f"m2_menu{turn}", 1920)
            if turn == 1:
                print(self.lua(V.TAKE))
                time.sleep(1.1)
                self.state("M3 the handle is taken, its row is alone", open=True, alone=True)
                self.lua(V.VALUE, "2.0")
                time.sleep(3.4)
                self.state("M3 held for more than 3 s, the world has the grass", open=True, alone=True, engine="2.00")
                self.still("m3_held", 1920)
                print(self.lua(V.LET))
                time.sleep(1.1)
                self.state("M4 let go, the menu is back", open=True, title="1.00", keys="1.00")
                self.lua(V.VALUE, "1.0")
                time.sleep(1.1)
                self.state("M5 a step, the row is alone", open=True, alone=True)
                time.sleep(.9)
                self.lua(V.VALUE, "1.05")
                time.sleep(2.2)
                self.state("M5 a further step after 2 s, 2.2 s later still alone", open=True, alone=True)
                time.sleep(2)
                self.state("M5 and back", open=True, title="1.00")  # the stand goes past the rounding of the module, 1.05 is 1.04 in the engine
                print(self.lua(RESET))
                time.sleep(1)
                self.state("M6 R gives the number of the game back", open=True, value="0.80", engine="0.80")
                self.lua(V.VALUE, "1.2")
                time.sleep(4.2)
            print(self.lua(BACK))
            time.sleep(1.6)
            self.state(f"M7.{turn} Escape leads to the page", page=True, value="1.20", engine="1.20")
            self.snap(f"M8.{turn} the page is the one of before", before)
            self.still(f"m7_after{turn}", 1920)
        text = self.lua(FIND + """ return "dirty "..tostring(#menu.ModifiedSettingWidgets) """)
        self.bad += "dirty 0" in text
        print("FAIL" if "dirty 0" in text else "PASS", "M9 the page knows of the change, «Применить изменения» has something to keep", text)
        print(self.lua(PRESS))
        time.sleep(2.2)
        self.lua(V.VALUE, own)
        time.sleep(4.5)
        print("M10 the window is closed out of the open menu", self.lua(CLOSE))
        time.sleep(3)
        text, stack = self.lua(V.WORLD), self.core()
        fine = "frozen=false camera=hero water=1" in text and stack in ("0", "0x0")
        self.bad += not fine
        print("PASS" if fine else "FAIL", "M10 the world runs, the stack of menus is empty", text, "stack", stack)
        self.page()
        self.snap("M11 a new window has the page as it was", before)
        self.lua(V.QUIT)
        time.sleep(2)
        print("cases failed:", self.bad)

    def danger(self, creature="0000C20D"):
        self.page()
        before = self.snap("")
        self.lua(PRESS)
        time.sleep(2.2)
        self.state("M12 calm, the menu is open", open=True)
        try:
            self.cmd(f"placeatme {creature} 1 300 0")
            for _ in range(60):
                time.sleep(.25)
                if "scale=0.74" not in self.lua(STATE):
                    break
            time.sleep(1.2)
            self.state("M12 attacked, the still page is there", page=True)
            self.snap("M12 and it is the one of before", before)
            self.still("m12_attacked", 1920)
        finally:
            self.lua(V.QUIT)
            time.sleep(2)
            print(self.lua(V.WORLD))
        print("danger failed:", self.bad)


CLOSE = """for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and w:IsActivated() then w:GetViewModelRef():RegisterCloseMenuHandler() return "closed" end end return "no window" """


def scripts():
    for name in SCRIPTS:
        (V.HOME / name).write_bytes((BRANCH / name).read_bytes().replace(b"\r\n", b"\n"))


def bring(folder):
    if (KEPT / "digests.json").exists():
        raise SystemExit("an earlier turn has not been brought back")
    KEPT.mkdir(parents=True, exist_ok=True)
    files = [V.HOME / "main.lua", *(PAKS / p.name for p in sorted(Path(folder).glob("*_P.*")))]
    assert len(files) == 4 and V.sha(files[0]) == V.RELEASED, "another module than build 11 is installed, or the package is not whole"
    for f in files:
        shutil.copy2(f, KEPT / f.name)
    (KEPT / "digests.json").write_text(json.dumps({str(f): V.sha(KEPT / f.name) for f in files}, indent=1))
    for f in files[1:]:
        f.write_bytes((Path(folder) / f.name).read_bytes())
    scripts()
    print("the package and the scripts of the branch are in", len(files))


def give():
    rows = json.loads((KEPT / "digests.json").read_text())
    for path, digest in rows.items():
        shutil.copy2(KEPT / Path(path).name, path)
        assert V.sha(Path(path)) == digest, path
    (V.HOME / "menu.lua").unlink(missing_ok=True)
    for f in KEPT.iterdir():
        f.unlink()
    print("PASS", len(rows), "files are back and equal")


if __name__ == "__main__":
    step, *rest = sys.argv[1:]
    if step == "in":
        bring(rest[0])
    elif step == "out":
        give()
    elif step == "put":
        scripts()
        Menu(Path(rest[0])).again()
    else:
        getattr(Menu(Path(rest[0])), step)(*rest[1:])
