"""A moving picture for the notes: the same place of two films side by side, slowed so that every frame of the films is seen.

  loop.py <film before> <film after> <x,y,w,h> <word before> <word after> <new .webp> [slower] [seconds of film] [quality]

Animated WebP of quality 90. At 60 the compression itself trembled, on 24 December 2026 the picture had five times the jumps of the film. `slower` 3 shows 60 frames a second at 20. At the end the flicker of both halves
is measured in the finished file, so a compression that wipes out what the picture is made to show is seen here and not by a player.
[TESTED: 2026-12-24 · the notes of 0.4.5, films a2 and b2 of testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
from pathlib import Path
import subprocess as sp
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageSequence


def frames(film, box, count, start=0.5):
    x, y, w, h = box
    raw = sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-ss", str(start), "-i", str(film), "-vf", f"crop={w}:{h}:{x}:{y}", "-frames:v", str(count),
                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], check=True, stdout=sp.PIPE).stdout
    assert len(raw) == count * w * h * 3, "the film is shorter than that"
    return np.frombuffer(raw, np.uint8).reshape(count, h, w, 3)


def flicker(rows):
    """The share of points, in percent, that jump and come back by more than 24 of 255 within three frames, what an eye sees. The mean of all jumps is of
    no use here: the compression adds a small tremble to every point and doubled it, while these large ones grew by a fifth only."""
    grey = rows[:, 70:].astype(np.float32).mean(axis=3)
    return 100 * float((np.abs(grey[2:] - 2 * grey[1:-1] + grey[:-2]) > 24).mean())


def main(before, after, box, word_before, word_after, out, slower="3", seconds="1", quality="90"):
    out, slower, box = Path(out), int(slower), tuple(map(int, box.split(",")))
    assert out.suffix == ".webp" and not out.exists(), "choose a new .webp file"
    count, (_, _, w, h) = round(float(seconds) * 60), box
    halves = [frames(f, box, count) for f in (before, after)]
    gap, font = 8, ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 30)
    mask = Image.new("RGBA", (2 * w + gap, h))
    pen = ImageDraw.Draw(mask)
    for i, word in enumerate((word_before, word_after)):
        x, wide = i * (w + gap) + 16, pen.textlength(word, font=font)
        pen.rounded_rectangle((x, 14, x + wide + 28, 62), 8, fill=(18, 16, 12, 205))
        pen.text((x + 14, 20), word, font=font, fill=(240, 224, 190, 255))
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        for i in range(count):
            page = Image.new("RGB", mask.size, (18, 16, 12))
            page.paste(Image.fromarray(halves[0][i]), (0, 0))
            page.paste(Image.fromarray(halves[1][i]), (w + gap, 0))
            page.paste(mask, (0, 0), mask)
            page.save(Path(folder) / f"{i:04}.png", compress_level=1)
        sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-framerate", str(60 // slower), "-i", str(Path(folder) / "%04d.png"), "-c:v", "libwebp_anim", "-quality", quality,
                "-compression_level", "5", "-loop", "0", str(out)], check=True)
    seen = np.stack([np.asarray(f.convert("RGB")) for f in ImageSequence.Iterator(Image.open(out))])
    assert len(seen) == count, f"{len(seen)} of {count} frames"
    film, made = [flicker(x) for x in halves], [flicker(seen[:, :, :w]), flicker(seen[:, :, w + gap:])]
    print(out.name, seen.shape[2], "x", seen.shape[1], f"{out.stat().st_size / 1e6:.1f} MB · points that jump, before and after: films {film[0]:.2f} {film[1]:.2f} %, picture {made[0]:.2f} {made[1]:.2f} %")
    assert made[1] < made[0] / 2 or film[1] > film[0] / 2, "the compression has wiped out the difference"


if __name__ == "__main__":
    if len(sys.argv) < 7:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
