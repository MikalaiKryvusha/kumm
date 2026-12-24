"""One moving picture for the release notes out of a film of the game: a piece of it, cut, scaled, looped, as animated WebP.

  komp_release_clip.py <film> <x,y,w,h> <start s> <seconds> <width> <new .webp> [--fps 20] [--quality 88] [--fade 0.4] [--speed 1]

--fade melts the last tenths of a second into the first ones, so that the loop has no jump. --speed 2 shows the film twice as fast.
Two films side by side with words are the work of testcases/tools/komp-foliage/loop.py. Below quality 80 a still wall begins to tremble, see there.
Trigger: by hand for the notes of a release. The finished file is opened again: number of frames, size and weight are printed, a sheet of nine frames lies beside it for the eye.
"""
import argparse
from pathlib import Path
import subprocess as sp
import tempfile

from PIL import Image, ImageSequence


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("film", type=Path)
    p.add_argument("box")
    p.add_argument("start", type=float)
    p.add_argument("seconds", type=float)
    p.add_argument("width", type=int)
    p.add_argument("out", type=Path)
    p.add_argument("--fps", type=int, default=20)
    p.add_argument("--quality", type=int, default=88)
    p.add_argument("--fade", type=float, default=0.0)
    p.add_argument("--speed", type=float, default=1.0)
    a = p.parse_args()
    assert a.out.suffix == ".webp", "the picture is a .webp"
    x, y, w, h = map(int, a.box.split(","))
    height = round(a.width * h / w / 2) * 2
    count, melt = round(a.seconds / a.speed * a.fps), round(a.fade * a.fps)
    raw = sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-ss", str(a.start), "-t", str(a.seconds + 0.5), "-i", str(a.film), "-vf",
                  f"setpts=PTS/{a.speed},fps={a.fps},crop={w}:{h}:{x}:{y},scale={a.width}:{height}:flags=lanczos", "-frames:v", str(count), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                 check=True, stdout=sp.PIPE).stdout
    size = a.width * height * 3
    assert len(raw) == count * size, f"the film ends after {len(raw) // size} of {count} frames"
    frames = [Image.frombytes("RGB", (a.width, height), raw[i * size:(i + 1) * size]) for i in range(count)]
    for i in range(melt):                       # the end melts into the beginning, the beginning itself is shown once
        frames[count - melt + i] = Image.blend(frames[count - melt + i], frames[i], (i + 1) / (melt + 1))
    frames = frames[melt:]
    with tempfile.TemporaryDirectory(dir=a.out.parent) as folder:
        for i, f in enumerate(frames):
            f.save(Path(folder) / f"{i:04}.png", compress_level=1)
        sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-framerate", str(a.fps), "-i", str(Path(folder) / "%04d.png"), "-c:v", "libwebp_anim",
                "-quality", str(a.quality), "-compression_level", "5", "-loop", "0", str(a.out)], check=True)
    with Image.open(a.out) as made:
        seen = [f.convert("RGB") for f in ImageSequence.Iterator(made)]
    length, data, at = 0, a.out.read_bytes(), 12        # the chunks ANMF carry the time of each picture, equal frames of the film are one picture there
    while at < len(data):
        weight = int.from_bytes(data[at + 4:at + 8], "little")
        length += int.from_bytes(data[at + 20:at + 23], "little") / 1000 if data[at:at + 4] == b"ANMF" else 0
        at += 8 + weight + weight % 2
    print(a.out.name, f"{a.width}x{height}", len(seen), "pictures for the frames", len(frames), f"{length:.1f} s, {a.out.stat().st_size / 1e6:.1f} MB")
    assert abs(length - len(frames) / a.fps) < 0.2, "the finished picture is shorter than the piece of the film"
    sheet = Image.new("RGB", (a.width // 2 * 3, height // 2 * 3))
    for i in range(9):
        sheet.paste(seen[i * (len(seen) - 1) // 8].resize((a.width // 2, height // 2)), (i % 3 * (a.width // 2), i // 3 * (height // 2)))
    sheet.save(a.out.with_name(a.out.stem + "_sheet.jpg"), quality=88)


main()
