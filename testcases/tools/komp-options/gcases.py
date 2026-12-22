"""gcases.py <run> <case>: slider cases by keyboard. Rows are counted in enabled rows from the top of the Graphics page."""
import sys
import time

sys.path.insert(0, "testcases/tools")
from komp_options import Options, READ
from PIL import Image

RUN = ".work/komp042/_work/runs/" + sys.argv[1]
ROW = {"cap": 2, "fov1": 6, "fov3": 7, "foliage": 14, "shadows": 15, "grass": 16, "rays": 17, "shrubs": 18, "grassfar": 19, "objects": 20,
       "lights": 21, "nanite": 22, "shadowfar": 23, "sky": 24, "mid": 25, "exposure": 26}
NEW = ("grass", "rays", "shrubs", "grassfar", "objects", "lights", "nanite", "shadowfar", "sky", "mid", "exposure")
CVAR = {"sky": "r.SkylightIntensityMultiplier", "mid": "r.Color.Mid", "exposure": "r.EyeAdaptation.LensAttenuation", "grass": "grass.DensityScale",
        "shrubs": "foliage.DensityScale", "cap": "t.MaxFPS", "fov1": "Altar.FirstPersonFOV", "fov3": "Altar.ThirdPersonFOV",
        "foliage": "sg.FoliageQuality", "lights": "r.LightMaxDrawDistanceScale", "option": "Altar.GraphicsOptions.FrameRateLimit"}
UP, DOWN, LEFT, RIGHT, ESC, APPLY = 0x26, 0x28, 0x25, 0x27, 0x1B, ord("F")
g = Options(RUN)
g.say = lambda *a: None
at = None


def enter(label="page"):
    global at
    g.open(label)
    at = 0


def go(name):
    global at
    want = ROW[name]
    while at != want:
        g.key(DOWN if at < want else UP, .04)
        at += 1 if at < want else -1


def press(code, n=1):
    for _ in range(n):
        g.key(code, .04)


def values(*names):
    text = g.lua(READ, " ".join(CVAR[n] for n in names))
    out = {n: float(line.split("=")[1]) for n, line in zip(names, text[3:].splitlines())}
    print(time.strftime("%H:%M:%S"), {k: round(v, 3) for k, v in out.items()}, flush=True)
    return out


def shown(*names):
    rows = {r[0]: r[3] for r in g.rows("rows_tmp")} if False else {}
    text = g.lua(__import__("komp_options").ROWS, "")
    for line in text[3:].splitlines():
        c = line.split("\t")
        rows[c[0]] = (c[2], c[3])
    print("   label", {n: rows.get(CVAR[n] if n != "cap" else CVAR["option"]) for n in names}, flush=True)


