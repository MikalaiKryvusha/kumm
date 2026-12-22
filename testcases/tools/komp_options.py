"""Cases of TC_komp042_options in a run started by komp_run.ps1: komp_options.py <run folder> <case> [arguments].

  values <label>            engine values of the sliders, the light and the frame limit, nothing is opened
  open <label>              options menu, Graphics page, photograph
  rows <label>              every slider of the open page: setting, engine value, handle, label, place on the screen, name, description
  drag <cvar> <share>       drag the handle to a share of the track with the mouse
  keys <cvar> <hex> <n>     put the focus on the slider with a click on its handle, then press a key n times
  log                       lines of the pack in UE4SS.log: versions, errors, removed mods
[TESTED: values · see the report named in TC_komp042_options.md. The rest: NOT-TESTED]
"""
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, scene, user  # noqa: E402

KEYS = ("r.SkylightIntensityMultiplier", "r.Color.Mid", "r.EyeAdaptation.LensAttenuation", "r.LightMaxDrawDistanceScale",
        "grass.DensityScale", "foliage.DensityScale", "grass.CullDistanceScale", "r.ViewDistanceScale", "r.Nanite.MaxPixelsPerEdge",
        "r.Shadow.DistanceScale", "r.Shadow.Virtual.SMRT.RayCountDirectional", "Altar.GraphicsOptions.FrameRateLimit", "t.MaxFPS",
        "Altar.FirstPersonFOV", "Altar.ThirdPersonFOV", "sg.FoliageQuality", "sg.ShadowQuality", "sg.PostProcessQuality")
READ = r"""
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local r={}
 for key in arg:gmatch("%S+") do r[#r+1]=key.."="..("%.4f"):format(k:GetConsoleVariableFloatValue(key)) end
 return table.concat(r,"\n")
"""
OPEN = r"""
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenOptionsMenu.IA_Game_Default_OpenOptionsMenu")
 assert(valid(input) and valid(ia),"no options action")
 input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
 return "options"
"""
ROWS = r"""
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local help=StaticFindObject("/Script/UMG.Default__SlateBlueprintLibrary")
 local out={}
 local function text(f) local ok,v=pcall(f) return ok and tostring(v) or "?" end
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_SliderWidget_C") or {}) do
  if valid(w) and valid(w.Slider) and w:IsVisible() then
   local s=w.Slider local d=s.SettingData local c=d.CVAR:ToString()
   local place=text(function()
    local g=s.Slider:GetCachedGeometry() local a,b,size={},{},help:GetLocalSize(g)
    help:LocalToViewport(controller(),g,{X=0,Y=0},a,b)
    local e,f={},{}
    help:LocalToViewport(controller(),g,{X=size.X,Y=size.Y},e,f)
    return ("%.0f %.0f %.0f %.0f"):format(a.X,a.Y,e.X,e.Y)
   end)
   out[#out+1]=table.concat({c,("%.4f"):format(k:GetConsoleVariableFloatValue(c)),text(function() return ("%.4f"):format(s.Slider:GetValue()) end),
    text(function() return s.EditableText:GetEditableText():GetText():ToString() end),place,
    text(function() return w.SettingName and w.SettingName:GetText():ToString() or w.Name:GetText():ToString() end)},"\t")
  end
 end
 return table.concat(out,"\n")
"""


class Options(Live):
    def values(self, label):
        self.lua(READ, " ".join(KEYS), label)
        print((self.run / f"{label}.txt").read_text("utf-8"))

    def open(self, label):
        self.focus()
        self.lua(OPEN)
        time.sleep(2)
        self.click(1920, 233)
        time.sleep(1.5)
        self.still(label)

    def rows(self, label="rows"):
        text = self.lua(ROWS, "", label)
        print(text)
        return [line.split("\t") for line in text[3:].splitlines()]

    def _row(self, cvar):
        row = [r for r in self.rows() if r[0] == cvar]
        assert len(row) == 1, f"{cvar}: {len(row)} visible rows"
        return [float(x) for x in row[0][4].split()], row[0]

    def drag(self, cvar, share):
        (x1, y1, x2, y2), row = self._row(cvar)
        self.focus()
        y, start, end = (y1 + y2) / 2, x1 + (x2 - x1) * float(row[2] or 0), x1 + (x2 - x1) * float(share)
        user.SetCursorPos(round(start), round(y))
        time.sleep(.2)
        user.mouse_event(2, 0, 0, 0, 0)
        for i in range(1, 31):
            user.SetCursorPos(round(start + (end - start) * i / 30), round(y))
            time.sleep(.02)
        user.mouse_event(4, 0, 0, 0, 0)
        time.sleep(.6)
        self.rows()

    def keys(self, cvar, code, count):
        (x1, y1, x2, y2), row = self._row(cvar)
        for _ in range(int(count)):
            self.key(int(code, 16), .05)
        self.rows()

    def log(self):
        for line in scene.channel.log.read_text("utf-8", "replace").splitlines():
            if re.search(r"KrinikOblivion\w+.*build|KrinikOblivionGraphics\]|AutoConfirmPoison|EnhancedLightRadius|RabbitsReal|[Ee]rror|\[Lua\].*fail", line) and "KompScene] received" not in line:
                print(line[:230])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    getattr(Options(sys.argv[1]), sys.argv[2])(*sys.argv[3:])
