"""What a player with the published pack downloads for a new one, by edition, language and voice.

  komp_update_weight.py <published pack folder> <new pack folder> <staged patch of pieces.py> [<weight.json>]

Counted as the launcher does it: the pieces he lacks, an archive of small files as a whole, the recipe and the list. The numbers of the notes and the
README come from here. [NOT-TESTED against the number of the launcher itself, case R1 of komp_updates_real.py shows it. Candidate c6 of 0.4.5 against 0.4.4 gave 388 MB for Full, 9 MB for Fixed Vanilla]
"""
import json
from pathlib import Path
import sys

old, new, patch = map(Path, sys.argv[1:4])
listed = json.loads((patch / "cumulative.json").read_text("utf8"))
piece = {f["sha256"]: f for f in listed["files"]}
groups = {g["asset"]: g["size"] for g in listed["groups"]}
cats = [json.loads((p / "catalog.json").read_text("utf8")) for p in (old, new)]
sums = {}


def key(p):
    return p["id"], p["language"], p.get("voice")


olds = {key(p): p for k in ("profiles", "voiceVariants") for p in cats[0][k]}
for p in (p for k in ("profiles", "voiceVariants") for p in cats[1][k]):
    have = {cats[0]["artifacts"][a]["sha256"] for a in olds[key(p)]["artifacts"]}
    want = {cats[1]["artifacts"][a]["sha256"] for a in p["artifacts"]} - have
    assets = {}
    for f in [piece[s] for s in want] + [next(f for f in listed["files"] if f["path"] == "catalog.json")]:
        if f.get("group"):
            assets[f["group"]] = groups[f["group"]]
        else:
            assets[f["sha256"]] = f["size"]
    sums[key(p)] = sum(assets.values()) + (patch / "cumulative.json").stat().st_size
    print(key(p), len(want), "files", f"{sums[key(p)] / 1e6:.1f} MB")
out = {i: round(max(v for k, v in sums.items() if k[0] == i) / 1e6) for i in ("full", "fixed")}
print(out)
if len(sys.argv) > 4:
    Path(sys.argv[4]).write_text(json.dumps(out), "utf8")
