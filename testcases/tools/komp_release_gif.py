"""Make one short review loop from a KOMP recording. Never replace the source. [TESTED: 2026-12-20 · testcases/reports/2026-12-20_komp110_notes.md]"""
import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile


def video(path):
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=codec_name,width,height:format=duration", "-of", "json", path])
    data = json.loads(raw)
    if not data["streams"]:
        raise ValueError(f"No video stream in {path}")
    return data["streams"][0], float(data["format"]["duration"])


def convert(source, dest, start, duration, width, fps, crop=None):
    if dest.suffix.lower() != ".gif" or dest.exists():
        raise ValueError("Choose a new .gif file")
    stream, length = video(source)
    if not (math.isfinite(start) and 0 <= start and 0.5 <= duration <= 10
            and start + duration <= length + 0.001 and 160 <= width <= min(1280, stream["width"])):
        raise ValueError("Check time range, length (0.5–10 s) and output width (no upscaling)")
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Quantize only after the cut and resize. Ordered dithering avoids crawling shadows.
    graph = ((f"crop={crop}," if crop else "") + f"fps={fps},scale={width}:-2:flags=lanczos,split[frames][colors];"
             "[colors]palettegen=stats_mode=full:reserve_transparent=1[palette];"
             "[frames][palette]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        loop = Path(tmp) / "preview.gif"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-t", str(duration),
                        "-i", source, "-an", "-filter_complex", graph, "-loop", "0", loop], check=True)
        actual, seconds = video(loop)
        if actual["codec_name"] != "gif" or actual["width"] != width or abs(seconds - duration) > 1.5 / fps:
            raise ValueError(f"Unexpected result {actual} {seconds}")
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", loop, "-f", "null", "-"], check=True)
        # On Windows rename fails if the destination has appeared during conversion.
        loop.rename(dest)
        print(dest, actual, seconds, dest.stat().st_size, "bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--start", type=float, required=True)
    parser.add_argument("--duration", type=float, required=True)
    parser.add_argument("--width", type=int, default=800)
    parser.add_argument("--fps", type=int, choices=(10, 12, 15, 20, 25), default=15)
    parser.add_argument("--crop", help="w:h:x:y of the source picture, before the resize")
    a = parser.parse_args()
    convert(a.source.resolve(), a.dest.resolve(), a.start, a.duration, a.width, a.fps, a.crop)
