"""Return the game to an earlier local installation after komp_switch.ps1: komp_restore.py <pack folder> <saved installation.json> <new backup folder>.

The launcher refuses a lower release number by design, so a candidate 0.4.2 cannot be switched back to a development
build that is numbered 0.4.1. This script copies the differing files from the pack folder, removes the files that only
the current installation owns, writes the saved receipt with fresh file times and hashes everything. The game must be
closed. Any failure puts the backup back. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game.md]
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
RECEIPT = GAME / ".komp/installation.json"
EPOCH = 621355968000000000  # .NET ticks at 1970


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def put(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    fresh = target.with_name(target.name + ".restore")
    shutil.copyfile(source, fresh)
    os.replace(fresh, target)


def main(pack, saved, backup):
    running = subprocess.run(["tasklist"], capture_output=True).stdout.lower()
    assert b"oblivionremastered" not in running and b"krinikoblivionlauncher" not in running, "close the game and the launcher"
    now, old = json.loads(RECEIPT.read_bytes()), json.loads(saved.read_bytes())
    assert digest(pack / "catalog.json") == old["recipeId"], "the pack folder is not the saved recipe"
    have, want = ({f["path"]: f for f in r["files"]} for r in (now, old))
    changed = [p for p in want if p not in have or have[p]["sha256"] != want[p]["sha256"]]
    gone = [p for p in have if p not in want]
    # A file of the game that both installations replace keeps its stock copy, only our file changes: Plugins.txt between 0.4.5 and 0.4.4, 24 December 2026.
    same = {p for p in changed if p in have and have[p].get("original") == want[p].get("original")}
    assert not any((want.get(p) or have[p]).get("original") for p in changed + gone if p not in same), "a stock original is involved"
    for p in changed:
        assert digest(pack / "payload" / want[p]["sha256"]) == want[p]["sha256"], p
        assert p in have or not (GAME / p).exists(), "foreign file " + p
    backup.mkdir(parents=True)
    kept = [p for p in changed + gone if p in have]
    for p in kept:
        assert digest(GAME / p) == have[p]["sha256"], p
        put(GAME / p, backup / "files" / p)
    shutil.copyfile(RECEIPT, backup / "installation.json")
    try:
        for p in changed:
            put(pack / "payload" / want[p]["sha256"], GAME / p)
            stat = (GAME / p).stat()
            want[p].update(bytes=stat.st_size, writeTime=EPOCH + stat.st_mtime_ns // 100)
        for p in gone:
            (GAME / p).unlink()
        for p, f in want.items():
            assert digest(GAME / p) == f["sha256"], p
        fresh = RECEIPT.with_suffix(".restore")
        fresh.write_bytes(json.dumps(old, ensure_ascii=False, separators=(",", ":")).encode())
        os.replace(fresh, RECEIPT)
    except BaseException:
        for p in changed:
            if p not in have and (GAME / p).exists():
                (GAME / p).unlink()
        for p in kept:
            put(backup / "files" / p, GAME / p)
        shutil.copyfile(backup / "installation.json", RECEIPT)
        raise
    print("restored", old["version"], old["recipeId"][:12], "files", len(want), "written", len(changed), "removed", len(gone))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:4]))
