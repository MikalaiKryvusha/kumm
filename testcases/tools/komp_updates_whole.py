"""What do the published launchers make of a whole release, X.Y.0? komp_updates_whole.py <work folder> <delivery folder> <pack folder> <launcher.exe> ...

The work folder holds feed.json, the live list of releases. The delivery folder is the output of pack/cumulative.py without --base, its notes lie beside it as
<delivery>.notes.md, the pack folder has catalog.json. komp_updates_live.py asks the same of a release in pieces, format 3. A whole one is of format 1, which every
launcher from 0.5.0 on reads, and it leans on nothing: the cases W3 and W4 take all older packs out of the feed. Each launcher also names, by its own planner, what it
would fetch for each of the eight variants, W5 holds that no address leads out of the release. Reads only, no window, no network, the game may run. About a minute.
Exit 1 when a case fails.

--feed selects a retained release list. --manifest-sha256 uses a previously
verified inventory to rehearse the readers without opening delivery payloads.
Omit that option for the original independent on-disk verification.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess as sp
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from komp_launcher_tree import REPO  # noqa: E402

def version(value):
    if not re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", value):
        raise ValueError("Invalid stable version: " + value)
    return tuple(map(int, value.split(".")))


def number(exe):
    return re.fullmatch(r"KrinikOblivionLauncher_(\d+\.\d+\.\d+)", exe.stem)[1]


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate key in release inputs")
    return result


parser = argparse.ArgumentParser(description=__doc__)
for arg in ("work", "staged", "pack"):
    parser.add_argument(arg, type=Path)
parser.add_argument("launchers", nargs="+", type=Path)
parser.add_argument("--feed", type=Path)
parser.add_argument("--manifest-sha256")
args = parser.parse_args()
work, staged, pack = (a.resolve() for a in (args.work, args.staged, args.pack))
launchers = sorted((a.resolve() for a in args.launchers), key=lambda p: version(number(p)))
if len({number(p) for p in launchers}) != len(launchers):
    raise ValueError("Duplicate launcher version")
raw = (staged / "manifest.json").read_bytes()
if args.manifest_sha256 is not None and hashlib.sha256(raw).hexdigest() != args.manifest_sha256:
    raise ValueError("Wrong manifest digest")
manifest = json.loads(raw, object_pairs_hook=unique)
tag = manifest["tag"]
target = version(manifest["version"])
if tag != "v" + manifest["version"] or target[2] != 0 or manifest["format"] != 1 or manifest.keys() & {"base", "sources"}:
    raise ValueError("Not a whole release")
notes = staged.with_name(staged.name + ".notes.md").read_text("utf8")
game = re.search(r"sha256:([0-9a-f]{64})", notes)[1]
catalog = (pack / "catalog.json").read_bytes()
rows = unique([(r["path"], r) for r in manifest["files"]])
if (hashlib.sha256(catalog).hexdigest() != rows["catalog.json"]["sha256"]
        or len(catalog) != rows["catalog.json"]["size"]):
    raise ValueError("Different staged catalog")
doc = json.loads(catalog, object_pairs_hook=unique)
if doc["release"] != manifest["version"] or doc["executableSha256"] != game:
    raise ValueError("Different catalog version or game")
SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download"
feed = args.feed or work / "feed.json"
live = unique([(r["tag_name"], r) for r in json.loads(feed.read_bytes(), object_pairs_hook=unique)
               if not r.get("draft") and not r.get("prerelease")])
packs = [r for t, r in live.items() if re.fullmatch(r"v\d+\.\d+\.\d+", t)
         and version(t[1:]) < target and "sha256:" + game in (r.get("body") or "")]
if not packs:
    raise ValueError("No previous stable pack for this game in the supplied feed")
prior = max((r["tag_name"][1:] for r in packs), key=version)
print("Previous pack", prior, "from", feed, "→", tag, flush=True)
offered = [version(t[10:]) for t in live if re.fullmatch(r"launcher-v\d+\.\d+\.\d+", t)]
if not offered:
    raise ValueError("No stable launcher in the supplied feed")
work.mkdir(exist_ok=True)
probe = work / "readers.exe"
sp.run([runpy.run_path(str(REPO / "KrinikOblivionLauncher/build.py"))["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(probe), HERE / "komp_updates_readers.cs"], check=True)


def digest(path):
    with path.open("rb") as stream:
        return path.name, path.stat().st_size, "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest()


def asset(t, name, size, sha):
    return dict(name=name, size=size, digest=sha, state="uploaded", browser_download_url=f"{SITE}/{t}/{name}")


units = runpy.run_path(str(REPO / "pack/cumulative.py"))["units"](manifest)
if args.manifest_sha256 is not None:
    ASSETS = [asset(tag, n, s, "sha256:" + d) for n, (s, d) in sorted(units.items())]
    ASSETS.append(asset(tag, "manifest.json", len(raw), "sha256:" + args.manifest_sha256))
    print("Metadata only:", len(units), "units, no delivery payload verification", flush=True)
else:
    with ThreadPoolExecutor(6) as pool:
        ASSETS = [asset(tag, *row) for row in pool.map(digest, sorted(staged.iterdir()))]


def expected_sources():
    result = {}
    for profile in doc["profiles"] + doc.get("voiceVariants", []):
        key = "/".join(profile[k] for k in ("id", "language", "voice"))
        wanted = {doc["artifacts"][k]["source"] for k in profile["artifacts"]} | {"catalog.json"}
        names = set()
        for path in wanted:
            row = rows[path]
            if "parts" in row:
                names.update(p["asset"] for p in row["parts"])
            else:
                names.add(row.get("group") or row["asset"])
        if key in result:
            raise ValueError("Repeated variant " + key)
        result[key] = sum(units[name][0] for name in names)
    if set(result) != {f"{e}/{l}/{v}" for e in ("fixed", "full") for l in ("en", "ru") for v in ("original", "SynthVoiceRu")}:
        raise ValueError("Incomplete eight-profile matrix")
    return sorted(f"{k} {tag}={size}" for k, size in result.items())


expected = expected_sources()


def released(assets=None, text=notes):
    return dict(tag_name=tag, body=text, assets=ASSETS if assets is None else assets)


def launcher(v):
    label = "launcher-v" + v
    if label in live:
        return live[label]
    # Older published launchers may have been retired. For the isolated self
    # case use that archived EXE, never substitute another release's digest.
    return archived[v]


def ask(job):
    exe, name, feed, installed, _ = job
    with tempfile.TemporaryDirectory(dir=work) as folder:
        return observe(exe, feed, installed, Path(folder))


def observe(exe, feed, installed, folder):
    (folder / "feed.json").write_text(json.dumps(feed), "utf8")
    (folder / "inventory.json").write_bytes(raw)
    done = sp.run([probe, exe, folder / "feed.json", folder / "inventory.json", game, number(exe), installed, pack], cwd=folder, timeout=120, capture_output=True, text=True,
                  encoding="utf8", errors="replace", env=dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(folder)))
    if done.returncode:
        return "ERROR " + done.stderr.strip()[:400]
    return done.stdout.strip() or "ERROR empty reader output"


jobs, newest = [], launchers[-1]
archived = {}
for exe in launchers:
    v = number(exe)
    if "launcher-v" + v not in live:
        label = "launcher-v" + v
        archived[v] = dict(tag_name=label, body="", assets=[asset(label, *digest(exe))])
    for order, turn in (("new first", list), ("old first", lambda rows: list(reversed(rows)))):
        for old in dict.fromkeys(("0.4.1", "0.4.6", prior)):
            jobs.append((exe, f"W1 {order}, {old} installed", turn([launcher(v), released()] + packs), old, f"{tag} Pack"))
        jobs.append((exe, f"W2 {order}, nothing installed", turn([launcher(v), released()] + packs), "0.0.1", f"{tag} Pack"))
        for old in dict.fromkeys(("0.4.6", prior)):
            jobs.append((exe, f"W3 {order}, every older pack is deleted, {old} installed", turn([launcher(v), released()]), old, f"{tag} Pack"))
            if exe != newest:
                jobs.append((exe, f"W6 {order}, a newer launcher is out, {old} installed", turn([launcher(number(newest)), released()] + packs), old, f"{tag} Launcher"))
    jobs.append((exe, "W4 every older pack is deleted, nothing installed", [launcher(v), released()], "0.0.1", f"{tag} Pack"))
own = next(a for a in ASSETS if a["name"] in units and a["name"] != rows["catalog.json"].get("group"))
rest = [a for a in ASSETS if a is not own]
for name, assets in {"lacks a file": rest, "has a file of another digest": rest + [dict(own, digest="sha256:" + "1" * 64)], "is still uploading a file": rest + [dict(own, state="starter")]}.items():
    jobs.append((newest, f"W7 the release {name}", [launcher(number(newest)), released(assets)] + packs, "0.4.6", "refused"))
for exe in launchers:
    v = number(exe)
    jobs.append((exe, "W8 missing part", [launcher(v), released(rest)] + packs, prior, "refused"))
    jobs.append((exe, "W8 restored part", [launcher(v), released()] + packs, prior, f"{tag} Pack"))
    action = "Launcher" if max(offered) > version(v) else "Pack"
    jobs.append((exe, f"W9 real feed, {prior} installed", [released()] + [r for t, r in live.items() if t != tag],
                 prior, f"{tag} {action}"))

failed = 0
with ThreadPoolExecutor(1 if args.manifest_sha256 is not None else 6) as pool:
    for (exe, name, _, _, want), said in zip(jobs, pool.map(ask, jobs)):
        lines = said.splitlines()
        # A release that is not whole is not offered, the launcher names it or falls back to the pack before.
        ok = not lines[0].startswith(f"{tag} Pack") and "ERROR" not in lines[0] if want == "refused" else lines[0] == want
        if name == "W8 missing part":
            ok = lines[0].startswith(f"{tag} Unavailable") and own["name"] in said
        if want == f"{tag} Pack":
            ok = ok and sorted(line.strip() for line in lines[1:]) == expected  # W5, exact tag and bytes
        failed += not ok
        print("PASS" if ok else "FAIL", number(exe), name, "·", lines[0][:170], "" if ok else f"· expected {want}")
        if name == "W1 new first, 0.4.6 installed" and exe in (launchers[0], newest):
            print("\n".join("     " + line for line in lines[1:]))
print(f"{len(jobs) - failed} of {len(jobs)} cases pass")
sys.exit(bool(failed))
