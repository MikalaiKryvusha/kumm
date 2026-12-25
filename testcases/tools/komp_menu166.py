"""The separate transparent menu «Графика» of plan 166 in the game, cases of testcases/TC_komp_menu166.md. [TESTED: 24 December 2026, runs g3 to g10, every case but a fight that is under way · testcases/reports/2026-12-24_komp046_menu_hand.md]

  komp_menu166.py in <folder with the three package files>   the game is closed: package and scripts of the branch go over the installed ones, the old ones are kept with their digests
  komp_menu166.py out                                        the game is closed: everything back and compared
  komp_menu166.py scripts [timed]                            the game is closed: the scripts of the branch once more over the installed ones. There is no way to change them in the open
                                                             game: a restart of the module leaves its hooks on blueprints behind and the game falls, two of eight, 24 December
  komp_menu166.py look <run folder> [name]                   the page is opened, the button is pressed: one still of the page, one of the menu, one after the return. For work on the look
  komp_menu166.py cases <run folder>                         the order of Nikolai sentence by sentence, every state as numbers and as a still
  komp_menu166.py reset <run folder> [short]                 M6: what the game does at R, line by line, then R on every slider, in the menu and on the page: the numbers have to be equal. short: the grass in the menu alone
  komp_menu166.py keys <run folder>                          M14: every action of the page is given to the game while the menu is open
  komp_menu166.py early <run folder>                         M17: Escape while the row is alone, on the way in and twice at once
  komp_menu166.py lost <run folder>                          M25: the handle is held and nobody tells of its end. Escape, a further pull, a late end, Escape. Red on the menu of 0.4.6
  komp_menu166.py ways <run folder>                          M15: every way out of the window after the menu, the stack of menus of the old core is read each time
  komp_menu166.py fight <run folder>                         M12, M13: a creature attacks behind the open menu, then the button is pressed in the fight. The hero is unhurt (tgm) and nobody
                                                             moves (tcai, tai) before and after it
  komp_menu166.py death <run folder> <slot>                  M13b: the hero dies behind the menu, the save is loaded, the next window. The last case of a start
  komp_menu166.py size <run folder> <w> <h>                  M19: the menu in a window of that size, two stills, then 3840 x 2160 again
  komp_menu166.py cost <run folder>                          the frames of the world, of the open menu and of steps in it, and what the scripts of the module take of them
  komp_menu166.py water <run folder>                         M24: the switch «Трассировка лучей в воде» in the menu over the living world, the levels of reflection quality and the
                                                             light by rays beside it, R, and the way out without «Применить изменения». His own settings have the water on
  komp_menu166.py title <run name> [ru|en]                   M16: a start of its own up to the title menu, the lock is held, the game is closed
KOMP_MENU_SCRIPTS=<folder> puts other scripts than those of the branch.

A Full edition from 0.4.2 on is installed. Works behind komp_hidden.py --join: no mouse and no key is used, the events of the widgets are called. A hand with a mouse, keys and a
gamepad is another proof. The page before the first press and after every return is read as one long text of all its places, sizes, opacities and visibilities: the two have to be equal.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE)]
import komp_view166 as V  # noqa: E402
from komp_live import scene  # noqa: E402

BRANCH = Path(os.environ.get("KOMP_MENU_SCRIPTS", KUMM / ".work/ft_transparent/github/mods/KrinikOblivionGraphics/Scripts"))
LOG = V.HOME.parents[2] / "UE4SS.log"
PAKS = V.HOME.parents[6] / "OblivionRemastered/Content/Paks/~mods"
KEPT = KUMM / ".work/menu166/kept"
SCRIPTS = ("main.lua", "menu.lua", "WaterRays.lua", "plants.lua")
# The modules the branch may lie over: the published one, and the one of the build Nikolai plays, 1.1.0 build 13 with the water by rays.
BEFORE = {V.RELEASED: "build 11", "6dada9094828a7b4b446db723a33406408b1a712fc95877fe0b63dedbbc0cd09": "his own build 13"}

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
 say("half",half) say("right",menu.DetailsSwitcher:GetParent():GetParent()) say("box",box) for i=0,menu.MainMenuBackground:GetChildrenCount()-1 do say("ground "..i,menu.MainMenuBackground:GetChildAt(i)) end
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


# What the game hands to ApplyNewValue, before and after its own work, for the rows of the grass. The hook stays until the game exits and only listens.
TRACE = """
 if not KompTrace then
  local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
  local function note(when) return function(c,v)
   local w=c:get() if #KompTrace>80 or w:GetClass():GetFName():ToString()~="WBP_Modern_Settings_SliderWidget_C" or w.Slider.SettingData.CVAR:ToString()~="grass.DensityScale" then return end
   local p=w:GetParent()
   KompTrace[#KompTrace+1]=("%s row=%x parent=%s v=%s own=%.2f engine=%.2f"):format(when,w:GetAddress()%0x1000000,tostring(p and p:IsValid() or false),v and ("%.2f"):format(v:get()) or "-",w:GetCurrentWidgetValue(),
    k:GetConsoleVariableFloatValue("grass.DensityScale")) end end
  KompTrace={} RegisterHook("/Script/Altar.VModernSettingWidget:ApplyNewValue",note("before"),note("after"))
 end
 KompTrace={} return "listening"
