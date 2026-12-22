"""Put the marks of the first-person models into the installed game for one run, and take them out to the byte.

  stand.py check                    the installation is complete: receipt, catalogue and every file agree
  stand.py install <Scripts> <DLL>  Scripts of KrinikOblivionTweaks from the branch, KrinikOblivionSSRFix.dll or `none`
  stand.py remove                   everything back, checked against the copy that install made
  stand.py keep <folder>            moves what the plugin has written (log, frame dumps) into the folder

The launcher keeps "Play" only while file, receipt and catalogue agree, so the two changed scripts enter all three, the
way .work/cham261/install.py did it. The new script and the DLL stay outside of the receipt. The game and the launcher have
to be closed. The copy lies in .work/ssr_marks/before and survives a crash of this script. [NOT-TESTED]
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
PACK = GAME / "Krinik_Oblivion_Mod_Pack_0_4_2"
CATALOG, RECEIPT = PACK / "catalog.json", GAME / ".komp/installation.json"
RECIPE, FILES = "7c3aec8f4fc7", 681
WIN = GAME / "OblivionRemastered/Binaries/Win64"
SCRIPTS = WIN / "ue4ss/Mods/KrinikOblivionTweaks/Scripts"
PLUGIN = WIN / "OBSE/Plugins/KrinikOblivionSSRFix.dll"
CHANGED, NEW = ("KrinikPlayerMeshes.lua", "KrinikStatus.lua"), "KrinikFirstPersonMarks.lua"
BEFORE = ROOT / ".work/ssr_marks/before"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def closed():
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV"], capture_output=True).stdout
    if b"OblivionRemastered-Win64" in out or b"KrinikOblivionLauncher" in out:
        raise SystemExit("the game or the launcher is running")


def put(path, data, time=None):
    fresh = path.with_name(path.name + ".marks-tmp")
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
        same = info.st_size == row["bytes"] and 621355968000000000 + info.st_mtime_ns // 100 == row["writeTime"]
        # Size and time are what the launcher asks. The body is read where they differ and for every script.
        if not same or path.suffix in (".lua", ".json", ".txt", ".ini"):
            assert sha(path.read_bytes()) == row["sha256"], "changed: " + row["path"]
    print("installation", receipt["version"], receipt["recipeId"][:12], len(receipt["files"]), "files agree", flush=True)
    return catalog, receipt


def install(source, dll):
    closed()
    if BEFORE.exists():
        raise SystemExit(f"{BEFORE} exists, run remove first")
    if (SCRIPTS / NEW).exists() or PLUGIN.exists():
        raise SystemExit("already there: the new script or the plugin")
    catalog, receipt = check(RECIPE)
    source = Path(source)
    targets = {SCRIPTS / n: (source / n).read_bytes() for n in CHANGED}
    BEFORE.mkdir(parents=True)
    kept = {}
    for n, path in enumerate([*targets, CATALOG, RECEIPT]):
        (BEFORE / str(n)).write_bytes(path.read_bytes())
        kept[str(n)] = dict(path=str(path), time=path.stat().st_mtime_ns, sha256=sha(path.read_bytes()))
    payloads = [f"payload/{sha(body)}" for body in targets.values() if not (PACK / "payload" / sha(body)).exists()]
    added = [str(SCRIPTS / NEW)] + ([str(PLUGIN)] if dll != "none" else []) + [str(PACK / p) for p in payloads]
    (BEFORE / "list.json").write_text(json.dumps(dict(kept=kept, added=added), indent=1), "utf8")
    try:
        for path, body in targets.items():
            digest = sha(body)
            put(PACK / "payload" / digest, body)
            put(path, body)
            name = path.relative_to(GAME).as_posix()
            catalog["artifacts"]["full/" + name].update(sha256=digest, size=len(body), source="payload/" + digest)
            row, = (r for r in receipt["files"] if r["path"] == name)
            row.update(sha256=digest, bytes=len(body), writeTime=621355968000000000 + path.stat().st_mtime_ns // 100)
        encoded = json.dumps(catalog, ensure_ascii=False, indent=1).encode()
        receipt["recipeId"] = sha(encoded)
        put(CATALOG, encoded)
        put(RECEIPT, json.dumps(receipt, ensure_ascii=False, separators=(",", ":")).encode())
        put(SCRIPTS / NEW, (source / NEW).read_bytes())
        if dll != "none":
            put(PLUGIN, Path(dll).read_bytes())
        check()
    except BaseException:
        remove()
        raise
    print("installed", *CHANGED, NEW, "plugin", dll if dll == "none" else sha(PLUGIN.read_bytes())[:12], flush=True)


def remove():
    closed()
    notes = json.loads((BEFORE / "list.json").read_text("utf8"))
    for n, row in notes["kept"].items():
        body = (BEFORE / n).read_bytes()
        assert sha(body) == row["sha256"], "the copy is damaged: " + row["path"]
        put(Path(row["path"]), body, row["time"])
    for name in notes["added"]:
        Path(name).unlink(missing_ok=True)
    left = [p.name for p in PLUGIN.parent.glob("KrinikOblivionSSRFix*")]
    assert not left, f"run keep first, the plugin has written {left}"
    check(RECIPE)
    for p in BEFORE.iterdir():
        p.unlink()
    BEFORE.rmdir()
    print("removed", flush=True)


def keep(folder):
    closed()
    for p in PLUGIN.parent.glob("KrinikOblivionSSRFix*"):
        if p != PLUGIN:
            shutil.move(str(p), str(Path(folder) / p.name))
            print("kept", p.name, flush=True)


if __name__ == "__main__":
    known = dict(check=(check, 0), install=(install, 2), remove=(remove, 0), keep=(keep, 1))
    name, rest = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if name not in known or len(rest) != known[name][1]:
        raise SystemExit(__doc__)
    known[name][0](*rest)
