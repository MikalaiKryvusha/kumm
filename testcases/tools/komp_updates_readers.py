"""Which base does a published launcher take? komp_updates_readers.py <work folder> <launcher.exe> ...

The work folder holds feed.json (the live list of releases) and m<version>.json (the published inventories), both by gh, and may hold
catalog044/catalog.json of the published pack, then every accepted case also says how much each of the eight variants takes from which release.
The next pack 0.4.5 is the published 0.4.4 under another number, so every name, size and digest is a real one. Reads only, no window, no network.
"""
from concurrent.futures import ThreadPoolExecutor
import copy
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

work, launchers = Path(sys.argv[1]).resolve(), [Path(a).resolve() for a in sys.argv[2:]]
csc = runpy.run_path(str(REPO / "KrinikOblivionLauncher/build.py"))["find_csc"]()
live = {r["tag_name"]: r for r in json.loads((work / "feed.json").read_text("utf8"))}
model = json.loads((work / "m0.4.4.json").read_bytes())
pin = hashlib.sha256((work / "m0.4.0.json").read_bytes()).hexdigest()
own_pin = hashlib.sha256((work / "m0.4.4.json").read_bytes()).hexdigest()
game = re.search(r"sha256:([0-9a-f]{64})", live["v0.4.4"]["body"])[1]
SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download"


def row(name, size, digest, tag):
    return dict(name=name, size=size, digest="sha256:" + digest, state="uploaded", browser_download_url=f"{SITE}/{tag}/{name}")


units = {g["asset"]: (g["size"], g["sha256"]) for g in model["groups"]}
for f in model["files"]:
    for u in f.get("parts", [f] if "asset" in f else []):
        units[u["asset"]] = (u["size"], u["sha256"])
catalog = next(f for f in model["files"] if f["path"] == "catalog.json")
own = {catalog.get("group") or catalog.get("asset")}
there = {t: {a["name"] for a in live[t]["assets"]} for t in ("v0.4.0", "v0.4.4")}


def pack(base_tag, base_pin, inherited, marker=None):
    """The release 0.4.5 and its inventory: everything outside `inherited` lies in 0.4.5 itself."""
    inherited = sorted(set(inherited) & units.keys() - own)
    raw = json.dumps(dict(copy.deepcopy(model), version="0.4.5", tag="v0.4.5", root="Krinik_Oblivion_Mod_Pack_0_4_5",
                          base=dict(tag=base_tag, sha256=base_pin, assets=inherited))).encode()
    assets = [row(n, *units[n], "v0.4.5") for n in sorted(units.keys() - set(inherited))]
    body = marker or f"<!-- krinik-series: 2 game:1.512.105.0 sha256:{game} base:{base_pin} -->"
    return dict(tag_name="v0.4.5", body=body + "\n<!-- krinik-voice: independent -->",
                assets=assets + [row("cumulative.json", len(raw), hashlib.sha256(raw).hexdigest(), "v0.4.5")]), raw


# Everything of 0.4.4 the base does not have. The groups of small files are left out: they are cheap and change in every version.
heavy = [n for n in units.keys() - there["v0.4.0"] - own if units[n][0] > 5_000_000]
filled = copy.deepcopy(live["v0.4.0"])
filled["assets"] += [row(n, *units[n], "v0.4.0") for n in heavy]
print(f"to add to v0.4.0: {len(heavy)} files, {sum(units[n][0] for n in heavy) / 1e6:.1f} MB")
cases = {
    "today's way, base v0.4.0": (pack("v0.4.0", pin, there["v0.4.0"]), None),
    "base v0.4.4 with its own list": (pack("v0.4.4", own_pin, there["v0.4.4"]), None),
    "base v0.4.4 under the mark of v0.4.0": (pack("v0.4.4", pin, there["v0.4.4"]), None),
    "base v0.4.0, voices only in v0.4.4": (pack("v0.4.0", pin, there["v0.4.0"] | set(heavy)), None),
    "base v0.4.0 with the voices added to it": (pack("v0.4.0", pin, there["v0.4.0"] | set(heavy)), filled),
    "a newer format": (pack("v0.4.0", pin, there["v0.4.0"], f"<!-- krinik-series: 3 game:1.512.105.0 sha256:{game} base:{pin} -->"), None),
}
probe, stage = work / "readers.exe", work / "catalog044"
sp.run([csc, "-nologo", "-langversion:latest", "-out:" + str(probe), HERE / "komp_updates_readers.cs"], check=True)


def ask(job):
    exe, number, (name, ((release, raw), base)) = job
    version = re.search(r"_(\d+\.\d+\.\d+)$", exe.stem)[1]
    folder = work / "cases" / f"{version}_{number}"
    folder.mkdir(parents=True, exist_ok=True)
    # The newest launcher in the feed is the one that asks, otherwise it is offered its own update first.
    itself = json.loads(json.dumps(live["launcher-v0.5.4"]).replace("0.5.4", version))
    packs = [release] + [base if base and t == "v0.4.0" else r for t, r in live.items() if t.startswith("v")]
    (folder / "feed.json").write_text(json.dumps([itself] + packs), "utf8")
    (folder / "inventory.json").write_bytes(raw)
    args = [probe, exe, folder / "feed.json", folder / "inventory.json", game, version, "0.4.4"]
    if (stage / "catalog.json").exists():
        args.append(stage)
    done = sp.run(args, cwd=folder, capture_output=True, text=True, encoding="utf8", errors="replace", timeout=60,
                  env=dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(folder)))
    return version, name, sum(a["size"] for a in release["assets"]), done.stdout.strip() or done.stderr.strip()[:600]


jobs = [(exe, n, case) for n, case in enumerate(cases.items()) for exe in launchers]
with ThreadPoolExecutor(6) as pool:
    last = None
    for version, name, size, said in pool.map(ask, jobs):
        if name != last:
            print(f"\n{name} · 0.4.5 weighs {size / 1e6:.1f} MB")
        last = name
        print(f"  {version}: {said}")
