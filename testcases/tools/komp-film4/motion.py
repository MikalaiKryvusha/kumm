"""motion.py <take or path.mp4> [second of the close row]      how a take moves, for the eye and by numbers

  <take>_motion.webp, _motion_b.webp    twelve frames from the first to the last, six large ones on a sheet. Nikolai asked on 27 December at 18:53 how anybody sees a detail in many small ones
  <take>_close.webp, _close_b.webp      twelve neighbours in a row out of the middle, or from the named second: feet, jerks, flicker
  on the screen         the step of the picture between every two frames. A jerk is a step that leaves the steps around it, a pop is a frame that differs from its neighbours far more than they
                        differ from each other: a thing that appears, a light that jumps, a lost frame

A number never says yes. It names the second at which the eye has to look again.
[TESTED: 27 December 2026 · test_stage.py feeds it a clip with one jerk and one pop, and a clip without]
"""
from pathlib import Path
import subprocess as sp
import sys

import numpy as np

TAKES = Path("F:/ai_sandbox/KUMM_TEMP/film4/takes")
W, H = 480, 270


def grey(file):
    raw = sp.run(["ffmpeg", "-v", "error", "-i", str(file), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=sp.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def steps(frames):
    """The shift of the whole picture between neighbours in pixels of 480, to a tenth of a pixel: the peak of the phase correlation with a parabola through it."""
    window = np.outer(np.hanning(H), np.hanning(W)).astype(np.float32)
    out, last = [], None
    for f in frames:
        now = np.fft.rfft2((f - f.mean()) * window)
        if last is not None:
            r = last * np.conj(now)
            c = np.fft.irfft2(r / (np.abs(r) + 1e-3 * np.abs(r).max() + 1e-6), (H, W))
            y, x = np.unravel_index(c.argmax(), c.shape)

            def fine(a, b, d):
                bend = a - 2 * b + d
                return 0 if bend == 0 else max(-.5, min(.5, .5 * (a - d) / bend))
            dx = x + fine(c[y, x - 1], c[y, x], c[y, (x + 1) % W])
            dy = y + fine(c[y - 1, x], c[y, x], c[(y + 1) % H, x])
            out.append(((dx + W / 2) % W - W / 2, (dy + H / 2) % H - H / 2))
        last = now
    return np.array(out)


def measure(file):
    """(jerks, pops, summary): the lists hold the numbers of the frames."""
    f = grey(file)
    way = np.hypot(*steps(f).T)
    change = np.abs(np.diff(f, axis=0)).mean((1, 2))

    def around(v, i, n=6):
        near = np.r_[v[max(0, i - n):i], v[i + 1:i + 1 + n]]
        return np.median(near)
    jerks = [i + 1 for i in range(len(way)) if abs(way[i] - around(way, i)) > 1.2]
    pops = [i + 1 for i in range(len(change)) if change[i] > 2.2 * around(change, i) + .6]
    return jerks, pops, {"frames": len(f), "per cent of the width a second": round(float(np.median(way)) / W * 100 * 60, 2), "change": round(float(np.median(change)), 2), "darkest": round(float(f.mean((1, 2)).min()), 1)}


def sheet(file, out, times, names, wide=960):
    from PIL import Image, ImageDraw, ImageFont
    import io
    tall, s = wide * 9 // 16, Image.new("RGB", (wide * 2, wide * 9 // 16 * 3))
    for i, (t, name) in enumerate(zip(times, names)):
        png = sp.run(["ffmpeg", "-v", "error", "-ss", f"{t:.4f}", "-i", str(file), "-frames:v", "1", "-vf", f"scale={wide}:{tall}", "-f", "image2pipe", "-c:v", "png", "-"], stdout=sp.PIPE, check=True).stdout
        im = Image.open(io.BytesIO(png)).convert("RGB")
        ImageDraw.Draw(im).text((8, 4), name, font=ImageFont.truetype("arialbd.ttf", 24), fill="yellow", stroke_width=2, stroke_fill="black")
        s.paste(im, (i % 2 * wide, i // 2 * tall))
    s.save(out, quality=88)
    print(out)


def main(name, second=None):
    file = Path(name) if name.endswith(".mp4") else TAKES / f"{name}.mp4"
    jerks, pops, said = measure(file)
    long = said["frames"] / 60
    print(file.name, said)
    print("jerks at", [f"{n} ({n / 60:.2f} s)" for n in jerks[:20]] or "no frame", "· pops at", [f"{n} ({n / 60:.2f} s)" for n in pops[:20]] or "no frame")
    base = str(file.with_suffix(""))
    whole = [(i + .5) * long / 12 for i in range(12)]
    parts = ((slice(0, 6), ""), (slice(6, 12), "_b"))
    for part, tail in parts:
        sheet(file, base + f"_motion{tail}.webp", whole[part], [f"{t:.1f} s" for t in whole[part]])
    begin = float(second) if second else long / 2
    close = [begin + i / 60 for i in range(12)]
    for part, tail in parts:
        sheet(file, base + f"_close{tail}.webp", close[part], [f"frame {round(t * 60)}" for t in close[part]])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