"""
HEARD = 'return "heard "..#KompTrace.."\\n"..table.concat(KompTrace,"\\n")'
# One slider to the upper end of its track, chosen the way the mouse over it does it.
UP = FIND + r""" for _,w in ipairs(rows) do if cvar(w)==arg then
  menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:SetFocus()
  local b=w.Slider.SettingData.ScrollbarValueProperties w:ApplyNewValue(b.MaxValue,false,false) return "up" end end return "no row" """
ONE = FIND + r""" for _,w in ipairs(rows) do if cvar(w)==arg then
  return ("%.2f %.2f"):format(w.Slider.SettingData.Value,StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"):GetConsoleVariableFloatValue(arg)) end end return "no row" """
SLIDERS = FIND + r""" local out={} for _,w in ipairs(rows) do local c=cvar(w) if c~="" and w:GetVisibility()~=1 and c~="Altar.GraphicsOptions.FrameRateLimit" then out[#out+1]=c end end return table.concat(out," ") """
STEP_AND_RESET = FIND + r""" grass:ApplyNewValue(1.5,false,false) menu:TryResetCurrent() return "a step and R in one frame" """
# An action of the game's own input, held for so many milliseconds: what a key and a button of a gamepad end in.
ACT = r"""
 local name,ms=arg:match("^(%S+) (%d+)$") local input,action=FindFirstOf("EnhancedInputLocalPlayerSubsystem"),nil
 for _,a in ipairs(FindAllOf("InputAction") or {}) do if valid(a) and a:GetFName():ToString()==name then action=a end end
 if not action then return "NO ACTION "..name end
 local till,h=os.clock()+tonumber(ms)/1000,nil
 h=LoopInGameThreadAfterFrames(1,function() input:InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{}) if os.clock()>=till then CancelDelayedAction(h) end end)
 return "given "..name
"""
ENEMIES = r""" return ("enemies=%d health=%.3f"):format(#controller().HostileAIs,FindFirstOf("VHUDMainViewModel").HealthBarValue) """
FRAMES = r"""
 if arg=="start" then KompFrames={n=0,worst=0,from=os.clock(),at=os.clock()}
  KompFrames.h=LoopInGameThreadAfterFrames(1,function() local t=os.clock() local d=t-KompFrames.at KompFrames.at=t KompFrames.n=KompFrames.n+1 if d>KompFrames.worst then KompFrames.worst=d end end) return "counting" end
 CancelDelayedAction(KompFrames.h) local s=os.clock()-KompFrames.from
 return ("frames=%d seconds=%.1f a frame=%.2f ms worst=%.0f ms"):format(KompFrames.n,s,s*1000/KompFrames.n,KompFrames.worst*1000)
"""
SIZE = r""" local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") k:ExecuteConsoleCommand(controller(),"r.SetRes "..arg,nil,true) return "size "..arg """
TITLE = r"""
 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m:IsActivated() and not m.IsInPlayerMenu then menu=m end end
 if not menu then return "no settings" end
 if arg~="" then menu:NavigateToPage(tonumber(arg)) return "page "..arg end
 local list=menu.PageSwitcher:GetSwitcher():GetActiveWidget():GetScrollBox() local shown,button=0,"none"
 for n=0,list:GetChildrenCount()-1 do local w=list:GetChildAt(n) local c=w:GetClass():GetFName():ToString()
  if w:GetVisibility()~=1 then shown=shown+1 end
  if c=="WBP_Modern_Settings_ButtonWidget_C" and #w:GetSettingRow().ButtonProperties.Commands==0 then button=tostring(w:GetVisibility()) end end
 return ("rows=%d shown=%d button=%s"):format(list:GetChildrenCount(),shown,button)
"""


# A row with fixed choices, known by the command of its first choice. arg: a part of that command, and the choice, or - to look only. The light goes to the row as
# from the mouse, the choice goes through the box with the arrows.
STEPS = FIND + r"""
 local part,choice=arg:match("^(%S+) (%S+)$")
 for _,w in ipairs(rows) do if class(w)=="WBP_Modern_Settings_StepsWidget_C" and w:GetVisibility()~=1 then
  local ok,c=pcall(function() return w:GetSettingRow().StepProperties.Steps[1]:get().Command.ConsoleCommand:ToString() end)
  if ok and c:find(part,1,true) then
   if choice~="-" then menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:SetFocus() w.StepsBox:SelectSteps(tonumber(choice),false) end
   list:ScrollWidgetIntoView(w,false,2,0)
   local seen=0 for _,o in ipairs(rows) do if o:GetVisibility()~=1 and o:GetRenderOpacity()>0.99 then seen=seen+1 end end
   return ("value=%.0f own=%.2f seen=%d title=%.2f name=%s"):format(w:GetCurrentWidgetValue(),w:GetRenderOpacity(),seen,menu.PageTitle:GetRenderOpacity(),w:GetSettingRow().Name:ToString())
  end end end
 return "NO ROW"
"""
# Two rows in one frame. arg: <row> <choice>|<row> <choice>
BOTH = "local function step(arg)" + STEPS + """end
 local a,b=arg:match("^(.-)|(.+)$") return step(a).." & "..step(b)"""
SWITCH, LEVEL, LIGHT = "KrinikOblivionGraphics.WaterRays", "GraphicsOptions.ReflectionQuality", "GraphicsOptions.EnableHardwareRaytracing"
REFLECTIONS = "r.Lumen.Reflections."
WATER = [REFLECTIONS + n for n in ("Allow", "ScreenTraces", "DistantScreenTraces", "SampleSceneColorAtHit", "DownsampleFactor", "MaxRoughnessToTrace", "MaxRoughnessToTraceForFoliage", "AsyncCompute")] + [
    "r.Lumen.HardwareRayTracing", "r.Lumen.HardwareRayTracing.LightingMode", "r.RayTracing.Culling.Radius", "r.Lumen.TraceDistanceScale", "r.RayTracing.AsyncBuild"]
PARTS = [n + "HardwareRayTracing" for n in ("r.Lumen.ScreenProbeGather.", "r.LumenScene.DirectLighting.", "r.LumenScene.Radiosity.", "r.Lumen.RadianceCache.", "r.Lumen.TranslucencyVolume.")]
VALUES = """
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local out={}
 for n in arg:gmatch("%S+") do out[#out+1]=n.."="..("%.4g"):format(k:GetConsoleVariableFloatValue(n)) end
 local s=FindFirstOf("AltarGameUserSetting").SavedSettings
 out[#out+1]="saved="..(s:Contains("KrinikOblivionGraphics.WaterRays") and s:Find("KrinikOblivionGraphics.WaterRays"):get():ToString() or "none")
 return table.concat(out," ")
"""


class Menu(V.View):
    def note(self, case, ok, *facts):
        self.bad += not ok
        print("PASS" if ok else "FAIL", case, *facts, flush=True)

    def press(self):
        print(self.lua(PRESS))
        time.sleep(2.2)

    def leave(self):
        """Out of whatever is open, and the world has to be there afterwards."""
        if "no page" in self.lua(V.QUIT):
            self.lua(CLOSE)
        time.sleep(2.5)
        text, stack = self.lua(V.WORLD), self.core()
        return "frozen=false camera=hero water=1" in text and stack in ("0", "0x0"), text[3:] + " stack " + stack

    def reset(self, short=""):
        self.page()
        own = self.state("M6 the page", page=True)["value"]
        names = self.lua(SLIDERS)[3:].split()

        def every(place):
            found = {}
            for name in names:
                self.lua(UP, name)
                time.sleep(.5)
                high = self.lua(ONE, name)[3:]
                self.lua(RESET)
                time.sleep(.5)
                found[name] = self.lua(ONE, name)[3:]
                shown, engine = map(float, found[name].split())
                self.note(f"M6 R on {place}, {name}", abs(shown - engine) < .011, "from", high, "to", found[name])
            return found
        page = {"grass.DensityScale": "0.80 0.80"} if short else every("the page")
        self.press()
        self.lua(V.VALUE, "1.3")
        time.sleep(6.2)
        print(self.lua(TRACE))
        self.lua(RESET)
        time.sleep(1)
        print(self.lua(HEARD))
        self.state("M6 R in the menu", open=True, value=page["grass.DensityScale"].split()[0], engine=page["grass.DensityScale"].split()[0])
        time.sleep(3)
        self.lua(STEP_AND_RESET)
        time.sleep(1)
        self.state("M6 a step and R at once", open=True, value=page["grass.DensityScale"].split()[0], engine=page["grass.DensityScale"].split()[0])
        time.sleep(3)
        if not short:
            inside = every("the menu")
            self.note("M6 the menu gives the numbers of the page", inside == page, {k: (page[k], inside[k]) for k in page if page[k] != inside[k]})
        self.lua(V.VALUE, own)
        time.sleep(4)
        self.lua(BACK)
        time.sleep(1.6)
        self.state("M6 the page again", page=True)
        self.note("M6 the world", *self.leave())
        print("reset failed:", self.bad)

    def keys(self):
        self.page()
        before = self.snap("")
        self.press()
        for name, ms in (("IA_UI_Specific_Common_NextMenu", 60), ("IA_UI_Specific_Common_PreviousMenu", 60), ("IA_UI_Specific_Common_NextTab", 60), ("IA_UI_Specific_Common_PreviousTab", 60),
                         ("IA_UI_Specific_PlayerMenu_CloseMenu", 60), ("IA_UI_Specific_SettingMenu_Apply", 60)):
            said = self.lua(ACT, f"{name} {ms}")
            time.sleep(1.4)
            self.state("M14 " + said[3:], open=True, title="1.00")
        self.lua(V.VALUE, "1.3")
        time.sleep(6.2)
        said = self.lua(ACT, "IA_UI_Specific_SettingMenu_ResetAll 2500")
        time.sleep(4)
        self.state("M14 T held, nothing is reset, " + said[3:], open=True, title="1.00", value="1.30", engine="1.30")
        said = self.lua(ACT, "IA_UI_Specific_SettingMenu_Reset 60")
        time.sleep(1.2)
        self.state("M14 the key R, " + said[3:], open=True, value="0.80", engine="0.80")
        time.sleep(3)
        self.lua(BACK)  # an action «Back» given by a script does not reach the menus of the game, run g3. Escape and B are pressed in komp_menu_hand.py
        time.sleep(1.8)
        self.state("M14 the page", page=True)
        self.snap("M14 the page is the one of before", before)
        self.note("M14 the world", *self.leave())
        print("keys failed:", self.bad)

    def early(self):
        self.page()
        before = self.snap("")
        self.press()
        self.lua(V.VALUE, "1.3")
        time.sleep(1)
        self.state("M17 a step, the row is alone", open=True, alone=True)
        self.lua(BACK)
        time.sleep(1)
        self.state("M17 Escape within the 3 s, the menu is back", open=True, title="1.00", value="1.30")
        self.lua(V.VALUE, "0.8")
        time.sleep(6.2)
        self.lua(BACK)
        time.sleep(1.6)
        self.state("M17 a second Escape leads to the page", page=True)
        self.snap("M17 the page is the one of before", before)
        for what, second in (("the button twice", PRESS), ("the button and Escape", BACK)):
            print(self.lua(PRESS), self.lua(second))
            time.sleep(3)
            got = self.state("M17 " + what, whole="1.00")
            if got.get("scale") == "0.74":
                self.lua(BACK)
                time.sleep(1.6)
            self.state(f"M17 {what}, the page", page=True)
            self.snap(f"M17 {what}, the page is the one of before", before)
        self.press()
        print(self.lua(FIND + ' page:TriggerSettingsBackAction() page:TriggerSettingsBackAction() return "Escape twice in one frame" '))
        time.sleep(2)
        self.state("M17 Escape twice at once leads to the page and no further", page=True)
        self.note("M17 the world", *self.leave())
        print("early failed:", self.bad)

    def lost(self):
        self.page()
        own = self.state("M25 the page before", page=True)["value"]
        before = self.snap("")
        self.press()
        print(self.lua(V.TAKE))
        time.sleep(1.1)
        self.state("M25 the handle is held, its row is alone", open=True, alone=True)
        self.still("m25_held", 1920)
        self.lua(BACK)
        time.sleep(1.1)
        self.state("M25 Escape brings the menu back though the handle is held", open=True, title="1.00", keys="1.00", value=own)
        self.still("m25_back", 1920)
        print(self.lua(V.TAKE))
        time.sleep(1.1)
        self.state("M25 a further pull hides the rest again", open=True, alone=True)
        self.lua(BACK)
        time.sleep(1.1)
        print(self.lua(V.LET))
        time.sleep(1.1)
        self.state("M25 a late end changes nothing", open=True, title="1.00", keys="1.00", value=own)
        self.lua(BACK)
        time.sleep(1.6)
        self.state("M25 the next Escape leads to the page", page=True, value=own)
        self.snap("M25 the page is the one of before", before)
        self.note("M25 the world", *self.leave())
        print("lost failed:", self.bad)

    def ways(self):
        for way in ("the open menu, closed", "the open menu, another page", "the page", "sound", "saves", "inventory", "map"):
            self.page()
            before = self.snap("")
            self.press()
            self.state(f"M15 {way}: the menu", open=True)
            if way.startswith("the open menu"):
                if way.endswith("closed"):
                    self.lua(CLOSE)
                else:
                    self.lua(V.PAGE, "2")
                    time.sleep(1.5)
                    self.still("m15_sound", 1280)
            else:
                self.lua(BACK)
                time.sleep(1.6)
                self.snap(f"M15 {way}: the page is the one of before", before)
                if way in ("sound", "saves"):
                    self.lua(V.PAGE, "2" if way == "sound" else "0")
                elif way in ("inventory", "map"):
                    self.lua(TURN, "1" if way == "inventory" else "3")
                    time.sleep(2)
                    self.still("m15_" + way, 1280)
                    self.lua(CLOSE)
                time.sleep(1.5)
            self.note(f"M15 {way}: the world, the stack is empty", *self.leave())
        self.page()
        self.state("M15 and the window opens again", page=True)
        self.note("M15 the world", *self.leave())
        print("ways failed:", self.bad)

    def fight(self, creature="0000C20D"):
        def ai():
            for word in ("tcai", "tai"):
                assert scene.send("kcscmd", word) == "OK submitted"
                time.sleep(.4)

        def enemies():
            return dict(x.split("=") for x in self.lua(ENEMIES)[3:].split())
        self.page()
        before = self.snap("")
        self.press()
        self.state("M12 calm, the menu is open", open=True)
        ai()
        try:
            self.cmd(f"placeatme {creature} 1 300 0")
            for _ in range(60):
                time.sleep(.25)
                if enemies()["enemies"] != "0":
                    break
            time.sleep(3)
            got = enemies()
            self.note("M12 nobody attacks behind the menu, the old core stands, his word of 13:21", got["enemies"] == "0", got)
            self.state("M12 the menu stays open", open=True, title="1.00")
            self.still("m12_attacked", 1920)
            self.lua(V.VALUE, "1.3")
            time.sleep(1.2)
            self.state("M12 a step in the fight", open=True, alone=True, value="1.30")
            time.sleep(5.2)
            self.cmd("forceav health 5000")
            self.cmd("damageactorvalue health 60")
            time.sleep(1.5)
            self.note("M12 the hero has lost health", True, enemies())
            self.state("M12 the menu stays open all the same", open=True, title="1.00")
            self.lua(V.VALUE, "0.8")
            time.sleep(6.2)
            self.lua(BACK)
            time.sleep(1.6)
            self.state("M12 Escape leads to the page", page=True)
            self.snap("M12 the page is the one of before", before)
            self.lua(V.QUIT)
            for _ in range(40):
                time.sleep(.25)
                if enemies()["enemies"] != "0":
                    break
            time.sleep(1)
            self.page()
            got = enemies()
            self.press()
            self.state(f"M13 the button in a fight, enemies {got['enemies']}", open=True)
            self.note("M13 somebody fights the hero", got["enemies"] != "0", got)
            self.still("m13_fight", 1920)
            self.lua(BACK)
            time.sleep(1.6)
            self.state("M13 the page", page=True)
        finally:
            ok = self.leave()
            assert scene.send("kcscmd", "killall") == "OK submitted"
            ai()
        self.note("M13 the world", *ok)
        print("fight failed:", self.bad)

    def death(self, slot, language="ru"):
        """The old core stands while the menu is open, so an order to die waits until the window is closed, run g3. The hero is unhurt before it (tgm), here he is not."""
        self.page()
        before = self.snap("")
        self.press()
        assert scene.send("kcscmd", "tgm") == "OK submitted"
        self.cmd("kill")
        time.sleep(4)
        self.state("M13b the order to die waits, the menu is open", open=True)
        self.lua(BACK)
        time.sleep(1.8)
        self.snap("M13b the page is the one of before", before)
        self.lua(V.QUIT)
        time.sleep(6)
        self.still("m13b_dead", 1920)
        if "open" not in self.lua('for _,m in ipairs(FindAllOf("WBP_ModernMenu_SaveLoad_C") or {}) do if valid(m) and m:IsVisible() then return "open" end end return "no load menu"'):
            return self.note("M13b the game asks for a save after the death", False)
        done = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_load.py"), str(self.run), slot, language], capture_output=True, text=True, encoding="utf8", errors="replace")
        self.note("M13b he died in the world and a save is loaded", done.returncode == 0, done.stdout[-160:], done.stderr[-200:])
        self.page()
        self.snap("M13b the next window has the page as it was", before)
        self.press()
        self.state("M13b and the menu opens", open=True)
        self.still("m13b_after", 1920)
        self.lua(BACK)
        time.sleep(1.6)
        self.note("M13b the world", *self.leave())
        print("death failed:", self.bad)

    def size(self, width, height):
        name = f"m19_{width}x{height}"
        print(self.lua(SIZE, f"{width}x{height}w"))
        time.sleep(4)
        try:
            self.page()
            self.still(name + "_page", int(width))
            before = self.snap("")
            self.press()
            self.state("M19 " + name, open=True)
            self.still(name + "_menu", int(width))
            self.lua(V.VALUE, "1.3")
            time.sleep(1.2)
            self.still(name + "_step", int(width))
            time.sleep(5.2)
            self.lua(V.VALUE, "0.8")
            time.sleep(6.2)
            self.lua(BACK)
            time.sleep(1.6)
            self.snap(f"M19 {name}, the page is the one of before", before)
            self.note("M19 the world", *self.leave())
        finally:
            print(self.lua(SIZE, "3840x2160w"))
            time.sleep(4)
        print("size failed:", self.bad)

    def values(self):
        return dict(x.split("=") for x in self.lua(VALUES, " ".join(WATER + PARTS))[3:].split())

    def choose(self, row, choice, wait=3.0):
        """One choice of a row, then the numbers of the engine. The switch needs two pauses of 30 frames."""
        said = self.lua(STEPS, f"{row} {choice}")
        time.sleep(wait)
        return said, self.values()

    def water(self):
        def same(case, now, want, keys=WATER):
            self.note(case, all(now[k] == want[k] for k in keys), {k: (want[k], now[k]) for k in keys if now[k] != want[k]} or "")

        def row(case, choice, alone=None):
            got = dict(x.split("=", 1) for x in self.lua(STEPS, SWITCH + " -")[3:].split(" ", 4))
            fine = got.get("value") == str(choice) and (alone is None or (got["seen"] == "1" and got["title"] == "0.00") == alone)
            self.note(case, fine, got)

        heard = [x[-150:] for x in LOG.read_text("utf8", "replace").splitlines() if "water by rays" in x]
        self.page()
        before, on = self.snap(""), self.values()
        self.note("M24 his choice of the last game is on at the start", on["saved"] == "1" and on["r.Lumen.HardwareRayTracing"] == "1", heard[-2:])
        row("M24 the row on the page", 1)
        self.still("m24_page", 1920)
        self.press()
        self.state("M24 the menu over the world", open=True)
        same("M24 the water behind the menu is by rays", self.values(), on, WATER + PARTS)
        row("M24 the row stands in the menu", 1, alone=False)
        self.still("m24_menu_on", 3840)
        print(self.lua(STEPS, SWITCH + " 0"))
        time.sleep(2.6)
        row("M24 «Выкл.», the row is alone", 0, alone=True)
        off = self.values()
        self.note("M24 the screen trace is back", off["r.Lumen.HardwareRayTracing"] == "0" and off[REFLECTIONS + "ScreenTraces"] == "1", off)
        self.still("m24_alone_off", 3840)
        time.sleep(4)
        row("M24 and the menu comes back", 0, alone=False)
        self.lua(STEPS, SWITCH + " 1")
        time.sleep(3)
        same("M24 «Вкл.», the rays are back", self.values(), on, WATER + PARTS)
        self.still("m24_alone_on", 3840)
        for choice in (0, 1, 0, 1, 0, 1):
            self.lua(STEPS, f"{SWITCH} {choice}")
            time.sleep(.25)
        time.sleep(6)
        same("W5 six quick clicks, the last one counts", self.values(), on, WATER + PARTS)
        level = self.lua(STEPS, LEVEL + " -")
        own = level.split("value=")[1].split()[0]
        print("the level of reflections is", own)
        for n in ("0", "1", "2", "3", own):
            same(f"W6 level {n} with the water on", self.choose(LEVEL, n, 1.5)[1], on)
        self.choose(SWITCH, 0)
        for n, want in (("0", {"Allow": "0"}), ("1", {"Allow": "0"}), ("2", {"Allow": "1", "DownsampleFactor": "2", "MaxRoughnessToTraceForFoliage": "0.2"}),
                        ("3", {"Allow": "1", "DownsampleFactor": "1", "MaxRoughnessToTraceForFoliage": "0.4"})):
            now = self.choose(LEVEL, n, 1.5)[1]
            same(f"W6 level {n} with the water off", now, {REFLECTIONS + k: v for k, v in want.items()}, [REFLECTIONS + k for k in want])
        same("W6 his level again, all as before the click", self.choose(LEVEL, own, 1.5)[1], off)
        same("W6 on again", self.choose(SWITCH, 1)[1], on, WATER + PARTS)
        lit = self.choose(LIGHT, 1, 4)[1]
        same("W7 the light of the game by rays, the water stays", lit, on)
        self.note("W7 its five parts are by rays", all(lit[k] == "1" for k in PARTS), {k: lit[k] for k in PARTS})
        same("W7 and the light back", self.choose(LIGHT, 0, 4)[1], on, WATER + PARTS)
        # The module waits 30 frames without rays before it changes their world. A light that comes on within them has to be waited for as well, build 38
        self.choose(SWITCH, 0)
        slow = self.choose(LIGHT, 1, 4)[1]
        self.choose(LIGHT, 0, 4)
        self.choose(SWITCH, 1)
        print(self.lua(BOTH, f"{SWITCH} 0|{LIGHT} 1"))
        time.sleep(6)
        same("W17 water off and light on in one frame, all as one after the other", self.values(), slow, WATER + PARTS)
        print(self.lua(BOTH, f"{LIGHT} 0|{SWITCH} 1"))
        time.sleep(6)
        same("W17 and both back in one frame", self.values(), on, WATER + PARTS)
        self.lua(STEPS, SWITCH + " 1")
        time.sleep(1)
        print(self.lua(RESET))
        time.sleep(3)
        row("W8 R on the row, it is off by default", 0)
        same("W8 and so is the water", self.values(), off)
        time.sleep(4)
        self.lua(BACK)
        time.sleep(1.6)
        self.state("M24 the page again", page=True)
        self.note("W3b the page is left without «Применить изменения»", *self.leave())
        time.sleep(3)
        now = self.values()
        same("W3b the choice of before is back in the world", now, on, WATER + PARTS)
        self.page()
        row("W3b and on the page", 1)
        self.snap("M24 a new window has the page as it was", before)
        self.note("M24 the world", *self.leave())
        for x in [x[-170:] for x in LOG.read_text("utf8", "replace").splitlines() if "KrinikOblivionGraphics]" in x][-30:]:
            print("  log", x)
        print("water failed:", self.bad)

    def cost(self):
        """After `scripts timed` and a new start: the stopwatch of komp_lua_cost.py reports every 10 s while a script works."""
        table = {}

        def frames(what, work=lambda: time.sleep(12)):
            self.lua(FRAMES, "start")
            work()
            table[what] = self.lua(FRAMES, "stop")[3:]
            print("COST", what, table[what], flush=True)

        def steps():
            for i in range(8):
                self.lua(EXPOSE, f"{.5 + (i % 2) * .05:.2f}")
                time.sleep(1.2)
        try:
            frames("the world")
            self.page()
            frames("the page of the game, still")
            self.press()
            start = LOG.stat().st_size
            frames("the menu, open", lambda: time.sleep(22))
            frames("the menu, eight steps of a light slider", steps)
            time.sleep(11)
            with LOG.open("rb") as f:
                f.seek(start)
                rows = [x for x in f.read().decode("utf8", "replace").splitlines() if "[KOMPCOST] KrinikOblivionGraphics" in x]
            for row in rows:
                print("COST", re.sub(r"^.*KOMPCOST\] ", "", row)[:200])
            self.lua(BACK)
            time.sleep(1.6)
        finally:
            print(self.leave())
            start = LOG.stat().st_size
            time.sleep(12)
            with LOG.open("rb") as f:
                f.seek(start)
                closed = [x for x in f.read().decode("utf8", "replace").splitlines() if "[KOMPCOST] KrinikOblivionGraphics" in x]
            self.note("closed, no work of the module", len(closed) == 0, closed[:3])
        (self.run / "m166_cost.json").write_text(json.dumps({"frames": table, "scripts": rows}, indent=1, ensure_ascii=False), "utf8")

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
        if "no page" in self.lua(V.PAGE, "3"):  # after a gamepad the window opens on the tab of the last visit
            self.lua(TURN, "6")
            time.sleep(1.5)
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
                time.sleep(5.4)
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
                time.sleep(4)
                self.state("M5 and back", open=True, title="1.00")  # the stand goes past the rounding of the module, 1.05 is 1.04 in the engine
                print(self.lua(RESET))
                time.sleep(1)
                self.state("M6 R gives the number of the game back", open=True, value="0.80", engine="0.80")
                self.lua(V.VALUE, "1.2")
                time.sleep(6.2)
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
        time.sleep(6.5)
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


CLOSE = """for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and w:IsActivated() then w:GetViewModelRef():RegisterCloseMenuHandler() return "closed" end end return "no window" """


TURN = """for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and w:IsActivated() then w:SendPageChanged(tonumber(arg)) return "turned" end end return "no window" """
EXPOSE = FIND + r""" for _,w in ipairs(rows) do if cvar(w)=="r.Color.Mid" then menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:ApplyNewValue(tonumber(arg),false,false) return "light "..arg end end return "no row" """


def title(name, language="ru"):
    """M16 on the hidden desktop. The package and the scripts of the branch are in."""
    sys.path.insert(0, str(HERE / "komp-mods045"))
    import komp_session as session
    import turn
    folder = turn.WORK / "runs" / name
    turn.mine()
    try:
        if not folder.exists():  # else the game of that run waits at its title screen
            session.start(folder, turn.WHO, turn.SAVES["full", language], language, enter=False)
        for _ in range(60):  # the process is there before its window
            try:
                g = Menu(folder)
                break
            except (AssertionError, SystemExit):
                time.sleep(2)
        send = scene.send
        send("selftest")

        def until(word):
            for _ in range(180):
                if send("widgets", word)[3:].strip():
                    return True
                time.sleep(.25)
            raise SystemExit("not on the screen: " + word)
        until("TitleScreen")
        send("titleclick")
        until({"ru": "Настройки", "en": "Options"}[language])
        time.sleep(3)
        send("mainsettings")
        time.sleep(3)
        for visit in (1, 2):
            g.lua(TITLE, "2")  # no page of saves in the title menu, graphics is one number lower there
            time.sleep(1.5)
            said = g.lua(TITLE)
            g.note(f"M16 the title menu, visit {visit}: the button is not there", "button=1" in said, said[3:])
            g.still(f"m16_title{visit}", 1920)
            g.lua(TITLE, "1")
            time.sleep(1)
        print("title failed:", g.bad)
    finally:
        if folder.exists() and session.running():
            session.stop(folder)


def scripts(what=""):
    """what = timed: the stopwatch of komp_lua_cost.py stands in front of main.lua, for the case cost."""
    from komp_lua_cost import timed
    for name in SCRIPTS:
        if name in ("WaterRays.lua", "plants.lua") and not (BRANCH / name).exists():    # the shrubs come with 0.4.7, the water by rays lives in his own build alone, `bring` has kept an installed one
            (V.HOME / name).unlink(missing_ok=True)
            continue
        body = (BRANCH / name).read_bytes().replace(b"\r\n", b"\n")
        (V.HOME / name).write_bytes(timed(body) if what and name == "main.lua" else body)
    print("the scripts of the branch are in", what)


def bring(folder):
    if (KEPT / "digests.json").exists():
        raise SystemExit("an earlier turn has not been brought back")
    KEPT.mkdir(parents=True, exist_ok=True)
    files = [V.HOME / "main.lua", *(PAKS / p.name for p in sorted(Path(folder).glob("*_P.*"))), *(p for p in [V.HOME / "WaterRays.lua"] if p.exists())]
    assert V.sha(files[0]) in BEFORE and len(list(Path(folder).glob("*_P.*"))) == 3, "another module than those of BEFORE is installed, or the package is not whole"
    assert all(f.stat().st_nlink == 1 for f in files), "a file of the game is a hard link, writing into it would change the pack"
    print("over", BEFORE[V.sha(files[0])])
    for f in files:
        shutil.copy2(f, KEPT / f.name)
    (KEPT / "digests.json").write_text(json.dumps({str(f): V.sha(KEPT / f.name) for f in files}, indent=1))
    for f in files[1:4]:
        f.write_bytes((Path(folder) / f.name).read_bytes())
    scripts()
    print("the package and the scripts of the branch are in", len(files))


def give():
    rows = json.loads((KEPT / "digests.json").read_text())
    for path, digest in rows.items():
        shutil.copy2(KEPT / Path(path).name, path)
        assert V.sha(Path(path)) == digest, path
    for name in SCRIPTS:
        if not any(Path(path).name == name for path in rows):
            (V.HOME / name).unlink(missing_ok=True)
    for f in KEPT.iterdir():
        f.unlink()
    print("PASS", len(rows), "files are back and equal")


if __name__ == "__main__":
    step, *rest = sys.argv[1:]
    if step == "in":
        bring(rest[0])
    elif step == "out":
        give()
    elif step == "title":
        title(*rest)
    elif step == "scripts":
        scripts(*rest)
    else:
        getattr(Menu(Path(rest[0])), step)(*rest[1:])
