"""The sentence of the recharge window in the installed game, TC_komp_souls101 E2 and E6. Run from KUMM.

  sentence.py start <run> <folder with the DLL> <base pack> <private tree>   the text container and the plugin in, the game through Play
  sentence.py stop <run>                                                     quit, saves back, container and plugin out, hashes compared

The container is built by tools/pack050/soul_sentence.py of the private tree from the base pack, the Russian edition. In between use wear.py.
The installed files are kept beside the run and put back by hash, also after a crash. [NOT-TESTED]
"""
import copy
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import komp_session as session  # noqa: E402
import souls  # noqa: E402

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def start(run, dll, base, tree):
    base = Path(base)
    step = runpy.run_path(str(Path(tree) / "tools/pack050/soul_sentence.py"))
    old = json.loads((base / "catalog.json").read_bytes())
    new = copy.deepcopy(old)
    bodies = {hashlib.sha256(b).hexdigest(): b for b in step["apply"](new, lambda item: (base / item["source"]).read_bytes())}
    keys = [k for p in old["profiles"] if (p["id"], p["language"]) == ("full", "ru") for k in p["artifacts"] if old["artifacts"][k]["path"] in step["FILES"]]
    keep = souls.RUNS / (run + "_container")
    if session.running() or keep.exists() or len(keys) != 2:
        raise SystemExit("the game runs, the run name is taken or the pack has another container")
    files = {GAME / old["artifacts"][k]["path"]: (old["artifacts"][k]["sha256"], new["artifacts"][k]["sha256"]) for k in keys}
    wrong = [p.name for p, (was, _) in files.items() if sha(p) != was]
    if wrong:
        raise SystemExit(f"the installed container is not the one of the base pack: {wrong}")
    taken = subprocess.run([*session.LOCK, "take", "--who", souls.WHO, "--what", "sentence of the recharge window, altar", "--minutes", "40"],
                           capture_output=True, text=True, encoding="utf8")
    print(taken.stdout.strip(), flush=True)
    if taken.returncode:
        raise SystemExit("the lock is taken")
    keep.mkdir(parents=True)
    for path in files:
        shutil.copy2(path, keep / path.name)
    (keep / "files.json").write_text(json.dumps({str(p): was for p, (was, _) in files.items()}), "utf8")
    for path, (_, digest) in files.items():
        path.write_bytes(bodies[digest])
        assert sha(path) == digest
    print("container in", flush=True)
    souls.start(run, dll, ".work/save276/overlay_clean")
    print("IN THE WORLD", souls.RUNS / run, flush=True)


def stop(run):
    if (souls.RUNS / run).exists():
        souls.stop(run)
    if session.running():
        raise SystemExit("the game is still open")
    keep = souls.RUNS / (run + "_container")
    for path, digest in json.loads((keep / "files.json").read_text("utf8")).items():
        shutil.copy2(keep / Path(path).name, path)
        assert sha(Path(path)) == digest, path
    shutil.rmtree(keep)
    print("container of the pack is back, both hashes equal", flush=True)
    print(subprocess.run([*session.LOCK, "release", "--who", souls.WHO], capture_output=True, text=True, encoding="utf8").stdout.strip())


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("start", "stop"):
        raise SystemExit(__doc__)
    {"start": start, "stop": stop}[sys.argv[1]](*sys.argv[2:])
