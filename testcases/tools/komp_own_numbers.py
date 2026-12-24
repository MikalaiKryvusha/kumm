"""Does every slider of ours keep the player's number over a restart, whatever the quality levels are? The class of KUMM bug 301. [NOT-TESTED in the game]

  komp_own_numbers.py <run folder> put <level 0..3> default|own <numbers.json>   the quality groups to this level, then every slider of ours to the default of its row by R, or to a number that is
                                                                                 neither the default nor the number of any level. «Применить изменения», out. What was set goes to the file
  komp_own_numbers.py <run folder> read <numbers.json>                           after a new start: the engine before the page of graphics, then row, text and engine with the page open, in the menu
                                                                                 «Графика», after leaving, and with the page open a second time
  komp_own_numbers.py <run folder> engine <numbers.json> <word>                  the engine alone, no page is opened
  komp_own_numbers.py <run folder> saved <numbers.json>                          nothing is set: the numbers of the player's own settings file are written down, then read as above

Bug 301 had two halves. The mark of the first start did not outlive a restart, and building the page the game applies the levels once more and leaves out every slider that stands on
the default of its table. The second half is seen by `put 3 default` alone: a number of one's own is given to the engine again by the game itself. So both kinds are asked, and a low
level beside the high one.

Works behind komp_hidden.py --join in the open game, after komp_menu166.py. The fog has no number of the engine: row and text are compared, the start of the fog is printed.
"""
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_further166 import FOG, SAVE, Further  # noqa: E402
from komp_menu166 import BACK, FIND, RESET  # noqa: E402

GROUPS = ("ViewDistanceQuality", "EffectsQuality", "FoliageQuality", "ShadowQuality", "TextureQuality", "GlobalIlluminationQuality", "ReflectionQuality", "PostProcessQuality")
# Every number a quality level gives to a slider of ours, `levels` of main.lua: an own number is none of them, else the case could not tell who has set it.
LEVELS = {.1, .2, .4, .5, .6, .7, .8, .85, 1, 1.5, 4, 8, 16}
OURS = ("grass.DensityScale", "foliage.DensityScale", "grass.CullDistanceScale", "r.ViewDistanceScale", "r.LightMaxDrawDistanceScale", "r.Nanite.MaxPixelsPerEdge", "r.Shadow.DistanceScale",
        "r.Shadow.Virtual.SMRT.RayCountDirectional", "r.Shadow.Virtual.SMRT.RayCountLocal", "r.SkylightIntensityMultiplier", "r.Color.Mid", "r.EyeAdaptation.LensAttenuation",
        "r.VolumetricCloud.ViewRaySampleMaxCount", "r.MotionBlur.Scale", FOG)
KEPT = r""" local s=FindFirstOf("AltarGameUserSetting") local out={}
 for name in arg:gmatch("%S+") do out[#out+1]=name.."="..(s.SavedSettings:Contains(name) and s.SavedSettings:Find(name):get():ToString() or "-") end return table.concat(out," ") """
LIGHT = FIND + r""" for _,w in ipairs(rows) do if cvar(w)==arg then menu.PageSwitcher:GetCurrentWidget():OnChildHovered(w) w:SetFocus() return "light" end end return "no row" """


def own_number(default, low, high, step):
    """The first number of the track from 0.35 of its length on that no level and no default gives."""
    n = round((high - low) * .35 / step)
    while True:
        x = round(low + n * step, 4)
        assert x <= high, (default, low, high, step)
        if all(abs(x - y) > step / 2 for y in (default, *LEVELS)):
            return x
        n += 1


class Numbers(Further):
    def ours(self):
        """name: (now, low, high, step) of our rows on the open page."""
        got = {x[1]: tuple(map(float, x[3:7])) for x in self.rows_of()[0] if x[1] in OURS}
        self.note("the page has every slider of ours", set(got) == set(OURS), sorted(set(OURS) - set(got)) or "")
        return got

    def put(self, level, kind, target):
        self.page()
        for group in GROUPS:
            print("LEVEL", group, self.choose("GraphicsOptions." + group, level, 1.5)[0][:90])
        wanted = {}
        for name, (_, low, high, step) in self.ours().items():
            self.lua(LIGHT, name)
            self.lua(RESET)
            time.sleep(.8)
            default = self.set(name)[0]
            wanted[name] = default if kind == "default" else own_number(default, low, high, step)
            if kind == "own":
                self.set(name, wanted[name])
        self.compare("set", wanted)
        print("SEE", self.lua(SAVE))
        time.sleep(3)
        self.note("the world after it", *self.leave())
        self.engine(wanted, "kept")
        Path(target).write_text(json.dumps({"level": level, "kind": kind, "numbers": wanted}, indent=1), "utf8")

    def saved(self, target):
        got = dict(x.rsplit("=", 1) for x in self.lua(KEPT, " ".join(OURS))[3:].split())
        wanted = {name: float(x) for name, x in got.items() if x != "-"}
        self.note("the settings file knows every slider of ours", len(wanted) == len(OURS), sorted(set(OURS) - set(wanted)) or "", wanted)
        Path(target).write_text(json.dumps({"kind": "saved", "numbers": wanted}, indent=1), "utf8")
        self.read(wanted)

    def compare(self, word, wanted):
        for name, want in wanted.items():
            shown, text, engine = self.set(name)
            fits = abs(shown - want) < .011 and abs(text - want) < .011 and (name == FOG or abs(engine - want) < .011)
            self.note(f"{word}:", fits, name, "wanted", want, "row, text, engine", (shown, text, engine))

    def engine(self, wanted, word):
        got = {name: self.asked(name) for name in wanted if name != FOG}
        wrong = {name: (wanted[name], x) for name, x in got.items() if abs(x - wanted[name]) > .011}
        self.note(f"{word}: the engine", not wrong, "wanted, has:" if wrong else f"{len(got)} numbers", wrong or "")

    def read(self, wanted):
        self.engine(wanted, "before the page")
        self.page()
        self.ours()
        self.compare("page", wanted)
        self.press()
        time.sleep(1)
        self.engine(wanted, "in the menu")
        self.lua(BACK)
        time.sleep(1.6)
        self.note("the world after it", *self.leave())
        self.engine(wanted, "after leaving")
        self.page()
        self.compare("page again", wanted)
        self.leave()


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    game, step, rest = Numbers(Path(sys.argv[1])), sys.argv[2], sys.argv[3:]
    if step == "put":
        game.put(*rest)
    elif step == "saved":
        game.saved(*rest)
    else:
        known = json.loads(Path(rest[0]).read_text("utf8"))["numbers"]
        game.read(known) if step == "read" else game.engine(known, rest[1])
    print("own numbers failed:", game.bad)
