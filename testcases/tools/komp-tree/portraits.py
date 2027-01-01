"""A portrait of every candle, to judge each by eye: portraits.py views X Y Z SIZE OUT.txt   and   portraits.py sheets OUTFOLDER STEP FILM VIEWS ...

views writes the list for tour.py, four pictures of every candle: from below as a hero on the ground sees it, from the left and from the right at the height
of its foot, KRINIK at 15:11, and from above. sheets cuts the candle out of the films of tour.py, KEEP_FILM=1 leaves them, and puts six candles on a page, a row of four for each, with their numbers, the order of CANDLES in table.lua.
"""
import math
from pathlib import Path
import re
import subprocess
import sys

T = Path(__file__).resolve().parent
SIDE = {"n": "снизу", "l": "слева", "p": "справа", "v": "сверху"}


def candles():
    text = (T/"table.lua").read_text("utf8")
    part = text[text.index("local CANDLES"):text.index("local GARLAND")]
    return [tuple(map(float, row.split(","))) for row in re.findall(r"\{([-\d]+, [-\d]+, [-\d]+)\}", part)]


if sys.argv[1] == "views":
    X, Y, Z, size = map(float, sys.argv[2:6])
    rows = []
    for i, (x, y, z) in enumerate(candles(), 1):
        r = math.hypot(x, y)
        out, foot, at = (x/r, y/r), Z+(z-190)*size, (X+x*size, Y+y*size)
        # As the hero on the ground sees it, then from both sides at the height of its foot, then from above.
        for name, forth, aside, up, aim in (("n", 145, 0, -28, 10), ("l", 62, 118, 16, 4), ("p", 62, -118, 16, 4), ("v", 75, 20, 95, 2)):
            rows.append(f"s{i:02}{name} {at[0]+out[0]*forth-out[1]*aside:.0f} {at[1]+out[1]*forth+out[0]*aside:.0f} {foot+up:.0f} {foot+aim-Z:.0f} {at[0]:.0f} {at[1]:.0f}")
    Path(sys.argv[6]).write_text("\n".join(rows)+"\n", "utf8")
    print(len(rows), "views")
else:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    out, font = Path(sys.argv[2]), ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
    shots = []
    for film, views in zip(sys.argv[4::2], sys.argv[5::2]):
        names, step = [row.split()[0] for row in Path(views).read_text("utf8").splitlines() if row.strip()], int(sys.argv[3])/100
        raw = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "cuda", "-i", film, "-vf", "crop=1050:1050,scale=384:384", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        frames = np.frombuffer(raw, "u1").reshape(-1, 384, 384, 3)
        jump = np.abs(np.diff(frames[:, ::8, ::8].astype("i2"), axis=0)).mean((1, 2, 3))
        # The first cut is the one that explains all later ones best, they lie one step apart.
        last = len(jump)-int(step*(len(names)-1))
        first = max(range(max(1, last)), key=lambda k: sum(jump[max(0, int(k+i*step)-1):int(k+i*step)+2].max() for i in range(len(names))))
        print(film, len(frames), "frames, first cut", first, "a cut", round(float(np.median([jump[max(0, int(first+i*step)-1):int(first+i*step)+2].max() for i in range(len(names))])), 1))
        shots += [(name, frames[min(len(frames)-1, int(first+(i+1)*step)-2)]) for i, name in enumerate(names)]
    for page in range(0, len(shots), 24):
        sheet = Image.new("RGB", (8*384, 3*384))
        for i, (name, shot) in enumerate(shots[page:page+24]):
            cell = Image.fromarray(shot)
            ImageDraw.Draw(cell).text((8, 6), f"{name[1:3]} {SIDE[name[3]]}", font=font, fill="white", stroke_width=3, stroke_fill="black")
            sheet.paste(cell, (i % 8*384, i//8*384))
        sheet.save(out/f"swechi_{page//24+1}.webp", quality=84)
    print(len(shots), "portraits")
