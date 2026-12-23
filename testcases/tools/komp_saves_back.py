"""Puts the owner's saves and settings back when the guard of a run did not live to do it: komp_saves_back.py <run folder>

komp_run.ps1 copies them before the game and returns them after its exit. A task that is stopped takes that guard along, then the game's own
line says «the saves are not verified» (23 December 2026, run prison_0802). This does the same steps from the same copy: files the game has
added go to <run>/after and leave the folder, changed ones are kept there too and replaced, every hash is compared with hashes.json.
Refuses while the game runs or when a file of the copy has changed. [TESTED: 2026-12-23 08:23 · testcases/reports/2026-12-23_komp043_prison.md]
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

run = Path(sys.argv[1]).resolve()
saved = Path.home() / "Documents/My Games/Oblivion Remastered/Saved"
rows = {r["name"].replace("\\", "/"): r["hash"].lower() for r in json.loads((run / "hashes.json").read_text("utf-8-sig"))}
# The two folders of komp_run.ps1 and nothing beside them. The first version took all of Config and carried 123 crash report files away.
LEAVES = "SaveGames", "Config/Windows"
assert all(n.startswith(tuple(x + "/" for x in LEAVES)) for n in rows), "the list of the run names another folder"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731

if b"OblivionRemastered-Win64-Shipping" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True).stdout:
    raise SystemExit("the game runs")
for name, wanted in rows.items():
    if sha(run / "backup" / name) != wanted:
        raise SystemExit("the copy has changed: " + name)


def keep(name):
    target = run / "after" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(saved / name, target)


for leaf in LEAVES:
    for f in [p for p in (saved / leaf).rglob("*") if p.is_file()]:
        name = f.relative_to(saved).as_posix()
        if name not in rows:
            keep(name)
            f.unlink()
            print("moved", name)
for name, wanted in rows.items():
    here = saved / name
    if not here.exists() or sha(here) != wanted:
        if here.exists():
            keep(name)
        here.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(run / "backup" / name, here)
        print("restored", name)
bad = [n for n, wanted in rows.items() if sha(saved / n) != wanted]
if bad:
    raise SystemExit(f"NOT equal: {bad}")
(run / "verified.txt").write_text(f"verified {len(rows)} by komp_saves_back.py\n", "utf-8")
print("verified", len(rows))
# The stopped guard also leaves its game.lock, the next start then says «busy». Only the lock of this very run goes, and only when its process is dead.
lock = Path(__file__).resolve().parents[2] / ".work/komp_research/quest_actions/run/game.lock"
if lock.exists() and lock.read_text("utf-8", "replace").strip().endswith("KOMP_" + run.name):
    pid = lock.read_text("utf-8", "replace").split("pid=")[1].split()[0]
    if pid.encode() not in subprocess.run(["tasklist", "/FI", f"PID eq {pid}"], capture_output=True).stdout:
        lock.unlink()
        print("stale lock of", run.name, "removed")
