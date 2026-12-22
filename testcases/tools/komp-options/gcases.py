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


globals()[sys.argv[2]]()
