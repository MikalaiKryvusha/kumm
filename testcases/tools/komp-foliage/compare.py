"""Two films of one camera, without and with the repair: how much the picture flickers, and one film with both side by side.

  compare.py measure <before.mp4> <after.mp4> <out folder>              numbers and maps of the flicker
  compare.py side <before.mp4> <after.mp4> <x,y,w,h> <out.mp4> [slow]   the same piece of both, 60 frames a second, `slow` four times slower

Flicker of a pixel is the second difference of its brightness, |f(t-1) - 2 f(t) + f(t+1)|. Even movement leaves it small, a value that jumps up and
back from frame to frame makes it large. Both films have the same clock and the same wind, so their maps can be laid one on the other.
[TESTED: 2026-12-23 · two pairs of films, grass and stones as the control · testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
import json
from pathlib import Path
import subprocess as sp
import sys

import numpy as np
from PIL import Image

QUIET = ["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y"]


def frames(film, width=3840, height=2160):
    p = sp.Popen([*QUIET, "-i", str(film), "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=sp.PIPE)
    while True:
        raw = p.stdout.read(width * height)
        if len(raw) < width * height:
            break
        yield np.frombuffer(raw, np.uint8).reshape(height, width).astype(np.int16)
    p.wait()


def flicker(film):
    total, moved, last, n = 0, 0, [], 0
    for f in frames(film):
        last = [*last[-2:], f]
        if len(last) == 3:
            total = total + np.abs(last[0] - 2 * last[1] + last[2]).astype(np.uint32)
            moved = moved + np.abs(last[2] - last[1]).astype(np.uint32)
            n += 1
    return total / n, moved / n, n


def measure(before, after, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (a, move, n), (b, other, m) = flicker(before), flicker(after)
    assert n == m, "films of another length"
    leaves = (move + other) / 2 > 2           # where something changes by more than two of 255 a frame, in both films together
    rows = dict(frames=n, share_moving=round(float(leaves.mean()), 4), before=round(float(a[leaves].mean()), 3), after=round(float(b[leaves].mean()), 3),
                still_before=round(float(a[~leaves].mean()), 3), still_after=round(float(b[~leaves].mean()), 3))
    rows["less_percent"] = round(100 * (1 - rows["after"] / rows["before"]), 1)
    # The best places to show: blocks of 480 x 480 with the largest gain
    gain = np.where(leaves, a - b, 0)
    blocks = gain[:2160 // 480 * 480, :].reshape(4, 480, 8, 480).mean(axis=(1, 3))
    rows["blocks"] = [[int(x) * 480, int(y) * 480, round(float(blocks[y, x]), 2)] for y, x in sorted(np.ndindex(4, 8), key=lambda i: -blocks[i])[:5]]
    for name, map_ in (("before", a), ("after", b)):
        Image.fromarray(np.clip(map_ * 6, 0, 255).astype(np.uint8)).resize((1920, 1080)).save(out / f"flicker_{name}.webp", quality=90)
    (out / "flicker.json").write_text(json.dumps(rows, indent=1))
    print(json.dumps(rows))


def side(before, after, box, out, slow=""):
    x, y, w, h = map(int, box.split(","))
    text = "drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':fontsize=44:fontcolor=white:borderw=4:bordercolor=black:x=24:y=20:textfile="
    names = []
    for word in ("Без исправления", "С исправлением"):
        f = Path(out).with_name(f"{Path(out).stem}_word{len(names)}.txt")
        f.write_text(word, "utf8")
        names.append(f)
    part = "".join(f"[{i}:v]crop={w}:{h}:{x}:{y},{text}'{str(f.as_posix()).replace(':', chr(92) + ':')}'[p{i}];" for i, f in enumerate(names))
    speed = ",setpts=4*PTS" if slow else ""
    sp.run([*QUIET, "-i", str(before), "-i", str(after), "-filter_complex", f"{part}[p0][p1]hstack=inputs=2{speed}[v]", "-map", "[v]", "-r", "60",
            "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], check=True)
    for f in names:
        f.unlink()
    print("written", out)


if __name__ == "__main__":
    if len(sys.argv) < 5 or sys.argv[1] not in ("measure", "side"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
