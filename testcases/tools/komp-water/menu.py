"""The switch «Ray-traced water» of the Graphics page in the installed game, cases W1 to W13 of testcases/TC_komp_water_rays.md.

  menu.py start <run> [again]        the files of feature/water-rays over the installed 0.4.2, the game through Play, the lake of his save.
                                     `again` goes on with the settings the run before has left, for W3
  menu.py page <run> <label>         options, Graphics, the row of the water into view with the mouse wheel, a still
  menu.py click <run> on|off         the arrow of the row with the mouse, as a player
  menu.py row <run>                  every switch of the page: command, choice, place
  menu.py step <run> <command> <n>   another row with fixed choices to choice n through its own arrows, e.g. ReflectionQuality 0
  menu.py leave <run>                Escape until the world runs again
  menu.py vars <run> <label>         the variables of rays.py and the saved settings, <label>.json
  menu.py diff <run> <a> <b>         what differs between two of them, without the game
  menu.py log <run>                  lines of KrinikOblivionGraphics
  menu.py stop <run>                 quit, saves back, files out

The caller holds the lock kumm-water. A step that fails leaves the game open. [NOT-TESTED]
"""
import json
import os
from pathlib import Path
import re
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import komp_session as session  # noqa: E402
from komp_live import Live, scene, user  # noqa: E402
from komp_options import OPEN  # noqa: E402
from rays import NAMES, R  # noqa: E402

ROOT = HERE.parents[2]
RUNS, WHO = ROOT / ".work/water_menu/runs", "kumm-water"
BRANCH = ROOT / ".work/ft_water_rays"
TABLES = ROOT / ".work/water_menu/withwater"  # graphics_sliders.py <game> <this folder> --water
KEY = "KrinikOblivionGraphics.WaterRays"
ALL = [*NAMES, R + "Allow", "r.RayTracing.Nanite.ForceUpdateVisible", "Altar.GraphicsOptions.ReflectionQuality", "Altar.GraphicsOptions.EnableHardwareRaytracing",
       "sg.ReflectionQuality", "grass.DensityScale", "r.ViewDistanceScale"]
VARS = """
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local out={}
 for n in arg:gmatch("%S+") do out[#out+1]=n.."="..tostring(k:GetConsoleVariableFloatValue(n)) end
 local s=FindFirstOf("AltarGameUserSetting")
 for _,m in ipairs({"SavedSettings","DefaultSavedSettings"}) do
  local has=s[m]:Contains("KrinikOblivionGraphics.WaterRays")
  out[#out+1]=m.."="..(has and s[m]:Find("KrinikOblivionGraphics.WaterRays"):get():ToString() or "none")
 end
 return table.concat(out," ")
"""
# The page may keep rows of earlier visits in memory. Only those with a parent belong to it, bug 257.
ROWS = """
 local help=StaticFindObject("/Script/UMG.Default__SlateBlueprintLibrary") local out={}
 local function place(w)
  local g=w:GetCachedGeometry() local a,b,size={},{},help:GetLocalSize(g)
  help:LocalToViewport(controller(),g,{X=0,Y=0},a,b)
  local e,f={},{}
  help:LocalToViewport(controller(),g,{X=size.X,Y=size.Y},e,f)
  return ("%.0f %.0f %.0f %.0f"):format(a.X,a.Y,e.X,e.Y)
 end
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_StepsWidget_C") or {}) do
  if valid(w) then local p=w:GetParent()
   if valid(p) then
    local ok,row=pcall(function() return w:GetSettingRow() end)
    local command=ok and row.StepProperties.Steps[1].Command.ConsoleCommand:ToString() or "no row "..tostring(row)
    out[#out+1]=table.concat({command,tostring(w:GetCurrentWidgetValue()),w.SettingsLabel:GetText():ToString(),place(w),place(w.LeftArrowButton),place(w.RightArrowButton),tostring(w:IsLocked())},"\\t")
   end
  end
 end
 return table.concat(out,"\\n")
"""


def files():
    """{installed path: body} changed, {path: body} added. The Lua parts come fresh from the branch, the table from TABLES."""
    import komp_dev_files as dev
    step = runpy.run_path(str(BRANCH / "tools/pack050/water.py"))
    lua = runpy.run_path(str(BRANCH / "tools/pack041/mod_versions.py"))["prepared_lua"]((step["SOURCES"] / "main.lua").read_bytes(), step["RECORD"])
    language = json.loads(dev.RECEIPT.read_bytes())["language"]
    changed = {step["MAIN"]: lua, step["VERSION"]: (json.dumps(step["RECORD"], indent=2) + "\n").encode()}
    changed |= {step["TABLE"] + end: (TABLES / language / (Path(step["TABLE"]).name + end)).read_bytes() for end in (".ucas", ".utoc")}
    return {dev.GAME / p: b for p, b in changed.items()}, {dev.GAME / step["RAYS"]: (step["SOURCES"] / "WaterRays.lua").read_bytes()}


