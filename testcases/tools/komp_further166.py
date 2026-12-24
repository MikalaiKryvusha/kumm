"""The further sliders of pack 0.4.6 on the page of graphics and in the menu «Графика», cases N1 to N6 of testcases/TC_komp_sliders8.md. [NOT-TESTED in the game]

  komp_further166.py rows <run folder>     N1: every row of the page with its place, name, number and track, and stills of the page around the new ones
  komp_further166.py ends <run folder>     N2, N3: in the menu each new slider to its low end, its high end, by R back. Row, text and engine have to be equal, a still of each end
  komp_further166.py level <run folder>    N6: own numbers, then the levels of shadows, textures and distance. The fog and the blur stay
  komp_further166.py back <run folder>     N5: a change of each, then out without «Применить изменения». The numbers from before stand in the engine and in the fog

Works behind komp_hidden.py --join in the open game, after komp_menu166.py in <package> with the scripts of the branch and the fog script of tools/pack050/fog_distance.py.
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_menu166 import BACK, FIND, RESET, Menu  # noqa: E402

FOG = "KrinikOblivionGraphics.FogDistance"
OLD = {"grass.DensityScale", "foliage.DensityScale", "grass.CullDistanceScale", "r.ViewDistanceScale", "r.LightMaxDrawDistanceScale", "r.Nanite.MaxPixelsPerEdge", "r.Shadow.DistanceScale",
       "r.Shadow.Virtual.SMRT.RayCountDirectional", "r.SkylightIntensityMultiplier", "r.Color.Mid", "r.EyeAdaptation.LensAttenuation", "Altar.GraphicsOptions.FrameRateLimit"}
ROWS = FIND + r""" local out={} for i,w in ipairs(rows) do local c=cvar(w) local name=class(w):find("Category") and "" or w:GetSettingRow().Name:ToString()
  if c~="" then local b=w.Slider.SettingData.ScrollbarValueProperties out[#out+1]=("%d|%s|%s|%.4g|%.4g|%.4g|%.4g"):format(i,c,name,w.Slider.SettingData.Value,b.MinValue,b.MaxValue,b.StepSize)
  else out[#out+1]=("%d|-|%s"):format(i,name) end end return table.concat(out,"\n") """
# arg: the name of the number, and a value or - to look only. Row, text and engine, for the fog where it begins.
SET = FIND + r"""
 local name,x=arg:match("^(%S+) (%S+)$")
 for _,w in ipairs(rows) do if cvar(w)==name then
  if x~="-" then menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:SetFocus() list:ScrollWidgetIntoView(w,false,2,0) w:ApplyNewValue(tonumber(x),false,false) end
  local engine
  if name:find("FogDistance",1,true) then for _,f in ipairs(FindAllOf("ExponentialHeightFogComponent") or {}) do if valid(f) then engine=f.StartDistance break end end
  else engine=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"):GetConsoleVariableFloatValue(name) end
  return ("%.4g|%s|%.6g"):format(w.Slider.SettingData.Value,w.Slider.EditableText:GetEditableText():GetText():ToString(),engine or -1)
 end end return "no row" """


def number(text):
    return float(text.replace(",", ".").strip() or "nan")


class Further(Menu):
    def rows_of(self):
        lines = [x.split("|") for x in self.lua(ROWS)[3:].splitlines()]
        return lines, [x for x in lines if x[1] != "-" and x[1] not in OLD]

    def set(self, name, x="-", wait=.6):
        said = self.lua(SET, f"{name} {x}")
        time.sleep(wait)
        shown, text, engine = self.lua(SET, f"{name} -")[3:].split("|") if x != "-" else said[3:].split("|")
        return float(shown), number(text), float(engine)

    def equal(self, case, name, got, want, fog):
        """fog: where it begins at 1. The engine shows the multiple, above 1 with 20000 more for each whole number, fog_distance.py of the pack."""
        shown, text, engine = got
        if name == FOG:
            place = fog * want + max(0, want - 1) * 20000
            print("FOG begins at", engine, "expected", round(place))
            engine = want if abs(engine - place) <= max(50, .01 * place) else -1
        self.note(case, all(abs(v - want) < .011 for v in (shown, text, engine)), name, "wanted", want, "row, text, engine", (shown, text, round(engine, 3)))

    def rows(self):
        self.page()
        lines, new = self.rows_of()
        for x in lines:
            print("ROW", " | ".join(x))
        self.note("N1 the new rows", len(new) > 0, len(new), [x[2] for x in new])
        for name in dict.fromkeys((new[0][1], new[-1][1])):
            shown = self.set(name)[0]
            self.set(name, shown, 1.5)
            self.still("n1_" + name.split(".")[-1], 3840)
        self.note("N1 the world", *self.leave())

    def ends(self):
        self.page()
        _, new = self.rows_of()
        self.press()
        fog = self.set(FOG, 1, 1.5)[2] if any(x[1] == FOG for x in new) else 0
        for _, name, title, was, low, high, _ in new:
            for word, x in (("low", float(low)), ("high", float(high))):
                got = self.set(name, x, 2.5)
                self.equal(f"N2 {word}", name, got, x, fog)
                self.still(f"n2_{name.split('.')[-1]}_{word}", 3840)
            self.lua(RESET)
            time.sleep(1)
            print("AFTER R", name, title, self.set(name), "was", was)
            self.lua(SET, f"{name} {was}")
            time.sleep(6)
        self.lua(BACK)
        time.sleep(1.6)
        self.note("N2 the world", *self.leave())
        print("ends failed:", self.bad)

    def level(self):
        self.page()
        _, new = self.rows_of()
        names = [x[1] for x in new]
        own = {x[1]: float(x[3]) for x in new}
        fog = self.set(FOG, 1)[2] if FOG in names else 0
        for x in new:
            self.set(x[1], (float(x[4]) + float(x[5])) / 2 if x[1] not in (FOG, "r.MotionBlur.Scale") else .5)
        for group, levels in {"ShadowQuality": "1 3", "TextureQuality": "0 3", "ViewDistanceQuality": "0 3"}.items():
            for n in levels.split():
                print("LEVEL", group, n, self.choose("GraphicsOptions." + group, n)[0][:80])
                print("NUMBERS", {name: self.set(name) for name in names})
        for name in (FOG, "r.MotionBlur.Scale"):
            if name in names:
                self.note("N6 no group moves it", abs(self.set(name)[0] - .5) < .011, name, self.set(name), "fog at 1", fog)
        self.note("N6 the world, nothing is kept", *self.leave())
        print("own were", own)

    def back(self):
        self.page()
        _, new = self.rows_of()
        before = {x[1]: self.set(x[1]) for x in new}
        for _, name, _, was, low, high, _ in new:
            self.set(name, float(low) if abs(float(was) - float(low)) > .011 else float(high))
        self.note("N5 out without keeping", *self.leave())
        self.page()
        after = {x[1]: self.set(x[1]) for x in new}
        for name in before:
            self.note("N5 as before", all(abs(a - b) < .011 * max(1, abs(b)) for a, b in zip(after[name], before[name])), name, before[name], after[name])
        self.leave()


if __name__ == "__main__":
    step, folder = sys.argv[1:3]
    getattr(Further(Path(folder)), step)()
