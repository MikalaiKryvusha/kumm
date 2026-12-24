"""The further sliders of pack 0.4.6 on the page of graphics and in the menu «Графика», cases N1 to N6 of testcases/TC_komp_sliders8.md. [TESTED: 2026-12-24 · runs j1 to j3 in Russian, testcases/reports/2026-12-24_komp_further166.md]

  komp_further166.py rows <run folder>     N1: every row of the page with its place, name, number and track, and stills of the page around the new ones
  komp_further166.py ends <run folder>     N2, N3: in the menu each new slider to its low end, its high end, by R back. Row, text and engine have to be equal, a still of each end
  komp_further166.py level <run folder>    N6: own numbers, then the levels of shadows, textures and distance. The fog and the blur stay
  komp_further166.py back <run folder>     N5: a change of each, then out without «Применить изменения». The numbers from before stand in the engine and in the fog
  komp_further166.py blur <run folder>     N11: the row «Размытие в движении» is the switch, «Сила размытия» below it the strength. Neither moves the other, no level of the last group does
  komp_further166.py keep <run folder>     N4, first half: a number of its own for each and the blur on, «Применить изменения», out. OWN below
  komp_further166.py kept <run folder>     N4, second half, after a new start of the game: the same numbers in the rows, in the engine and in the fog

Works behind komp_hidden.py --join in the open game, after komp_menu166.py in <package> with the scripts of the branch and the fog script of tools/pack050/fog_distance.py.
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_menu166 import BACK, FIND, RESET, Menu  # noqa: E402

FOG = "KrinikOblivionGraphics.FogDistance"
NEW = {"r.Shadow.Virtual.SMRT.RayCountLocal", "r.VolumetricCloud.ViewRaySampleMaxCount", "r.MotionBlur.Scale", FOG}      # the page has sliders of the game as well
ROWS = FIND + r""" local out={} for i,w in ipairs(rows) do local c=cvar(w) local name=class(w):find("Category") and "" or w:GetSettingRow().Name:ToString()
  if c~="" then local b=w.Slider.SettingData.ScrollbarValueProperties out[#out+1]=("%d|%s|%s|%.4g|%.4g|%.4g|%.4g"):format(i,c,name,w.Slider.SettingData.Value,b.MinValue,b.MaxValue,b.StepSize)
  else out[#out+1]=("%d|-|%s"):format(i,name) end end return table.concat(out,"\n") """
# arg: the name of the number, and a value or - to look only. Row, text and engine, for the fog where it begins.
SET = FIND + r"""
 local name,x=arg:match("^(%S+) (%S+)$")
 for _,w in ipairs(rows) do if cvar(w)==name then
  if x~="-" then menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:SetFocus() list:ScrollWidgetIntoView(w,false,2,0)
   w.Slider.Slider:SetValue(tonumber(x)) w.Slider:HandleOnValueChanged(tonumber(x)) end    -- the way of a drag: the handle first, then the event that hands the number on
  local engine
  if name:find("FogDistance",1,true) then for _,f in ipairs(FindAllOf("ExponentialHeightFogComponent") or {}) do if valid(f) then engine=f.StartDistance break end end
  else engine=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"):GetConsoleVariableFloatValue(name) end
  return ("%.4g|%s|%.6g"):format(w:GetCurrentWidgetValue(),w.Slider.EditableText:GetEditableText():GetText():ToString(),engine or -1)
 end end return "no row" """


BLUR, QUALITY = "r.MotionBlur.Scale", "r.MotionBlurQuality"
OWN = {"r.Shadow.Virtual.SMRT.RayCountLocal": 9, "r.VolumetricCloud.ViewRaySampleMaxCount": 256, BLUR: .3, FOG: 2}
ASK = r""" return ("%.6g"):format(StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"):GetConsoleVariableFloatValue(arg)) """
SAVE = FIND + r""" menu:TrySaveAll() return "saved" """


def number(text):
    return float(text.replace(",", ".").strip() or "nan")


class Further(Menu):
    def rows_of(self):
        lines = [x.split("|") for x in self.lua(ROWS)[3:].splitlines()]
        return lines, [x for x in lines if x[1] in NEW]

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
        self.note("N1 the new rows", len(new) == len(NEW), len(new), [x[2] for x in new])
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


    def asked(self, name):
        return float(self.lua(ASK, name)[3:])

    def blur(self):
        self.page()
        print("SEE at the start: switch", self.asked(QUALITY), "strength", self.set(BLUR))
        for turn, wanted in ((1, 2), (0, 0), (1, 2)):
            self.choose(QUALITY, turn, 1.5)
            for x in (.3, 1, 0):
                got = self.set(BLUR, x, .8)
                self.note("N11 the switch is the game's, the strength ours", self.asked(QUALITY) == wanted and abs(got[2] - x) < .011 and abs(got[1] - x) < .011, "switch", turn, self.asked(QUALITY), "strength", x, got)
        self.set(BLUR, .3, .8)
        for level in "0 1 2 3".split():
            self.choose("GraphicsOptions.PostProcessQuality", level)
            self.note("N11 a level of the last group moves neither", self.asked(QUALITY) == 2 and abs(self.set(BLUR)[2] - .3) < .011, level, self.asked(QUALITY), self.set(BLUR))
        self.still("n11_page", 3840)
        self.note("N11 the world, nothing is kept", *self.leave())
        print("SEE after leaving: switch", self.asked(QUALITY), "strength", self.asked(BLUR))

    def keep(self):
        self.page()
        self.choose(QUALITY, 1, 1.5)
        for name, x in OWN.items():
            self.set(name, x)
        print("SEE", self.lua(SAVE))
        time.sleep(3)
        self.note("N4 kept, the world", *self.leave())
        print("SEE kept: switch", self.asked(QUALITY), {n: self.asked(n) for n in OWN if n != FOG})

    def kept(self):
        print("SEE before the page: switch", self.asked(QUALITY), {n: self.asked(n) for n in OWN if n != FOG})
        self.page()
        for name, x in OWN.items():
            got = self.set(name)
            fits = abs(got[2] - (200000 * x + max(0, x - 1) * 20000)) < 5000 if name == FOG else abs(got[2] - x) < .011
            self.note("N4 after a new start", fits and abs(got[0] - x) < .011 and abs(got[1] - x) < .011, name, "wanted", x, got)
        self.note("N4 the switch of the blur after a new start", self.asked(QUALITY) == 2, self.asked(QUALITY))
        self.leave()


if __name__ == "__main__":
    step, folder = sys.argv[1:3]
    getattr(Further(Path(folder)), step)()