def start(name, again=""):
    import komp_dev_files as dev
    dev.install("water", *files())
    os.environ["KOMP_CALM"] = "1"
    session.start(RUNS / name, WHO, ROOT / (".work/water_menu/kept_saves" if again else ".work/save276/overlay_clean"))


def stop(name):
    import komp_dev_files as dev
    session.stop(RUNS / name)
    dev.remove("water")


class Menu(Live):
    def rows(self):
        text = self.lua(ROWS)
        assert text.startswith("OK"), text
        out = []
        for line in text[3:].splitlines():
            command, value, title, *places, locked = line.split("\t")
            out.append(dict(command=command, value=float(value), title=title, locked=locked, row=places[0], left=places[1], right=places[2]))
        return out

    def find(self, part):
        got = [r for r in self.rows() if part in r["command"]]
        assert len(got) == 1, f"{part}: {len(got)} rows"
        return {k: [float(x) for x in v.split()] if k in ("row", "left", "right") else v for k, v in got[0].items()}

    def into_view(self, part):
        """The mouse wheel over the list. The list shows about y 330 to 1900 of a 4K picture."""
        user.SetCursorPos(1300, 1100)
        for _ in range(60):
            top, bottom = self.find(part)["row"][1::2]
            if 420 < top and bottom < 1800:
                return self.find(part)
            user.mouse_event(0x0800, 0, 0, 120 if top <= 420 else -120 & 0xFFFFFFFF, 0)
            time.sleep(.25)
        raise AssertionError("the row does not come into view: " + part)

    def page(self, label):
        self.focus()
        self.lua(OPEN)
        time.sleep(2)
        self.click(1920, 233)
        time.sleep(1.5)
        row = self.into_view(KEY)
        self.say(row)
        self.still(label)

    def arrow(self, part, side):
        row = self.into_view(part)
        x1, y1, x2, y2 = row["row"]
        user.SetCursorPos(round((x1 + x2) / 2), round((y1 + y2) / 2))  # the arrows appear under the mouse
        time.sleep(.3)
        x1, y1, x2, y2 = self.find(part)[side]
        self.click((x1 + x2) / 2, (y1 + y2) / 2)

    def step(self, part, wanted):
        for _ in range(5):
            now = self.find(part)["value"]
            if now == float(wanted):
                return self.say(part, "stands at", now)
            self.arrow(part, "right" if now < float(wanted) else "left")
            time.sleep(.4)
        raise AssertionError(f"{part} stays at {now}")

    def leave(self):
        for _ in range(4):
            if "false" in self.lua("return tostring(FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing())"):
                return
            self.key(0x1B)
            time.sleep(1.5)
        self.still("stays_open")
        raise AssertionError("the menu stays open")

    def vars(self, label):
        answer = self.lua(VARS, " ".join(ALL))
        assert answer.startswith("OK "), answer
        got = dict(p.split("=") for p in answer[3:].split())
        (self.run / (label + ".json")).write_text(json.dumps(got, indent=1))


def diff(name, a, b):
    one, two = (json.loads((RUNS / name / (n + ".json")).read_text()) for n in (a, b))
    rows = [f"   {k}: {one.get(k)} -> {two.get(k)}" for k in {**one, **two} if one.get(k) != two.get(k)]
    print(f"{a} against {b}: {len(rows)} differ", *rows, sep="\n")


def log(name):
    text = scene.channel.log if session.running() else RUNS / name / "logs/UE4SS.log"
    for line in Path(text).read_text("utf-8", "replace").splitlines():
        if re.search(r"KrinikOblivionGraphics|Ref was not|[Ee]rror.*Graphics", line) and "KompScene]" not in line:
            print(line[:240])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    what, name, *more = sys.argv[1:]
    if what in ("start", "stop", "diff", "log"):
        globals()[what](name, *more)
    else:
        game = Menu(RUNS / name)
        if what == "click":
            game.arrow(KEY, {"on": "right", "off": "left"}[more[0]])
            time.sleep(2.5)
            game.say(game.find(KEY))
        elif what == "row":
            print(*game.rows(), sep="\n")
        else:
            getattr(game, what)(*more)
