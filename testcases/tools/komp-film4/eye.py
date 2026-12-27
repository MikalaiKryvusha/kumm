"""A free eye beside an open game: stills from any point of the place the hero is in, no travel, no waiting. For finding a shot before it enters shots.json.

  stand.py do <run> eye.py <label> <view> ...        a view is x,y,z>x,y,z[@lens], from and to in units of the game
                                                     or h:back,side,up,ahead,look_up[@lens], metres, behind the hero as he stands
                                                     hour=20.5  weather=rain  hero=x,y,z,yaw  between them changes the world for the views that follow

The stills are <run>/eye_<label>_<n>.webp, 1280 wide, and one numbered sheet beside them.
[TESTED: 27 December 2026 · run f4a, nine sheets of stills in Talos Plaza, at the statue of Kynareth and in the Arena]
"""
import math
from pathlib import Path
import sys
import time

import stage

UP = 'FindFirstOf("VAltarHud"):GetPrimaryGameLayout().GameStack:SetRenderOpacity(0) return "clean"'


def row(view):
    body, _, lens = view.partition("@")
    if body.startswith("h:"):
        return ["F", *map(float, body[2:].split(",")), 0, float(lens or 70), 1]
    a, b = ([float(v) for v in p.split(",")] for p in body.split(">"))
    eye, aim = stage.unreal(a), stage.unreal(b)
    x, y, z = (q - p for p, q in zip(eye, aim))
    return ["A", *eye, math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x)), 0, float(lens or 80), 1]


def main(name, label, *views):
    data, _ = stage.shots()
    r, F = stage.stand(name)
    print("hud", r.g.ask(UP))
    shot, n, made = {"hero": {}, "bars": [1, 1]}, 0, []
    file = r.g.run / "eye.txt"
    for view in views:
        key, _, value = view.partition("=")
        if key == "hour":
            r.con(f"set gamehour to {value}")
            time.sleep(3)
        elif key == "weather":
            r.con("set timescale to 10", "fw " + data["weather"][value])
            time.sleep(16)
            r.con("set timescale to 0")
        elif key == "hero":
            x, y, z, yaw = map(float, value.split(","))
            print("hero", r.g.ask(F.MOVE, f"{x * stage.UNREAL:.0f} {-y * stage.UNREAL:.0f} {z * stage.UNREAL + stage.FOOT:.0f} {yaw - 90}"))
            time.sleep(2)
        elif key == "do":
            r.con(value)
        else:
            n += 1
            file.write_text(" ".join(map(str, row(view))) + "\n", "ascii")
            r.g.ask(stage.lua(shot, file) + ' each(1) return "stands"')
            time.sleep(2.5)
            r.g.still(f"eye_{label}_{n}", 1280)
            made.append(r.g.run / f"eye_{label}_{n}.webp")
    from PIL import Image, ImageDraw, ImageFont
    cols = 2 if len(made) <= 4 else 3
    wide = 1880 // cols
    high = wide * 9 // 16
    sheet = Image.new("RGB", (cols * wide, -(-len(made) // cols) * high))
    for i, picture in enumerate(made):
        im = Image.open(picture).convert("RGB").resize((wide, high))
        ImageDraw.Draw(im).text((8, 4), str(i + 1), font=ImageFont.truetype("arialbd.ttf", 30), fill="yellow", stroke_width=2, stroke_fill="black")
        sheet.paste(im, (i % cols * wide, i // cols * high))
    sheet.save(r.g.run / f"eye_{label}.webp", quality=85)
    print("SHEET", r.g.run / f"eye_{label}.webp")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main(*sys.argv[1:]))
