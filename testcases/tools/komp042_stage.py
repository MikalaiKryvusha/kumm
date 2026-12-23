"""Stage a cumulative pack release locally: full transport inventory, then the patch on v0.4.0. Nothing is uploaded.

Usage: komp042_stage.py <pack folder> <new output folder> <release text> [version]
Writes <output>/<pack>, hard links of the input, <output>/delivery, the full reference for the tests, <output>/patch, exactly
the files of the GitHub release, and <output>/patch.notes.md, its text. Run it twice and compare the lines "digest".
"""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

from komp_launcher_tree import REPO

K = Path(__file__).resolve().parents[2]
BASE = K.parent / "OblivionRemastered/releases/0.4.0-rc1/release_v0.4.0"
TOOL = REPO / "pack"


def run(name, *args):
    done = subprocess.run([sys.executable, "-B", "-I", "-X", "utf8", TOOL / name, *map(str, args)],
                          capture_output=True, text=True, encoding="utf8")
    text = done.stdout + done.stderr
    print(name, "exit", done.returncode, "·", " | ".join(text.strip().splitlines()[-2:])[:600])
    if done.returncode:
        raise SystemExit(1)
    return text


def digest(folder):
    total = hashlib.sha256()
    for path in sorted(folder.iterdir()):
        with path.open("rb") as stream:
            total.update(f"{path.name} {path.stat().st_size} {hashlib.file_digest(stream, 'sha256').hexdigest()}\n".encode())
    return total.hexdigest()[:16]


def main():
    source, out, notes = (Path(a).resolve() for a in sys.argv[1:4])
    version = sys.argv[4] if len(sys.argv) > 4 else "0.4.2"
    pack = out / source.name
    (pack / "payload").mkdir(parents=True)
    for path in (source / "payload").iterdir():
        os.link(path, pack / "payload" / path.name)
    os.link(source / "catalog.json", pack / "catalog.json")
    print("catalog", hashlib.sha256((pack / "catalog.json").read_bytes()).hexdigest()[:12])
    (out / "delivery").mkdir()
    (out / "manifest.log").write_text(run("make_manifest.py", pack, "--tag", "v" + version, "--version", version,
                                          "--out", out / "delivery", "--previous", BASE / "manifest.json"), "utf8")
    (out / "patch.log").write_text(run("cumulative.py", out / "delivery", out / "patch", "--base", BASE, "--notes", notes), "utf8")
    files = [p.stat().st_size for p in (out / "patch").iterdir()]
    print("upload", len(files), "files", sum(files), "bytes, largest", max(files))
    print("digest patch", digest(out / "patch"), "notes", hashlib.sha256((out / "patch.notes.md").read_bytes()).hexdigest()[:16])


if __name__ == "__main__":
    main()
