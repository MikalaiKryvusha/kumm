"""Plan 86. Measure two real installers over the same Full RU update and verify all choices.
Usage: komp060_full.py OLD_PACK NEW_PACK [baseline|new|matrix]. No changes to the installed game.
"""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import runpy
import shutil
import subprocess as sp
import sys
import tempfile

from komp247 import live, original, shipping, sha

K = Path(__file__).resolve().parents[2]
old, new = (Path(arg).resolve() for arg in sys.argv[1:3])
which = sys.argv[3] if len(sys.argv) > 3 else "both"
sys.argv = [str(Path(__file__).with_name("komp_arch045.py")), str(K / ".work/launcher057/KrinikOblivionLauncher")]
tools = runpy.run_path(sys.argv[0])
S = tools["S"]
apps = {"baseline": K / ".work/updates/exe/0.5.6/KrinikOblivionLauncher_0.5.6.exe", "new": S["APP"]}
FULL = ("full", "ru", "SynthVoiceRu")
catalogs = {folder: json.loads((folder / "catalog.json").read_bytes()) for folder in (old, new)}


def variants(doc):
    return {(p["id"], p["language"], p["voice"]): p for p in doc["profiles"] + doc["voiceVariants"]}


def files(folder, choice):
    doc = catalogs[folder]
    return {doc["artifacts"][k]["path"]: doc["artifacts"][k] for k in variants(doc)[choice]["artifacts"]}


def stage(s):
    # The only contact with the real installation is copying unchanged stock
    # inputs. The launcher's transaction operates entirely inside s.game.
    for rel in {"OblivionRemastered.exe", *catalogs[old]["requiredFiles"], *catalogs[new]["requiredFiles"]}:
        (s.game / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(live / rel, s.game / rel)
    shutil.copyfile(original, s.game / shipping)
    for doc in catalogs.values():
        for item in doc["artifacts"].values():
            if not item["original"]:
                continue
            rel = item["path"]
            dest = s.game / rel
            if not dest.exists():
                source = live / ".komp/originals" / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source if source.exists() else live / rel, dest)
            assert sha(dest) == item["original"], rel
    s.put("unrelated.sav", b"unrelated")


def read_back(s, folder, choice, legacy, last):
    doc = catalogs[folder]
    want = files(folder, choice)
    receipt = json.loads((s.game / ".komp/installation.json").read_text("utf-8-sig"))
    assert (receipt["profile"], receipt["language"], receipt["voice"]) == choice
    assert receipt["recipeId"] == sha(folder / "catalog.json")
    assert receipt["version"] == doc["release"]
    assert {f["path"]: f["sha256"] for f in receipt["files"]} == {p: a["sha256"] for p, a in want.items()}
    row = variants(doc)[choice]
    assert receipt["launch"]["entry"] == (row["launch"] or "OblivionRemastered.exe")
    switches = receipt["launch"].get("launchArguments", [])
    assert switches == ([] if legacy else row.get("launchArguments", [])), switches
    with ThreadPoolExecutor(4) as pool:
        for path, digest in zip(want, pool.map(lambda path: sha(s.game / path), want)):
            assert digest == want[path]["sha256"], path
    for path in last.keys() - want.keys():
        if last[path]["original"]:
            assert sha(s.game / path) == last[path]["original"], path
        else:
            assert not (s.game / path).exists(), path
    return want


def run(root, name, app):
    s = S["Stand"](root, name)
    stage(s)
    last = {}
    print("APP", name, app.name, sha(app)[:16], flush=True)
    jobs = [(old, FULL), (new, FULL)]
    if name == "matrix":
        jobs = [(new, key) for key in variants(catalogs[new])]
        assert len(jobs) == 8
    for folder, choice in jobs:
        s.env.update(KOMP_EDITION=choice[0], KOMP_TEST_LANGUAGE=choice[1], KOMP_TEST_VOICE=choice[2])
        read, written = tools["counted"](s, folder, "install", app, 900)
        print("IO", name, folder.name, choice, "read MiB", round(read, 1), "write MiB", round(written, 1), flush=True)
        last = read_back(s, folder, choice, name == "baseline", last)
        print("PASS", name, choice, len(last), "files verified", sum(x["size"] for x in last.values()), "bytes", flush=True)
    read, written = tools["counted"](s, new, "remove", app, 900)
    assert not (s.game / ".komp/installation.json").exists()
    assert (s.game / "unrelated.sav").read_bytes() == b"unrelated"
    print("PASS", name, "remove, read MiB", round(read, 1), "write MiB", round(written, 1), flush=True)


if __name__ == "__main__":
    for key in (apps if which == "both" else [which]):
        with tempfile.TemporaryDirectory(dir=K / ".work/tmp") as tmp:
            root = Path(tmp)
            sp.run([S["BUILD"]["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(root / "host.exe"), tools["HOST"]], check=True, cwd=root)
            run(root, key, apps["new" if key == "matrix" else key])
