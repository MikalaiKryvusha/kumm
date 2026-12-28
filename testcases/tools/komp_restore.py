"""Return the game to an earlier local installation after komp_switch.ps1: komp_restore.py <pack folder> <saved installation.json> <new backup folder>.

The launcher refuses a lower release number by design, so a candidate 0.4.2 cannot be switched back to a development
build that is numbered 0.4.1. This script copies the differing files from the pack folder, removes the files that only
the current installation owns, writes the saved receipt with fresh file times and hashes everything. The game must be
closed. On failure roll back from the backup. A second failure requires inspection
of the reported files and the preserved backup before any new installation.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
RECEIPT = GAME / ".komp/installation.json"
EPOCH = 621355968000000000  # .NET ticks at 1970


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def staging(target):
    return target.with_suffix(".restore") if target == RECEIPT else target.with_name(target.name + ".restore")


def put(source, target, *, rollback=False):
    target.parent.mkdir(parents=True, exist_ok=True)
    # Claim the name exclusively. Rollback must also work if another writer owns that name.
    if rollback:
        folder = Path(tempfile.mkdtemp(dir=target.parent))
    else:
        folder = staging(target)
        folder.mkdir()
    fresh = folder / "data"
    try:
        stream = fresh.open("xb")
        try:
            with stream:
                if isinstance(source, bytes):
                    stream.write(source)
                else:
                    with source.open("rb") as src:
                        shutil.copyfileobj(src, stream)
            os.replace(fresh, target)
        except BaseException:
            fresh.unlink(missing_ok=True)
            raise
    finally:
        folder.rmdir()


def recover(backup, have, want, changed, kept):
    """Try every independent repair. Only a verified payload can take the previous receipt."""
    failures = []
    for p in changed:
        target = GAME / p
        if p in have or not target.exists():
            continue
        try:
            if digest(target) != want[p]["sha256"]:
                raise FileExistsError(f"Unrecognized new file: {target}")
            target.unlink()
        except OSError as exc:
            failures.append(exc)
    for p in kept:
        try:
            put(backup / "files" / p, GAME / p, rollback=True)
        except OSError as exc:
            exc.add_note(f"Restoring {p}")
            failures.append(exc)
    verified = True
    for p, item in have.items():
        try:
            if digest(GAME / p) != item["sha256"]:
                raise OSError(f"Original hash mismatch: {p}")
        except OSError as exc:
            verified = False
            failures.append(exc)
    for p in changed:
        if p not in have and os.path.lexists(GAME / p):
            verified = False
            failures.append(OSError(f"Unexpected file after recovery: {p}"))
    if verified:
        try:
            put(backup / "installation.json", RECEIPT, rollback=True)
            if digest(RECEIPT) != digest(backup / "installation.json"):
                raise OSError("Original receipt mismatch")
        except OSError as exc:
            failures.append(exc)
    if failures:
        raise ExceptionGroup(f"Check recovery against {backup} before retry", failures)


def main(pack, saved, backup):
    if not __debug__:
        raise RuntimeError("Restore requires enabled assertions")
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
        assert p in have or not os.path.lexists(GAME / p), "foreign file " + p

    def check_staging():
        for target in [RECEIPT, *(GAME / p for p in changed + gone)]:
            if os.path.lexists(staging(target)):
                raise FileExistsError(staging(target))

    check_staging()
    for p, item in have.items():
        if digest(GAME / p) != item["sha256"]:
            raise OSError(f"Installed file differs from the current receipt: {p}")
    backup.mkdir(parents=True)
    kept = [p for p in changed + gone if p in have]
    for p in kept:
        put(GAME / p, backup / "files" / p)
        if digest(backup / "files" / p) != have[p]["sha256"]:
            raise OSError(f"Backup mismatch: {p}")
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
        put(json.dumps(old, ensure_ascii=False, separators=(",", ":")).encode(), RECEIPT)
        check_staging()
    except BaseException as original:
        try:
            recover(backup, have, want, changed, kept)
        except ExceptionGroup as failures:
            raise failures from original
        raise
    print("restored", old["version"], old["recipeId"][:12], "files", len(want), "written", len(changed), "removed", len(gone))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:4]))
