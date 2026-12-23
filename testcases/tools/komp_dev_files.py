"""Put development files over the installed pack for one run and take them out to the byte and time. Import it, or:

  komp_dev_files.py check          receipt, catalogue and every installed file agree
  komp_dev_files.py remove <name>  finish the return of a run whose script died

  install(name, changed, added)    {path in the game: bytes} for files of the receipt and for new files
  remove(name)                     everything back, compared with the copy that install made
  keep(pattern, folder)            moves what a plugin has written beside itself into the run folder

The launcher keeps "Play" only while file, receipt and catalogue agree, so changed files enter all three. New files stay
outside of the receipt. The game and the launcher have to be closed. The copy lies in .work/dev_files/<name>.
Used by komp-marks and komp-camera, proven by komp-marks/test_stand.py. [NOT-TESTED on the real installation]
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
WIN = GAME / "OblivionRemastered/Binaries/Win64"
TWEAKS = WIN / "ue4ss/Mods/KrinikOblivionTweaks/Scripts"
PLUGINS = WIN / "OBSE/Plugins"
PACK = GAME / "Krinik_Oblivion_Mod_Pack_0_4_2"
CATALOG, RECEIPT = PACK / "catalog.json", GAME / ".komp/installation.json"
RECIPE, FILES = "7c3aec8f4fc7", 681
COPIES = Path(__file__).resolve().parents[2] / ".work/dev_files"
TICKS = 621355968000000000  # .NET ticks at 1970-01-01 UTC


def sha(data):
    return hashlib.sha256(data).hexdigest()


def closed():
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV"], capture_output=True).stdout
    if b"OblivionRemastered-Win64" in out or b"KrinikOblivionLauncher" in out:
        raise SystemExit("the game or the launcher is running")


def put(path, data, time=None):
    fresh = path.with_name(path.name + ".dev-tmp")
    fresh.write_bytes(data)
    if time:
        os.utime(fresh, ns=(time, time))
    os.replace(fresh, path)


def check(recipe=None):
    catalog, receipt = json.loads(CATALOG.read_bytes()), json.loads(RECEIPT.read_bytes())
    assert sha(CATALOG.read_bytes()) == receipt["recipeId"], "receipt and catalogue disagree"
    assert recipe is None or receipt["recipeId"].startswith(recipe), "installed is " + receipt["recipeId"][:12]
    assert len(receipt["files"]) == FILES, len(receipt["files"])
    for row in receipt["files"]:
        path = GAME / row["path"]
        info = path.stat()
        same = info.st_size == row["bytes"] and TICKS + info.st_mtime_ns // 100 == row["writeTime"]
        # Size and time are what the launcher asks. The body is read where they differ and for every script.
        if not same or path.suffix in (".lua", ".json", ".txt", ".ini"):
            assert sha(path.read_bytes()) == row["sha256"], "changed: " + row["path"]
    print("installation", receipt["version"], receipt["recipeId"][:12], len(receipt["files"]), "files agree", flush=True)
    return catalog, receipt


def install(name, changed, added):
    closed()
    copy = COPIES / name
    others = [p.name for p in COPIES.iterdir()] if COPIES.exists() else []
    if others:
        raise SystemExit(f"the files of {others} are still in the game, run remove first")
    there = [p.name for p in added if p.exists()]
    if there:
        raise SystemExit(f"already there: {there}")
    catalog, receipt = check(RECIPE)
    rows = {r["path"]: r for r in receipt["files"]}
    names = {path: path.relative_to(GAME).as_posix() for path in changed}
    foreign = [n for n in names.values() if n not in rows]
    if foreign:
        raise SystemExit(f"not files of the pack: {foreign}")
    copy.mkdir(parents=True)
    kept = {}
    for n, path in enumerate([*changed, CATALOG, RECEIPT]):
        body = path.read_bytes()
        (copy / str(n)).write_bytes(body)
        kept[str(n)] = dict(path=str(path), time=path.stat().st_mtime_ns, sha256=sha(body))
    payloads = [PACK / "payload" / sha(body) for body in changed.values()]
    fresh = [str(p) for p in [*added, *(p for p in payloads if not p.exists())]]
    (copy / "list.json").write_text(json.dumps(dict(kept=kept, added=fresh), indent=1), "utf8")
    try:
        for path, body in changed.items():
            digest = sha(body)
            put(PACK / "payload" / digest, body)
            put(path, body)
            # The settings tables differ between the languages and have a key of their own.
            key = next(k for k in ("full/" + names[path], f"full-{receipt['language']}/{names[path]}") if k in catalog["artifacts"])
            catalog["artifacts"][key].update(sha256=digest, size=len(body), source="payload/" + digest)
            rows[names[path]].update(sha256=digest, bytes=len(body), writeTime=TICKS + path.stat().st_mtime_ns // 100)
        encoded = json.dumps(catalog, ensure_ascii=False, indent=1).encode()
        receipt["recipeId"] = sha(encoded)
        put(CATALOG, encoded)
        put(RECEIPT, json.dumps(receipt, ensure_ascii=False, separators=(",", ":")).encode())
        for path, body in added.items():
            put(path, body)
        check()
    except BaseException:
        remove(name)
        raise
    for path, body in [*changed.items(), *added.items()]:
        print("installed", path.name, sha(body)[:12], flush=True)


def remove(name):
    closed()
    copy = COPIES / name
    notes = json.loads((copy / "list.json").read_text("utf8"))
    for n, row in notes["kept"].items():
        body = (copy / n).read_bytes()
        assert sha(body) == row["sha256"], "the copy is damaged: " + row["path"]
        put(Path(row["path"]), body, row["time"])
    for path in notes["added"]:
        Path(path).unlink(missing_ok=True)
    check(RECIPE)
    for p in copy.iterdir():
        p.unlink()
    copy.rmdir()
    print("removed", name, flush=True)


def keep(pattern, folder):
    closed()
    for p in PLUGINS.glob(pattern):
        shutil.move(str(p), str(Path(folder) / p.name))
        print("kept", p.name, flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        check()
    elif len(sys.argv) == 3 and sys.argv[1] == "remove":
        remove(sys.argv[2])
    else:
        raise SystemExit(__doc__)
