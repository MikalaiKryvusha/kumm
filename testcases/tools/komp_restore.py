"""Checked restore for the KOMP test stand. Requires the coordinator's exclusive lease.

Supply independently retained catalogue and receipt SHA-256 values for both ends.
A marker left by an interrupted process or a failed recovery requires inspection.
Run only on a closed stand. This module never starts the game or changes saves.
"""
import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import subprocess
import shutil
import tempfile
import time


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


@dataclass(frozen=True)
class Pins:
    current_pack: Path
    current_catalogue: str
    target_catalogue: str
    current_receipt: str
    target_receipt: str


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def checksum(body):
    return hashlib.sha256(body).hexdigest()


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Repeated JSON key {key}")
        result[key] = value
    return result


def decode(raw, expected, what):
    require(checksum(raw) == expected, f"Changed {what}")
    return json.loads(raw, object_pairs_hook=unique)


def relative(path):
    parts = path.split("/")
    require(not PureWindowsPath(path).anchor and "\\" not in path and
            parts[0].casefold() != ".komp" and
            all(part not in ("", ".", "..") and not os.path.isreserved(part) for part in parts),
            f"Unsafe destination {path}")
    return path.casefold()


def validate(pack, raw, recipe, receipt):
    """Match the entire profile before opening any receipt-controlled destination."""
    doc = decode((pack / "catalog.json").read_bytes(), recipe, "catalogue")
    state = decode(raw, receipt, "receipt")
    require((state["recipeId"], state["version"], state["targetGame"]) ==
            (recipe, doc["release"], doc["gameVersion"]), "Receipt identity")
    key = state["profile"], state["language"], state["voice"]
    matches = [p for p in doc["profiles"] + doc.get("voiceVariants", [])
               if (p["id"], p["language"], p["voice"]) == key]
    require(len(matches) == 1, "Unknown or ambiguous profile")
    profile = matches[0]
    launch = state["launch"]
    # LaunchEntry uses the bootstrap for both an omitted and a null entry.
    entry = profile.get("launch")
    if entry is None:
        entry = "OblivionRemastered.exe"
    require((launch["entry"], launch["launchArguments"], launch["fingerprint"]) ==
            (entry, profile.get("launchArguments", []), doc["executableSha256"]), "Launch mismatch")
    require(all(type(launch.get(k)) is int and 0 < launch[k] < 2**63
                for k in ("shippingSize", "shippingWriteTime")), "Invalid shipping metadata")
    history = state.get("appliedConfigEdits", [])
    require(isinstance(history, list) and all(isinstance(s, str) and
            re.fullmatch("[a-z0-9][a-z0-9.-]{0,95}", s) for s in history) and
            len(set(history)) == len(history) and type(state.get("preserveQuickbar", False)) is bool,
            "Invalid settings history")
    expected = {}
    for k in profile["artifacts"]:
        item = doc["artifacts"][k]
        name = relative(item["path"])
        require(name not in expected and re.fullmatch("[0-9a-f]{64}", item["sha256"])
                and item["source"] == "payload/" + item["sha256"], "Bad catalogue entry")
        expected[name] = item
    require(len(state["files"]) == len(expected) > 0, "Wrong receipt length")
    entries = {}
    for row in state["files"]:
        name = relative(row["path"])
        require(name not in entries and name in expected, "Duplicate or foreign receipt member")
        target = expected[name]
        require("original" in row and all(row[k] == target.get(k) for k in ("path", "sha256", "original")),
                "Receipt row differs from catalogue")
        if "preinstalled" in row:
            require(isinstance(row["preinstalled"], str) and re.fullmatch("[0-9a-fA-F]{64}", row["preinstalled"]),
                    "Invalid preinstalled digest")
        # Kept settings omit both cache fields. Their recorded SHA belongs to the pack.
        if "bytes" not in row and "writeTime" not in row:
            require(row["original"] is None and name.endswith((".ini", ".toml")),
                    "Missing file metadata outside kept settings")
        else:
            require(type(row.get("bytes")) is int and row["bytes"] == target["size"] and
                    type(row.get("writeTime")) is int and 0 < row["writeTime"] < 2**63,
                    "Invalid file metadata")
        entries[name] = row
    return state, entries


def original_set(rows):
    return {p: (r.get("original"), r.get("preinstalled")) for p, r in rows.items()
            if r.get("original") is not None or r.get("preinstalled") is not None}


