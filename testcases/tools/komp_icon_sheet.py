"""From the shots of komp_icon_shot.py to the pictures of the pack, and a sheet «old and new» for the eye. No game. [NOT-TESTED on shots of the game]

  komp_icon_sheet.py cut <run folder> <shots.json> <folder> [picked.json]     every shot becomes <folder>/<path of the picture>.webp, 512 x 512, clear ground, lossless. That is the
                                                      layout of own_icons in the pack. A shot that serves several pictures is laid at every place. What looks wrong is named
  komp_icon_sheet.py views <run folder> <shots.json> <out.webp>               every view of every shot, cut, in the size of the bag: which one is the best?
  komp_icon_sheet.py sheet <folder> <drawings> <out.webp> [names.json] [part of a path] ...    the drawing of the game above, the new picture below, on the paper of the bag

picked.json: {label: {"yaw": 90, "exposure": -5, "turn": 0, "lower": 1}}, what is not named stays as it is: the first view of the shot, exposure -5.
names.json: {path of the picture: words under it}. <drawings> is the folder komp_icon_list.py unpack has made.
"""
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
STEP = KUMM / ".work/ft_clothes_icons/tools/pack050/oblivion_ui.py"
ICONS, PAPER, INK = "menus/icons/", (214, 206, 196), (60, 44, 34)
SIZE, EXPOSURE = 512, -5
DARK, BRIGHT = 0.07, 0.80           # the mean light of a thing, 0 to 1. The black robe has its place above the first one


def one(folder, shot, picked, yaw=None):
    from komp_icon_shot import alone
    own = picked.get(shot["label"], {})
    return alone(folder, shot["label"], yaw if yaw is not None else own.get("yaw", shot["views"][0][0]), own.get("exposure", EXPOSURE), float(own.get("turn", 0)), float(own.get("lower", 1)),
                 shot["kind"] == "amulet")


def cut(folder, plan, target, picked=None):
    rows, picked = json.loads(Path(plan).read_text("utf8")), json.loads(Path(picked).read_text("utf8")) if picked else {}
    strange = picked.keys() - {x["label"] for x in rows}
    if strange:
        raise SystemExit(f"picked.json names no shot: {sorted(strange)}")
    done, look = 0, []
    for shot in rows:
        try:
            picture, wrong, light = one(folder, shot, picked)
        except (FileNotFoundError, AssertionError) as e:
            look.append(f"{shot['label']}: NO PICTURE, {str(e)[-90:]}")
            continue
        if not DARK < light < BRIGHT:
            wrong = wrong + [f"light {light:.2f}"]
        look += [f"{shot['label']}: {x}" for x in wrong]
        small = picture(SIZE)
        for path in shot["pictures"]:
            file = Path(target) / path[len(ICONS):].replace(".uasset", ".webp")
            file.parent.mkdir(parents=True, exist_ok=True)
            small.save(file, lossless=True, method=6)
            done += 1
    print(done, "pictures of", sum(len(x["pictures"]) for x in rows), "to look at:", len(look))
    print("\n".join("LOOK " + x for x in look))


def words(pen, at, text, font, wide):
    """Words under a picture, in lines that fit."""
    line, y = "", at[1]
    for word in text.split():
        if line and pen.textlength(line + " " + word, font=font) > wide:
            pen.text((at[0], y), line, INK, font)
            line, y = "", y + font.size + 4
        line = (line + " " + word).strip()
    pen.text((at[0], y), line, INK, font)


def views(folder, plan, out):
    from PIL import Image, ImageDraw, ImageFont
    font, side = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 20), 256
    rows = json.loads(Path(plan).read_text("utf8"))
    wide = max(len(x["views"]) for x in rows)
    page = Image.new("RGBA", ((side + 20) * wide + 20, (side + 50) * len(rows) + 20), PAPER + (255,))
    pen = ImageDraw.Draw(page)
    for y, shot in enumerate(rows):
        for x, (yaw, pitch) in enumerate(shot["views"]):
            at = (20 + (side + 20) * x, 20 + (side + 50) * y)
            try:
                picture, wrong, light = one(folder, shot, {}, yaw)
                page.alpha_composite(picture(side), at)
                pen.text((at[0], at[1] + side + 4), f"{shot['label'][-22:]} {yaw}/{pitch} {light:.2f} {' '.join(wrong)}", INK, font)
            except (FileNotFoundError, AssertionError) as e:
                pen.text(at, str(e)[-60:], (160, 30, 20), font)
    page.convert("RGB").save(out, quality=92)
    print("SEE", out, page.size)


def sheet(folder, drawings, out, names=None, *parts):
    from PIL import Image, ImageDraw, ImageFont
    step = runpy.run_path(str(STEP))
    old, names = step["assets"](drawings), json.loads(Path(names).read_text("utf8")) if names and names != "-" else {}
    paths = [ICONS + p.relative_to(folder).as_posix().replace(".webp", ".uasset") for p in sorted(Path(folder).rglob("*.webp"))]
    paths = sorted((p for p in paths if not parts or any(x in p for x in parts)), key=lambda p: (list(names).index(p[len(ICONS):-7]) if p[len(ICONS):-7] in names else len(names), p))
    side, gap, under, many = 256, 24, 66 if names else 30, 6 if len(paths) <= 18 else 12
    font, title = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 24 if names else 13), ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 26)
    high = 2 * side + under + 3 * gap
    page = Image.new("RGBA", (110 + (side + gap) * many, high * -(-len(paths) // many) + gap), PAPER + (255,))
    pen = ImageDraw.Draw(page)
    for i, path in enumerate(paths):
        x, y = 110 + (side + gap) * (i % many), gap + high * (i // many)
        if i % many == 0:
            pen.text((14, y + side // 2 - 16), "Было", INK, title)
            pen.text((14, y + side + gap + side // 2 - 16), "Стало", INK, title)
        page.alpha_composite(step["image"](*step["levels"](old[path])[0][1:]).resize((side, side)), (x, y))
        with Image.open(Path(folder) / path[len(ICONS):].replace(".uasset", ".webp")) as new:
            page.alpha_composite(new.convert("RGBA").resize((side, side), Image.Resampling.LANCZOS), (x, y + side + gap))
        short = path[len(ICONS):-7]
        words(pen, (x, y + 2 * side + gap + 6), names.get(short, short), font, side)
    page.convert("RGB").save(out, quality=93)
    print("SEE", out, page.size, len(paths), "things")


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    steps = {"cut": cut, "views": views, "sheet": sheet}
    if word not in steps:
        raise SystemExit(__doc__)
    sys.path.insert(0, str(HERE))
    steps[word](*rest)
