"""Run TC_komp_switch_d9 on a fresh stand. No live installation or game process."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile

TOOLS = Path(__file__).resolve().parent
WORK = TOOLS.parents[1] / ".work"
PUBLIC = WORK / "ft_060_d6/github"
PACKS = {"f17": WORK / "trial047/f17", "d8": WORK / "komp051/d8", "d9": WORK / "komp051/d9"}
PINS = {
    "f17": "b27f6a4bcaabb3b549e92d6960a0ecccfa873ba3272de68b451e9b4aefe04238",
    "d8": "ec4a9a828555fabf6bfc5dbab30505bb735566292a6cc5a34b09617d2c4a5afb",
    "d9": "8ca6abdb17862f7e54a738f6bd5017f514485484fcfbc567455449276cd96f0f",
}

def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def run(source, language, custom=False, save=False, *, altar=False):
    if not __debug__:
        raise RuntimeError("Run with checks enabled")
    runtime = WORK / "team21/exe/game_1_512_105.exe"
    target, target_pin = PACKS["d9"], PINS["d9"]
    voice = "original"
    if altar:
        if (source, language, custom) != ("d9", "ru", False):
            raise ValueError("Expected the separate Full RU altar trial from d9")
        target = WORK / "coord32/altar_trial"
        target_pin = "1d1d277075f8007555e722a8325b6c82597442e276e2279503a4b405432b8d98"
        voice = "SynthVoiceRu"
    elif source not in ("d8", "f17"):
        raise ValueError("Unexpected upgrade source")
    sizes = []
    for folder, pin in ((PACKS[source],PINS[source]), (target,target_pin)):
        file = folder / "catalog.json"
        assert digest(file) == pin
        doc = json.loads(file.read_bytes())
        assert digest(runtime) == doc["executableSha256"]
        for edition in ("fixed", "full"):
            profile, = [p for p in doc["profiles"] + doc["voiceVariants"]
                        if (p["id"], p["language"], p["voice"]) == (edition, language, voice)]
            items = [doc["artifacts"][k] for k in profile["artifacts"]]
            if altar:
                # The launcher probes Delta.CanShare on both roots and checks space between operations.
                assert max(i["size"] for i in items) < 1400 * 2**20
                items = [i for i in items if i["original"] is not None or i["size"] < 64*2**20 or "_MagicLoader/" in i["path"]]
            sizes.append(sum(i["size"] for i in items))
    # Allow for both editions, a runtime copy and temporary changes without relying on hard links.
    reserve = 120 * 2**30 + max(sizes) + max(sizes[::2]) + runtime.stat().st_size + 512 * 2**20
    if altar:
        reserve = (122 << 30) + max(sizes) + 2 * runtime.stat().st_size + (256 << 20)
    if shutil.disk_usage(WORK).free < reserve:
        raise RuntimeError("Insufficient space for this language")
    build = runpy.run_path(str(PUBLIC / "KrinikOblivionLauncher/build.py"))
    with tempfile.TemporaryDirectory(dir=WORK/"tmp", prefix="switch9_") as folder:
        root = Path(folder)
        assert not root.is_symlink() and root.resolve().parent == WORK / "tmp"
        (root / "fixture-only").touch()
        shutil.copyfile(runtime, root / "runtime.bin")
        env = dict(os.environ, TEMP=folder, TMP=folder, TMPDIR=folder, KRINIK_LAUNCHER_DRY="1",
                   KRINIK_LAUNCHER_STATE_DIR=str(root / "state"))
        exe = root / "SwitchD9.exe"
        subprocess.run([build["find_csc"](), "-nologo", "-langversion:latest", "-utf8output",
                        "-define:QUALITY159", "-main:SwitchD9", "-out:" + str(exe),
                        *["-r:" + str(build["FRAMEWORK_DIR"] / n) for n in build["REFERENCES"]],
                        *build["SOURCES"], TOOLS / "komp_switch_d9.cs"], cwd=root, env=env, check=True)
        subprocess.run([exe, root, PACKS[source], target, language,
                        "fixed" if source == "d8" else "full", PINS[source], target_pin,
                        "altar" if altar else "custom" if custom else "normal"],
                       cwd=root, env=env, check=True, timeout=900 if altar else 360)
        if save:
            dest = WORK / "coord31" / ("receipts_" + source + "_" + language + ("_custom" if custom else ""))
            if altar:
                dest = WORK / "coord32/fixture_receipts"
            dest.mkdir(exist_ok=False)
            for f in root.glob("receipt_*.json"):
                shutil.copyfile(f, dest / f.name)
                assert digest(f)==digest(dest / f.name)
    print("CLEAN", source, language, not root.exists())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=("d8", "f17", "d9"))
    parser.add_argument("language", choices=("en", "ru"))
    parser.add_argument("--custom", action="store_true")
    parser.add_argument("--save", action="store_true")
    parser.add_argument("--altar", action="store_true", help="S6 only, d9 ru to the pinned private trial and back")
    choice = parser.parse_args()
    run(choice.source, choice.language, choice.custom, choice.save, altar=choice.altar)