def unchanged(path, expected):
    if expected is None:
        if os.path.lexists(path):
            raise FileExistsError(f"Unmanaged or unexpected file {path}")
    elif digest(path) != expected:
        raise OSError(f"File differs from expected content: {path}")


def verify(root, rows):
    for row in rows.values():
        unchanged(root / row["path"], row["sha256"])


def claim(path, data):
    with path.open("xb") as stream:
        require(stream.write(data) == len(data), "Short marker write")
        stream.flush()
        os.fsync(stream.fileno())
    unchanged(path, checksum(data))


def lease():
    """Verify the exact lease before reading the installation and again before modifying it."""
    who = os.environ.get("KOMP_LOCK_WHO", "")
    require(re.fullmatch(r"kumm[-_a-zA-Z0-9]*", who), "Set KOMP_LOCK_WHO to the active KUMM lease")
    check = subprocess.run(["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs", "status"],
                           capture_output=True, text=True, encoding="utf8", timeout=15)
    require(check.returncode == 3 and check.stdout.startswith("BUSY " + who + " "), "Wrong machine lease")


def idle():
    result = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, timeout=30, check=True)
    names = result.stdout.lower()
    if not names.strip() or b"oblivionremastered" in names or b"krinikoblivionlauncher" in names:
        raise RuntimeError("Cannot establish that both game and launcher are closed")


def space_required(have, want, changed, prior):
    # Backup both directions of a replacement and leave room for a rollback copy.
    old = [have[p]["bytes"] for p in prior]
    new = [want[p]["bytes"] for p in changed]
    return sum(old) + sum(new) + max(old + new + [0]) + 32 * 2**20


