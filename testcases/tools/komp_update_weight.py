"""What a player with the published pack downloads for a new one, by edition, language and voice.

  komp_update_weight.py <published pack folder> <new pack folder> <staged release> [<weight.json>] [--check-reuse]

Counted as the launcher does it: the pieces he lacks, an archive of small files as a whole, the recipe and the list. The numbers of the notes and the
README include metadata. R1 of komp_updates_real.py compares the observed payload requests with the launcher proposal.
"""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
for name in ("old", "new", "stage"):
    parser.add_argument(name, type=Path)
parser.add_argument("output", type=Path, nargs="?")
parser.add_argument("--check-reuse", action="store_true", help="Reject mixed old/new ZIP groups for a standalone release")
args = parser.parse_args()
old, new, patch = args.old, args.new, args.stage
lists = [patch / name for name in ("manifest.json", "cumulative.json") if (patch / name).is_file()]
if len(lists) != 1:
    parser.error("Expected one standalone or cumulative manifest")
inventory, = lists
listed = json.loads(inventory.read_bytes())
piece = {f["sha256"]: f for f in listed["files"]}
groups = {g["asset"]: g["size"] for g in listed["groups"]}
cats = [json.loads((p / "catalog.json").read_text("utf8")) for p in (old, new)]
sums = {}
catalog, = (f for f in listed["files"] if f["path"] == "catalog.json")
if catalog["sha256"] != hashlib.sha256((new / "catalog.json").read_bytes()).hexdigest():
    parser.error("The manifest describes another candidate")
if args.check_reuse:
    if listed["format"] != 1 or inventory.name != "manifest.json":
        parser.error("--check-reuse requires a standalone release")
    previous = {row["sha256"] for row in cats[0]["artifacts"].values()}
    # Match the grouping contract in make_manifest.group_small. The catalog
    # must be downloadable before the player chooses a profile.
    classes = {}
    for row in listed["files"]:
        if row.get("group"):
            kind = "catalog" if row is catalog else ("old" if row["sha256"] in previous else "new")
            classes.setdefault(row["group"], set()).add(kind)
    mixed = sorted(name for name, kinds in classes.items() if len(kinds) > 1)
    if mixed:
        parser.error("Mixed release groups: " + ", ".join(mixed))


def key(p):
    return p["id"], p["language"], p.get("voice")


olds = {key(p): p for k in ("profiles", "voiceVariants") for p in cats[0][k]}
for p in (p for k in ("profiles", "voiceVariants") for p in cats[1][k]):
    have = {cats[0]["artifacts"][a]["sha256"] for a in olds[key(p)]["artifacts"]}
    want = {cats[1]["artifacts"][a]["sha256"] for a in p["artifacts"]} - have
    assets = {}
    for f in [piece[s] for s in want]:
        if f.get("group"):
            assets[f["group"]] = groups[f["group"]]
        else:
            assets[f["sha256"]] = f["size"]
    payload = sum(assets.values())
    if catalog.get("group"):
        assets[catalog["group"]] = groups[catalog["group"]]
    else:
        assets[catalog["sha256"]] = catalog["size"]
    sums[key(p)] = sum(assets.values()) + inventory.stat().st_size
    print(key(p), len(want), "files", f"{sums[key(p)] / 1e6:.1f} MB", payload, "payload bytes")
out = {i: round(max(v for k, v in sums.items() if k[0] == i) / 1e6) for i in ("full", "fixed")}
print(out)
if args.output:
    args.output.write_text(json.dumps(out), "utf8")
