"""What do the published launchers make of a whole release, X.Y.0? komp_updates_whole.py <work folder> <delivery folder> <pack folder> <launcher.exe> ...

The work folder holds feed.json, the live list of releases. The delivery folder is the output of pack/cumulative.py without --base, its notes lie beside it as
<delivery>.notes.md, the pack folder has catalog.json. komp_updates_live.py asks the same of a release in pieces, format 3. A whole one is of format 1, which every
launcher from 0.5.0 on reads, and it leans on nothing: the cases W3 and W4 take all older packs out of the feed. Each launcher also names, by its own planner, what it
would fetch for each of the eight variants, W5 holds that no address leads out of the release. Reads only, no window, no network, the game may run. About a minute.
Exit 1 when a case fails.
"""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from komp_launcher_tree import REPO  # noqa: E402

work, staged, pack = (Path(a).resolve() for a in sys.argv[1:4])
launchers = sorted((Path(a).resolve() for a in sys.argv[4:]), key=lambda p: p.name)
raw = (staged / "manifest.json").read_bytes()
manifest = json.loads(raw)
tag = manifest["tag"]
assert manifest["format"] == 1 and not manifest.keys() & {"base", "sources"}, "not a whole release"
notes = staged.with_name(staged.name + ".notes.md").read_text("utf8")
game = re.search(r"sha256:([0-9a-f]{64})", notes)[1]
SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download"
work.mkdir(exist_ok=True)
probe = work / "readers.exe"
sp.run([runpy.run_path(str(REPO / "KrinikOblivionLauncher/build.py"))["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(probe), HERE / "komp_updates_readers.cs"], check=True)
live = {r["tag_name"]: r for r in json.loads((work / "feed.json").read_text("utf8"))}
packs = [r for t, r in live.items() if t.startswith("v") and t != tag]


def digest(path):
    with path.open("rb") as stream:
        return path.name, path.stat().st_size, "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest()


with ThreadPoolExecutor(6) as pool:
    ASSETS = [dict(name=n, size=s, digest=d, state="uploaded", browser_download_url=f"{SITE}/{tag}/{n}") for n, s, d in pool.map(digest, sorted(staged.iterdir()))]


def released(assets=None, text=notes):
    return dict(tag_name=tag, body=text, assets=ASSETS if assets is None else assets)


def number(exe):
    return re.search(r"_(\d+\.\d+\.\d+)$", exe.stem)[1]


def launcher(version):
    return json.loads(json.dumps(live["launcher-v0.5.4"]).replace("0.5.4", version))


def ask(job):
    exe, name, feed, installed, _ = job
    folder = work / "cases" / re.sub(r"[^A-Za-z0-9]+", "_", f"{number(exe)}_{name}")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "feed.json").write_text(json.dumps(feed), "utf8")
    (folder / "inventory.json").write_bytes(raw)
    done = sp.run([probe, exe, folder / "feed.json", folder / "inventory.json", game, number(exe), installed, pack], cwd=folder, timeout=120, capture_output=True, text=True,
                  encoding="utf8", errors="replace", env=dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(folder)))
    return done.stdout.strip() or "ERROR " + done.stderr.strip()[:400]


jobs, newest = [], launchers[-1]
for exe in launchers:
    v = number(exe)
    for order, turn in (("new first", list), ("old first", lambda rows: list(reversed(rows)))):
        for old in ("0.4.1", "0.4.6"):
            jobs.append((exe, f"W1 {order}, {old} installed", turn([launcher(v), released()] + packs), old, f"{tag} Pack"))
        jobs.append((exe, f"W2 {order}, nothing installed", turn([launcher(v), released()] + packs), "0.0.1", f"{tag} Pack"))
        jobs.append((exe, f"W3 {order}, every older pack is deleted, 0.4.6 installed", turn([launcher(v), released()]), "0.4.6", f"{tag} Pack"))
        if exe != newest:
            jobs.append((exe, f"W6 {order}, a newer launcher is out", turn([launcher(number(newest)), released()] + packs), "0.4.6", f"{tag} Launcher"))
    jobs.append((exe, "W4 every older pack is deleted, nothing installed", [launcher(v), released()], "0.0.1", f"{tag} Pack"))
own = next(a for a in ASSETS if a["name"] != "manifest.json")
rest = [a for a in ASSETS if a is not own]
for name, assets in {"lacks a file": rest, "has a file of another digest": rest + [dict(own, digest="sha256:" + "1" * 64)], "is still uploading a file": rest + [dict(own, state="starter")]}.items():
    jobs.append((newest, f"W7 the release {name}", [launcher(number(newest)), released(assets)] + packs, "0.4.6", "refused"))

failed = 0
with ThreadPoolExecutor(6) as pool:
    for (exe, name, _, _, want), said in zip(jobs, pool.map(ask, jobs)):
        lines = said.splitlines()
        # A release that is not whole is not offered, the launcher names it or falls back to the pack before.
        ok = not lines[0].startswith(f"{tag} Pack") and "ERROR" not in lines[0] if want == "refused" else lines[0] == want
        if want == f"{tag} Pack":
            ok = ok and len(lines) == 9 and not any(re.search(r"\bv0\.4\.\d", line) for line in lines[1:])      # W5
        failed += not ok
        print("PASS" if ok else "FAIL", number(exe), name, "·", lines[0][:170], "" if ok else f"· expected {want}")
        if name == "W1 new first, 0.4.6 installed" and exe in (launchers[0], newest):
            print("\n".join("     " + line for line in lines[1:]))
print(f"{len(jobs) - failed} of {len(jobs)} cases pass")
sys.exit(bool(failed))
