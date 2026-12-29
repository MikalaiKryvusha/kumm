"""Retain the two most recent verified player configurations outside a stand.

[TESTED: 2026-12-29 · capture, verify and stage, testcases/reports/2026-12-29_coord39.md]. Run capture under the game lease with
the game closed. Verify before setup and after recovery. Stage only extracts
a validated snapshot to a fresh directory, never over the player's files.
"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tempfile
import time
import zipfile

ROOT = Path(__file__).resolve().parents[2]
STORE = ROOT / ".work/owner_settings/OblivionRemastered"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
SAVED = Path.home() / "Documents/My Games/Oblivion Remastered/Saved"
WIN = "OblivionRemastered/Binaries/Win64/"
MOD = WIN + "ue4ss/Mods/"
SETTINGS = "SaveGames/Save_Settings.sav"
SLOTS = ("current.zip", "previous.zip")
REQUIRED = {"Saved/" + SETTINGS, "Saved/Config/Windows/GameUserSettings.ini"}
EXTRA = [MOD + name + "/camera_distance.txt" + suffix
         for name in ("KrinikOblivionCamera", "KrinikOblivionTweaks")
         for suffix in ("", ".prev", ".new")]
EXTRA += [MOD + "KrinikOblivionGraphics/levels.txt" + suffix for suffix in ("", ".new")]
EXTRA += [WIN + "OblivionPerfFixCustom.ini", WIN + "MSPR/config/mspr.quickbar.ini",
          WIN + "MSPR/config/mspr.resourcehud.ini"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def plain(path, directory=False):
    st = path.lstat()
    require(not getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            and path.resolve(strict=True) == path, "redirected path")
    require(stat.S_ISDIR(st.st_mode) if directory else stat.S_ISREG(st.st_mode), "unexpected file type")
    return st


def safe_key(key):
    parts = PurePosixPath(key).parts
    return (len(parts) > 1 and (key == "Saved/" + SETTINGS or key.startswith("Saved/Config/Windows/")
            or key.startswith("Game/" + WIN)) and "/".join(parts) == key and
            not any(x in (".", "..") or x.endswith((" ", ".")) or ":" in x or "\\" in x for x in parts))


def tree(root):
    plain(root, True)
    for path in root.iterdir():
        if path.is_dir():
            yield from tree(path)
        else:
            plain(path)
            yield path


def snapshot(saved, game):
    """Include nested MSPR settings and classify package-owned files for recovery."""
    plain(saved, True)
    plain(game, True)
    receipt = game / ".komp/installation.json"
    plain(receipt)
    data = json.loads(receipt.read_bytes().decode("utf-8-sig"))
    recipe = data["recipeId"]
    require(re.fullmatch("[0-9a-f]{64}", recipe), "unknown recipe")
    owned = {("Game/" + row["path"].replace("\\", "/")).casefold() for row in data["files"]}
    paths = {"Saved/" + SETTINGS: saved / SETTINGS}
    for path in tree(saved / "Config/Windows"):
        paths["Saved/" + path.relative_to(saved).as_posix()] = path
    paths.update({"Game/" + name: game / name for name in EXTRA})
    config = game / (WIN + "MSPR/config")
    if os.path.lexists(config):
        for path in tree(config):
            paths["Game/" + path.relative_to(game).as_posix()] = path
    require(len({k.casefold() for k in paths}) == len(paths), "ambiguous names")
    entries, contents = {}, {}
    for key, path in sorted(paths.items()):
        require(safe_key(key), "unsafe name")
        if not os.path.lexists(path):
            entries[key] = None
            continue
        plain(path)
        contents[key] = path.read_bytes()
        entries[key] = digest(contents[key])
    require(all(contents.get(k) for k in REQUIRED), "missing required settings")
    return dict(schema=1, recipe=recipe, files=entries,
                owned=sorted(k for k in entries if k.casefold() in owned)), contents


def unpack(path):
    require(plain(path).st_nlink == 1, "archive is not independent")
    with zipfile.ZipFile(path) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        entries = manifest["files"]
        require(manifest["schema"] == 1 and isinstance(manifest["created_ns"], int)
                and re.fullmatch("[0-9a-f]{64}", manifest["recipe"])
                and all(safe_key(k) for k in entries) and set(manifest["owned"]) <= entries.keys()
                and len({k.casefold() for k in entries}) == len(entries), "invalid manifest")
        names = {k for k, v in entries.items() if v is not None}
        require(REQUIRED <= names and sorted(archive.namelist()) == sorted(names | {"manifest.json"}),
                "unexpected archive inventory")
        files = {k: archive.read(k) for k in names}
        require(all(digest(raw) == entries[k] for k, raw in files.items()), "bad backup digest")
    return manifest, files


def publish(dest, state, guard):
    """Read back staging and recheck ownership before a single atomic promotion."""
    meta, files = state
    manifest = dict(meta, created_ns=time.time_ns())
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as handle:
        temp = Path(handle.name)
    try:
        with temp.open("wb") as stream:
            with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("manifest.json", json.dumps(manifest, sort_keys=True))
                for name, body in files.items():
                    archive.writestr(name, body)
            stream.flush()
            os.fsync(stream.fileno())
        require(unpack(temp) == (manifest, files), "staged archive differs")
        guard()
        if os.path.lexists(dest):
            unpack(dest)
        os.replace(temp, dest)
        require(unpack(dest) == (manifest, files), "published archive differs")
    finally:
        temp.unlink(missing_ok=True)


def values(path):
    meta, files = unpack(path)
    meta.pop("created_ns")
    return meta, files


def retain(store, read, guard, capture):
    guard()
    state = read()
    if capture:
        store.mkdir(parents=True, exist_ok=True)
    plain(store, True)
    current, previous = (store / s for s in SLOTS)
    def unchanged():
        guard()
        require(state == read(), "source changed during backup")
    if capture:
        if os.path.lexists(current):
            prior = values(current)
            if not os.path.lexists(previous) or prior != state:
                publish(previous, prior, unchanged)
        if not os.path.lexists(current) or values(current) != state:
            publish(current, state, unchanged)
        if not os.path.lexists(previous):
            publish(previous, state, unchanged)
    require(values(current) == state, "current settings differ from backup")
    values(previous)
    require(not current.samefile(previous), "one file in two slots")
    unchanged()
    return len(state[1]), len(state[0]["files"]) - len(state[1])


def stage(source, dest):
    meta, files = unpack(source)
    dest.mkdir(exist_ok=False)
    for name, raw in files.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(raw)
        require(digest(path.read_bytes()) == meta["files"][name], "restored bytes differ")
    (dest / "manifest.json").write_text(json.dumps(meta, sort_keys=True), "utf8")
    return len(files)


def idle(who):
    status = subprocess.run(["node", str(ROOT.parent / "_tools/machine-lock.mjs"), "status"],
                            capture_output=True, timeout=10)
    require(status.returncode == 3 and status.stdout.startswith(("BUSY " + who + " ").encode()),
            "wrong machine lease")
    bench = ROOT / ".work/komp_research/quest_actions/run"
    require(not any(os.path.lexists(p) for p in (bench / "game.lock", bench / "save-guard/pending.json"))
            and not list((GAME / ".komp").glob("*pending*")), "outstanding game recovery")
    output = subprocess.check_output(["tasklist", "/FO", "CSV", "/NH"], timeout=20)
    rows = list(csv.reader(output.decode("oem").splitlines(), strict=True))
    require(rows and all(len(r) == 5 and r[1].isdigit() and not r[0].lower().startswith(
        ("oblivion", "obse64_loader", "krinikoblivionlauncher", "crashreportclient")) for r in rows),
        "game, launcher, reporter or unknown process state")
    return status.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("capture", "verify", "stage"))
    parser.add_argument("--who")
    parser.add_argument("--slot", choices=SLOTS, default=SLOTS[0])
    args = parser.parse_args()
    if args.action == "stage":
        target = STORE / ("restore_" + str(time.time_ns()))
        print("staged", stage(STORE / args.slot, target), target.name)
        return
    require(args.who and re.fullmatch(r"kumm[-a-z0-9_]*", args.who), "lease owner required")
    lease = idle(args.who)
    def guard():
        require(idle(args.who) == lease, "lease changed")
    result = retain(STORE, lambda: snapshot(SAVED, GAME), guard, args.action == "capture")
    print(args.action, "verified two archives, files", result[0], "absences", result[1])


if __name__ == "__main__":
    main()
