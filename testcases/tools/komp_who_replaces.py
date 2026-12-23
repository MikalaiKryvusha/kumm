"""komp_who_replaces.py <pack folder> <asset name part>...: which archives of a composed pack carry one of the game's assets with this name.

The id of an asset stands in the table of contents of every archive that replaces it, so the ids of the game are looked up in the
raw bytes of all .utoc files. No archive is opened, also not those retoc cannot read. Reads only.
"""
import json
from pathlib import Path
import subprocess
import sys

RETOC = "D:/work/ai_sandbox/_tools/retoc-5.8/retoc.exe"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/OblivionRemastered-Windows.utoc")
pack, words = Path(sys.argv[1]), [w.lower() for w in sys.argv[2:]]
listing = subprocess.run([RETOC, "list", "--path", str(GAME)], capture_output=True, text=True, encoding="utf-8", check=True).stdout
ids = {}
for line in listing.splitlines():
    if any(w in line.lower() for w in words):
        ids[bytes.fromhex(line.split()[1])] = line.split("Content/")[-1]
assert ids, "the game has no such asset"
cat = json.loads((pack / "catalog.json").read_bytes())
tocs = {v["sha256"]: v for v in cat["artifacts"].values() if v["path"].endswith(".utoc")}
hits = 0
for item in tocs.values():
    raw = (pack / item["source"]).read_bytes()
    for number, name in ids.items():
        if number in raw:
            hits += 1
            print(item["path"].rsplit("/", 1)[-1], "|", name)
print(len(ids), "assets of the game,", len(tocs), "archives,", hits, "hits")