def sheet(files, name, box, columns=2):
    ims = [Image.open(g.run / f).convert("RGB").crop(box) for f in files]
    w, h = ims[0].size
    s = Image.new("RGB", (w * columns, h * ((len(ims) + columns - 1) // columns)))
    for i, m in enumerate(ims):
        s.paste(m, ((i % columns) * w, (i // columns) * h))
    s.save(g.run / name, quality=88)
    print(name, s.size)


def texts():
    enter("texts_00")
    for n in NEW:
        go(n)
        time.sleep(.15)
        g.still("text_" + n)
    sheet([f"text_{n}.webp" for n in NEW], "texts_sheet.webp", (940, 160, 1500, 460), 3)
    press(ESC)


def cancel():   # G4
    values("sky", "grass", "cap", "option")
    enter()
    go("sky")
    press(RIGHT, 4)
    values("sky")
    shown("sky")
    g.still("G4_changed")
    press(ESC)
    time.sleep(1)
    g.still("G4_question")


def apply_light():   # G3, first half
    enter()
    for name, code, n in (("sky", RIGHT, 4), ("mid", LEFT, 2), ("exposure", RIGHT, 3)):
        go(name)
        press(code, n)
    values("sky", "mid", "exposure")
    shown("sky", "mid", "exposure")
    press(APPLY)
    time.sleep(1)
    g.still("G3_applied")


def group():   # G7
    enter()
    values("foliage", "grass", "shrubs")
    go("grass")
    press(RIGHT, 5)
    values("foliage", "grass", "shrubs")
    shown("grass", "shrubs")
    go("foliage")
    for code in (LEFT, RIGHT, RIGHT, LEFT):
        press(code)
        time.sleep(.5)
        values("foliage", "grass", "shrubs")
        shown("grass", "shrubs")
    g.still("G7_group")


def fov():   # G8
    enter()
    for name in ("fov1", "fov3"):
        go(name)
        values(name)
        shown(name)
        g.key(LEFT, 6)
        values(name)
        shown(name)
        g.still(f"G8_{name}_low")
        g.key(RIGHT, 9)
        values(name)
        shown(name)
        g.still(f"G8_{name}_high")


def cap():   # G6, then G5
    enter("EN_page")
    values("cap", "option")
    shown("cap")
    press(ESC)
    time.sleep(1)
    print("left untouched")
    values("cap", "option")
    enter("G5_page")
    go("cap")
    press(LEFT)
    values("cap", "option")
    shown("cap")
    g.key(LEFT, 5)
    values("cap", "option")
    shown("cap")
    g.key(RIGHT, 9)
    values("cap", "option")
    shown("cap")
    press(LEFT)
    values("cap", "option")
    shown("cap")
    press(RIGHT)
    g.still("G5_inf")


def grass():   # G2
    enter("G2_page")
    go("grass")
    values("grass")
    for code in (RIGHT, RIGHT, LEFT):
        press(code)
        values("grass")
        shown("grass")
    g.still("G2_keys")


CVAR.update(objects="r.ViewDistanceScale", nanite="r.Nanite.MaxPixelsPerEdge", shadowfar="r.Shadow.DistanceScale", grassfar="grass.CullDistanceScale",
            rays="r.Shadow.Virtual.SMRT.RayCountDirectional", shadows="sg.ShadowQuality", effects="sg.EffectsQuality")
GROUP = ("grass", "shrubs", "grassfar", "objects", "lights", "nanite", "shadowfar", "rays")


def state(label=""):   # read only: levels, engine and labels of the eight sliders that belong to a quality group
    print(label)
    values("foliage", "shadows", "effects")
    values(*GROUP)
    shown(*GROUP)


def back():
    press(ESC)
    time.sleep(1.5)


def saved():   # G10, first half: a level, Apply, leave, open again without touching anything
    enter()
    go("grass")
    press(RIGHT, 7)
    go("foliage")
    press(LEFT)
    time.sleep(.6)
    state("level one down")
    press(APPLY)
    time.sleep(1)
    g.still("G10_applied")
    back()
    state("left")
    enter("G10_again")
    state("opened again")
    back()
    state("left again")


def own():   # G11: own numbers survive two visits
    g.ready()
    recording=g.record("visit_twice",42)
    enter()
    go("grass")
    press(RIGHT, 7)
    go("nanite")
    press(RIGHT, 4)
    state("own numbers")
    expected=values("grass","nanite")
    press(APPLY)
    time.sleep(1)
    back()
    for n in (1, 2):
        enter(f"G11_visit{n}")
        state(f"visit {n}")
        assert values("grass","nanite")==expected
        back()
    state("in the world")
    assert values("grass","nanite")==expected
    assert recording.wait(25)==0


def undo():   # G12: a level after an own number, then Cancel. The question is answered with esc.py
    state("before")
    enter()
    go("foliage")
    press(LEFT)
    time.sleep(.6)
    state("level one down, not applied")
    press(ESC)
    time.sleep(1)
    g.still("G12_question")


def reset():   # answers the question after Esc with the middle button
    press(ESC)
    time.sleep(1)
    g.click(834 * 2.4, 518 * 2.4)
    time.sleep(1.5)


def groups():   # G13: the overall level to Low and Ultra, then shadows one down
    ROW["overall"] = 10
    enter()
    go("overall")
    for code, n, name in ((LEFT, 4, "low"), (RIGHT, 3, "ultra")):
        press(code, n)
        time.sleep(.8)
        state(name)
        g.still("G13_" + name)
    go("shadows")
    press(LEFT)
    time.sleep(.6)
    state("shadows one down")
    reset()
    state("after reset")


def sign():   # G5 and the sign of no limit: upper bound, no limit, upper bound, no limit
    enter("G5_page")
    go("cap")
    values("cap", "option")
    g.still("sign_start")
    for i, code in enumerate((LEFT, RIGHT, LEFT, RIGHT)):
        press(code)
        time.sleep(.3)
        values("cap", "option")
        shown("cap")
        g.still(f"sign_{i}")


def cap240():
    """G15/G16: check the real option, the engine and the focused row through Reset and Apply."""
    g.ready()
    from komp_live import scene
    for cmd in ('tcai','tai'):
        assert scene.send('kcscmd',cmd)=='OK submitted'
    def observe(label, expected):
        time.sleep(.45)
        current=values("cap","option")
        shown("cap")
        g.still(label,1920)
        assert current==dict(cap=expected,option=expected),(label,current)
    recording=g.record("cap240",31)
    enter("legacy")
    go("cap")
    observe("old240",240)
    press(LEFT)
    observe("down235",235)
    press(LEFT,6)
    observe("ordinary205",205)
    reset()
    values("cap","option")
    enter("after_reset")
    go("cap")
    observe("reset240",240)
    press(RIGHT)
    observe("unlimited",0)
    press(LEFT)
    observe("return240",240)
    g.key(LEFT,5)
    observe("minimum",30)
    g.key(RIGHT,7)
    observe("maximum",0)
    press(LEFT)
    observe("end240",240)
    press(APPLY)
    time.sleep(1)
    back()
    assert recording.wait(15)==0
    g.ready()
    values("cap","option")


globals()[sys.argv[2]]()
