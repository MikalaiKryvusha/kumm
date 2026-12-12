"""Build a self-contained two-run comparison from KOMP photo logs and original PNGs."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess


def load_run(folder, log):
    raw = log.read_bytes()
    text = raw.decode("utf-16" if raw.startswith(b"\xff\xfe") else "utf-8-sig", errors="replace")
    if not re.search(r"(?m)^BENCH-RESULT ok \S+ dir=[^\r\n]*[\\/]" + re.escape(folder.name) + r"(?=\s|$)", text):
        raise ValueError(f"{log}: missing completed run {folder.name}")
    photos = {}
    settings = r"r\.SkylightIntensityMultiplier=([\d.]+) hour=([\d.]+) wx=(\S+)"
    for key, camera, size, sky, hour, weather in re.findall(r"KOMP photo ([\w-]+) (\S+) (\d+x\d+) " + settings, text):
        if key in photos:
            raise ValueError(f"Duplicate camera {key}")
        photos[key] = dict(camera=camera, size=size, sky=float(sky), hour=float(hour), weather=weather)
    result = {}
    for key, sky, hour, weather, fog in re.findall(r"KOMP before shot ([\w-]+) " + settings + r" fog (\S+)", text):
        if key not in photos:
            raise ValueError(f"{key}: no camera record")
        meta = photos[key]
        if key in result or (float(sky), float(hour), weather) != (meta["sky"], meta["hour"], meta["weather"]):
            raise ValueError(f"{key}: settings changed or duplicate shot")
        src = folder / "shots" / (key + ".png")
        data = src.read_bytes()
        width, height = struct.unpack(">II", data[16:24])
        if not data.startswith(b"\x89PNG\r\n\x1a\n") or f"{width}x{height}" != meta["size"]:
            raise ValueError(f"{key}: wrong image dimensions")
        result[key] = dict(run=folder.name, frame=meta, fog=fog, sha256=hashlib.sha256(data).hexdigest())
    if not result or photos.keys() != result.keys():
        raise ValueError(f"{log}: missing camera or pre-shot readback")
    return result


def build(spec, dest):
    config = json.loads(spec.read_text("utf-8-sig"))
    runs = config["runs"]
    if len(runs) != 2:
        raise ValueError("Provide two runs")
    frames = [load_run(spec.parent / r["folder"], spec.parent / r["log"]) for r in runs]
    if any(f.keys() != config["scenes"].keys() for f in frames):
        raise ValueError("Scene lists differ")
    proof = {}
    for key in config["scenes"]:
        a, b = [f[key] for f in frames]
        if a["frame"] != b["frame"] or a["run"] == b["run"]:
            raise ValueError(f"{key}: camera, resolution, light, clock or weather differs, or same run twice")
        if a["sha256"] == b["sha256"]:
            raise ValueError(f"{key}: duplicate PNG")
        proof[key] = [a, b]
    dest.mkdir(parents=True, exist_ok=True)
    scenes = []
    for key, title in config["scenes"].items():
        images = []
        for r in runs:
            src = spec.parent / r["folder"] / "shots" / (key + ".png")
            webp = subprocess.check_output(["magick", str(src), "-quality", "98", "webp:-"])
            images.append("data:image/webp;base64," + base64.b64encode(webp).decode("ascii"))
        scenes.append(dict(title=title, images=images, frame=proof[key][0]["frame"]))
    data = dict(title=config["title"], note=config["note"], names=[r["name"] for r in runs], scenes=scenes)
    html = Path(__file__).with_name("compare.html").read_text("utf8")
    encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    (dest / "compare.html").write_text(html.replace("/*DATA*/", encoded), encoding="utf8")
    (dest / "proof.json").write_text(json.dumps(proof, indent=2), encoding="utf8")
    print(f"{len(scenes)} pairs matched by camera and settings in {dest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.spec, args.destination)