def main(pack, saved, backup, pins):
    """Copy the selected payload, or compensate. Never infer trust from either receipt."""
    if not __debug__:
        raise RuntimeError("Restore requires enabled assertions")
    lease()
    start = time.perf_counter()
    root = GAME.resolve(strict=True)
    journal = RECEIPT
    require(journal == root / ".komp/installation.json", "Inconsistent game and receipt")
    require(not journal.parent.is_symlink() and not journal.parent.is_junction(), "Linked state folder")
    mirror = journal.with_name("installation.copy.json")
    marker = journal.with_name("restore.pending.json")
    undo = journal.parent / "transaction/undo.json"
    backup = backup.resolve()
    require(not backup.is_relative_to(root) and all(not backup.is_relative_to(p.resolve())
            for p in (pack, pins.current_pack)), "Backup must be outside the installation and inputs")
    idle()
    for path in (marker, undo, backup, mirror.with_name(mirror.name + ".new")):
        unchanged(path, None)
    raw = journal.read_bytes()
    source, have = validate(pins.current_pack, raw, pins.current_catalogue, pins.current_receipt)
    target, want = validate(pack, saved.read_bytes(), pins.target_catalogue, pins.target_receipt)
    for side, rows in (("current", have), ("saved", want)):
        for row in rows.values():
            if "bytes" not in row:
                raise ValueError(f"Kept setting in {side} receipt requires separate reconciliation: {row['path']}")
    require(source["targetGame"] == target["targetGame"] and
            source["launch"]["fingerprint"] == target["launch"]["fingerprint"], "Game mismatch")
    require(original_set(have) == original_set(want), "Stock or preinstalled ownership change requires launcher")
    require(source.get("appliedConfigEdits", []) == target.get("appliedConfigEdits", []) and
            source.get("preserveQuickbar", False) == target.get("preserveQuickbar", False),
            "Do not replace settings history")
    receipts = [journal]
    if os.path.lexists(mirror):
        unchanged(mirror, pins.current_receipt)
        receipts.append(mirror)
    changed = [p for p in want if p not in have or have[p]["sha256"] != want[p]["sha256"]]
    gone = [p for p in have if p not in want]
    touched = changed + gone
    prior = [p for p in touched if p in have]
    paths = {p: root / row["path"] for p, row in (have | want).items()}
    for p in have.keys() & want.keys():
        require(have[p]["path"] == want[p]["path"], "Case-only path changes require the launcher")
    for path in [*paths.values(), *receipts]:
        require(path.resolve() == path, f"Linked destination {path}")
    for path in [*receipts, *(paths[p] for p in touched)]:
        unchanged(staging(path), None)
    for p in changed:
        row = want[p]
        unchanged(pack / "payload" / row["sha256"], row["sha256"])
        if p not in have:
            unchanged(paths[p], None)
    need = space_required(have, want, changed, prior)
    parent = next(p for p in backup.parents if p.exists())
    for directory in (root, parent):
        if shutil.disk_usage(directory).free < 120 * 2**30 + need:
            raise OSError("Restore would breach the 120 GiB reserve")
    verify(root, have)
    checked = time.perf_counter()
    backup.mkdir(parents=True)
    copies = {p: backup / "files" / have[p]["path"] for p in prior}
    for p, dest in copies.items():
        put(paths[p], dest)
        unchanged(dest, have[p]["sha256"])
    for path in receipts:
        put(raw, backup / path.name)
        unchanged(backup / path.name, pins.current_receipt)
    note = json.dumps(dict(backup=str(backup), current=pins.current_receipt, target=pins.target_receipt,
                           source=pins.current_catalogue, destination=pins.target_catalogue)).encode()
    for path in receipts:
        unchanged(path, pins.current_receipt)
    if len(receipts) == 1:
        unchanged(mirror, None)
    unchanged(undo, None)
    lease()
    claim(marker, note)
    attempted = []
    published = []
    encoded = None
    try:
        for p in touched:
            unchanged(paths[p], have[p]["sha256"] if p in have else None)
            attempted.append(p)
            if p in want:
                row = want[p]
                put(pack / "payload" / row["sha256"], paths[p])
                stat = paths[p].stat()
                row.update(bytes=stat.st_size, writeTime=EPOCH + stat.st_mtime_ns // 100)
            else:
                paths[p].unlink()
        verify(root, want)
        for p in gone:
            unchanged(paths[p], None)
        encoded = json.dumps(target, ensure_ascii=False, separators=(",", ":")).encode()
        # The primary remains authoritative until the last publication.
        for path in reversed(receipts):
            unchanged(path, pins.current_receipt)
            published.append(path)
            put(encoded, path)
            unchanged(path, checksum(encoded))
        for path in [*receipts, *(paths[p] for p in touched)]:
            unchanged(staging(path), None)
        for path in receipts:
            unchanged(path, checksum(encoded))
        if len(receipts) == 1:
            unchanged(mirror, None)
        unchanged(marker, checksum(note))
        marker.unlink()
    except BaseException as failure:
        errors = []
        for p in reversed(attempted):
            try:
                current = digest(paths[p]) if os.path.lexists(paths[p]) else None
                if current == have.get(p, {}).get("sha256"):
                    continue
                require(current == want.get(p, {}).get("sha256"), f"Unexpected content {paths[p]}")
                if p in have:
                    unchanged(copies[p], have[p]["sha256"])
                    put(copies[p], paths[p], rollback=True)
                else:
                    paths[p].unlink()
            except Exception as exc:
                errors.append(exc)
        try:
            verify(root, have)
            for p in changed:
                if p not in have:
                    unchanged(paths[p], None)
        except Exception as exc:
            errors.append(exc)
        if not errors:
            for path in published:
                try:
                    if digest(path) != pins.current_receipt:
                        unchanged(path, checksum(encoded))
                        put(raw, path, rollback=True)
                except Exception as exc:
                    errors.append(exc)
        try:
            for path in receipts:
                unchanged(path, pins.current_receipt)
            if len(receipts) == 1:
                unchanged(mirror, None)
            unchanged(marker, checksum(note))
            if not errors:
                marker.unlink()
        except Exception as exc:
            errors.append(exc)
        if errors:
            raise ExceptionGroup(f"Uncertain restore, inspect {backup} and {marker} before retry", errors) from failure
        raise
    return dict(files=len(want), written=len(changed), removed=len(gone), backup_files=len(prior),
                verified_s=round(checked-start, 3), total_s=round(time.perf_counter()-start, 3),
                receipt=checksum(encoded))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("pack", "saved", "backup"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--current-pack", type=Path, required=True)
    for key in ("current-catalogue", "target-catalogue", "current-receipt", "target-receipt"):
        parser.add_argument("--" + key, required=True)
    args = vars(parser.parse_args())
    inputs = [args.pop(key) for key in ("pack", "saved", "backup")]
    print(json.dumps(main(*inputs, Pins(**args))))
