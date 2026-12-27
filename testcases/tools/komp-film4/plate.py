"""The frame of a caption: the thin white figured frame of film 3 in the style of the menus of Oblivion, chosen by Nikolai then and called back by him now. Nothing stands behind it, a soft shadow alone.

  plate.py <file.webp> <text>      one plate on brown, to be looked at

[OWNER] 27 December 2026 17:17 and 17:19 Minsk · «Подписи красивыми сделаешь? В рамочках?» · «А почему рамку прозрачную не использовать из старых наработок?»
The lines are those of `plate` in KUMM_TEMP/film3/sources/render.py, drawn three times as large and brought down again: there the edges were stairs. The letters are larger than in film 3, for a phone.
[TESTED: 27 December 2026 · looked at over six shots of the film in 4K and at the width of a phone]
"""
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

SMOOTH = 3
WHITE = (255, 254, 248)
AS_DRAWN = 96           # the size of the letters the numbers of the ornament belong to


def ornament(p, wide, high, s):
    """Corners, the peaks above and below and the knots at both ends. wide, high: the plate in the units of the letters of 96, s: pixels of the drawing for one unit."""
    for sx in (1, -1):
        for sy in (1, -1):
            def trace(points, w=3.0, light=240):
                p.line([((x if sx > 0 else wide - x) * s, (y if sy > 0 else high - y) * s) for x, y in points], light, max(1, round(w * s)), "curve")
            trace([(wide / 2, 36), (105, 36), (95, 40), (89, 49), (87, 58), (71, 61), (67, 75), (58, 81), (50, 84), (50, high / 2)])
            trace([(wide / 2, 36), (wide / 2 - 14, 24), (wide / 2 - 28, 36), (wide / 2 - 49, 31), (wide / 2 - 112, 36)])
            trace([(50, high / 2), (35, high / 2 - 15), (50, high / 2 - 30), (60, high / 2 - 15), (50, high / 2)])
            trace([(250, 46), (123, 46), (105, 53), (97, 71), (82, 74), (73, 88)], 2, 210)
            trace([(94, 40), (72, 32), (60, 46), (71, 57), (81, 47), (72, 32)])
            trace([(48, high / 2), (39, high / 2 - 14)], 5)


def weight(ink):
    """The point on which the strokes of a drawing would balance, in its pixels: (x, y)."""
    a = np.asarray(ink, np.float64)
    return (a.sum(0) @ np.arange(a.shape[1]) / a.sum(), a.sum(1) @ np.arange(a.shape[0]) / a.sum())


def caption(size, rows, font, k, foot=6, step=1.24, side=150, over=66):
    """The caption in its frame at the foot of a clear picture. rows: one or two lines, foot: from the plate to the lower edge in pixels of 720p, k: 1 for 720p, 3 for 4K.
    The text stands by its optical weight and not by its box: the whole block balances on the middle height of the frame, every line stands on its axis halfway between its weight and its edges. A row may be (text, part of the size of the letters): the blow above and the fact below it. [OWNER] 27 December 2026 17:20 Minsk ·
    «Выравнивать текст внутри рамки нужно по оптическому весу». step: from line to line in heights of the letters, side and over: from the ink to the frame in units of the ornament."""
    unit = font.size / AS_DRAWN
    face = ImageFont.truetype(font.path, round(font.size * SMOOTH))
    s = unit * SMOOTH
    rows = [r if isinstance(r, tuple) else (r, 1) for r in rows]
    faces = [ImageFont.truetype(font.path, round(face.size * part)) for _, part in rows]
    tall, broad = round(face.size * (step * (len(rows) - 1) + 2)), round(max(f.getlength(t) for f, (t, _) in zip(faces, rows)) + 4 * face.size)
    block = Image.new("L", (broad, tall))
    for i, (text, part) in enumerate(rows):
        line = Image.new("L", block.size)
        ImageDraw.Draw(line).text((broad / 2, face.size * (1.2 + step * i)), text, 255, faces[i], "ms", stroke_width=round(.6 * s * part))
        ink = line.getbbox()                    # across, the eye weighs the strokes and the two margins alike: halfway between both middles
        block.paste(255, (round(broad / 2 - (weight(line)[0] + (ink[0] + ink[2]) / 2) / 2), 0), line)
    balance, (left, top, right, bottom) = weight(block), block.getbbox()
    if len({part for _, part in rows}) > 1:             # a large line over a small one: its weight alone would push the small one to the edge of the frame
        balance = (balance[0], (balance[1] + (top + bottom) / 2) / 2)
    half = max(broad / 2 - left, right - broad / 2) / s + side
    rise = max(balance[1] - top, bottom - balance[1]) / s + over
    wide, high = 2 * half, 2 * rise
    mask = Image.new("L", (round(wide * s), round(high * s)))
    p = ImageDraw.Draw(mask)
    mask.paste(block, (round(half * s - broad / 2), round(rise * s - balance[1])))
    ornament(p, wide, high, s)
    mask = mask.resize((round(wide * unit), round(high * unit)), Image.LANCZOS)
    edge = round(26 * k)
    clear = Image.new("L", (mask.width + 2 * edge, mask.height + 2 * edge))
    clear.paste(mask, (edge, edge))
    far = clear.filter(ImageFilter.MaxFilter(2 * round(3.4 * k) + 1)).filter(ImageFilter.GaussianBlur(6 * k)).point(lambda v: round(v * .74))
    near = clear.filter(ImageFilter.MaxFilter(2 * round(1.1 * k) + 1)).filter(ImageFilter.GaussianBlur(1.8 * k)).point(lambda v: round(v * .45))
    plate = Image.merge("RGBA", (*Image.new("RGB", clear.size, (14, 8, 5)).split(), ImageChops.add(far, near)))
    plate.alpha_composite(Image.merge("RGBA", (*Image.new("RGB", clear.size, WHITE).split(), clear)))
    whole = Image.new("RGBA", size)
    left, top = (size[0] - plate.width) // 2, size[1] - round(foot * k) - mask.height - edge
    assert left >= 0, "the plate leaves the picture"
    whole.paste(plate.crop((0, 0, plate.width, min(plate.height, size[1] - top))), (left, top))
    return whole


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    import animatic
    letters = ImageFont.truetype(animatic.SERIF, animatic.LETTER * 3)
    brown = Image.new("RGBA", (3840, 2160), (110, 104, 96, 255))
    brown.alpha_composite(caption(brown.size, animatic.lines(sys.argv[2], letters, 3840 * .74), letters, 3))
    brown.convert("RGB").crop((0, 1500, 3840, 2160)).resize((1280, 220), Image.LANCZOS).save(sys.argv[1], quality=92)
