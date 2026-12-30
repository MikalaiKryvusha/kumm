"""verify_install.py dNN [LANG VOICE EDITION]   the installed build against its accepted catalogue: both receipts, the recipe, every file. The check start19.ps1 does at a clean end."""
import concurrent.futures
import hashlib
import json
import sys
from pathlib import Path

build, lang, voice, edition = (sys.argv[1:] + ["ru", "SynthVoiceRu", "full"][len(sys.argv) - 2:])[:4]
game = Path("D:/Games/Oblivion/Oblivion_Remastered")
pack = Path("D:/work/ai_sandbox/KUMM/.work/komp051")/build
pin = "db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb" if build == "d20" else (pack/"accepted.sha256").read_text("ascii").strip()


def h(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


assert h(pack/"catalog.json") == pin, "catalogue"
cat = json.loads((pack/"catalog.json").read_bytes())
a, b = game/".komp/installation.json", game/".komp/installation.copy.json"
assert a.read_bytes() == b.read_bytes(), "receipts"
now = json.loads(a.read_text("utf-8-sig"))
assert now["recipeId"] == pin, f"installed is {now['recipeId'][:12]}"
p, = [p for p in cat["profiles"] + cat["voiceVariants"] if (p["id"], p["language"], p["voice"]) == (edition, lang, voice)]
files = {cat["artifacts"][k]["path"]: cat["artifacts"][k]["sha256"] for k in p["artifacts"]}
assert files == {r["path"].replace(chr(92), "/"): r["sha256"] for r in now["files"]}, "receipt and catalogue"
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    bad = [k for k, v in zip(files, pool.map(h, [game/k for k in files])) if files[k] != v]
assert not bad, bad
print(len(files), "hashes, recipe and both receipts verified", build, h(a)[:12])
