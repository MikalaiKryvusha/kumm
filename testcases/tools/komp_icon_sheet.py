"""From the shots of komp_icon_shot.py to the pictures of the pack, and a sheet «old and new» for the eye. No game. [NOT-TESTED on shots of the game]

  komp_icon_sheet.py cut <run folder> <shots.json> <folder> [picked.json]     every shot becomes <folder>/<path of the picture>.webp, 512 x 512, clear ground, lossless. That is the
                                                      layout of own_icons in the pack. A shot that serves several pictures is laid at every place. What looks wrong is named
  komp_icon_sheet.py views <run folder> <shots.json> <out.webp>               every view of every shot, cut, in the size of the bag: which one is the best?
  komp_icon_sheet.py sheet <folder> <drawings> <out.webp> [names.json] [part of a path] ...    the drawing of the game above, the new picture below, on the paper of the bag

  komp_icon_sheet.py show <pairs.json> <drawings> <out.webp> [still]          for Nikolai: two bags side by side, today and with the new pictures, in the true size of 4K, and every
                                                      pair large. The paper comes from a still of the bag, the letters are those of the game
pairs.json: {"title": the question, "things": [{"name": Russian words, "old": path of the picture today, "new": file of the new one}]}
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
                 shot["kind"] == "amulet", pair=own.get("pair", False))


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


STILL = KUMM / ".work/sliders8/runs/j1/icons_one.webp"          # 3840 x 2160, the rows begin at 741 and are 108 high, between 905 and 1215 the paper is empty
LETTERS = KUMM / ".work/m166/fonts/OblivionRemastered/Content/Art/Fonts/KingthingsPetrockPro/KingthingsPetrockPro.ufont"


def show(pairs, drawings, out, still=STILL):
    from PIL import Image, ImageDraw, ImageFont, ImageOps
    step = runpy.run_path(str(STEP))
    order, old = json.loads(Path(pairs).read_text("utf8")), step["assets"](drawings)
    things, row, icon, wide, large, gap = order["things"], 108, 96, 690, 236, 30
    name, head, title = (ImageFont.truetype(str(LETTERS), size) for size in (47, 54, 64))
    with Image.open(still) as opened:
        paper = opened.convert("RGB")
    strips = [paper.crop((905, 741 + row * k, 1215, 741 + row * (k + 1))) for k in range(8)]

    def line(k):
        whole, x, strip = Image.new("RGB", (wide, row)), 0, strips[k % 8]
        while x < wide:
            whole.paste(strip, (x, 0))
            strip, x = ImageOps.mirror(strip), x + strip.width
        return whole.convert("RGBA")

    def today(thing):
        return step["image"](*step["levels"](old[ICONS + thing["old"] + ".uasset"])[0][1:])

    def fresh(thing):
        with Image.open(thing["new"]) as opened:
            return opened.convert("RGBA")
    columns = 3
    high = max(row * len(things), -(-len(things) // columns) * (large + 74)) + 260
    page = Image.new("RGBA", (2 * (wide + gap) + gap + columns * (2 * large + 2 * gap) + gap, high), PAPER + (255,))
    pen = ImageDraw.Draw(page)
    pen.text((gap, 26), order["title"], INK, title)
    for column, (words_, picture) in enumerate((("Сейчас в сумке", today), ("С новыми рисунками", fresh))):
        x = gap + column * (wide + gap)
        pen.text((x + 10, 130), words_, INK, head)
        for k, thing in enumerate(things):
            y = 220 + row * k
            page.paste(line(k), (x, y))
            page.alpha_composite(picture(thing).resize((icon, icon), Image.Resampling.LANCZOS), (x + 8, y + 6))
            pen.text((x + 124, y + 28), thing["name"], (76, 50, 38), name)
    left = 2 * (wide + gap) + 2 * gap
    pen.text((left, 130), "Крупно: сейчас и станет", INK, head)
    for k, thing in enumerate(things):
        x, y = left + (k % columns) * (2 * large + 2 * gap), 220 + (k // columns) * (large + 74)
        page.alpha_composite(today(thing).resize((large, large), Image.Resampling.LANCZOS), (x, y))
        page.alpha_composite(fresh(thing).resize((large, large), Image.Resampling.LANCZOS), (x + large + 6, y))
        pen.text((x + 10, y + large + 6), thing["name"], (76, 50, 38), name)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    page.convert("RGB").save(out, quality=93)
    print("SEE", out, page.size, len(things), "things")


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    steps = {"cut": cut, "views": views, "sheet": sheet, "show": show}
    if word not in steps:
        raise SystemExit(__doc__)
    sys.path.insert(0, str(HERE))
    steps[word](*rest)
