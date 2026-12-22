"""Put KrinikOblivionHideUI into the installed game in place of HideUI for a trial, and take it out again. Bug 263.

  stand.py install <folder with Scripts/main.lua>     HideUI stops loading, the new mod loads
  stand.py remove                                     every file as before, the hashes are compared

The copies of the touched files lie in .work/hideui/stand. The game must be closed. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp_hideui263.md]
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
KEEP = ROOT / ".work/hideui/stand"
MODS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods")
NEW = MODS / "KrinikOblivionHideUI"
TOUCHED = ("mods.txt", "HideUI/enabled.txt")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def install(source):
    assert not NEW.exists() and not KEEP.exists(), "a trial is installed already"
    text = (MODS / "mods.txt").read_bytes()
    assert text.count(b"HideUI : 1") == 1, "unexpected mods.txt"
    KEEP.mkdir(parents=True)
    for name in TOUCHED:
        (KEEP / name.replace("/", "_")).write_bytes((MODS / name).read_bytes())
    (KEEP / "hashes.json").write_text(json.dumps({name: sha(MODS / name) for name in TOUCHED}))
    (NEW / "Scripts").mkdir(parents=True)
    shutil.copyfile(source / "Scripts/main.lua", NEW / "Scripts/main.lua")
    (MODS / "mods.txt").write_bytes(text.replace(b"HideUI : 1", b"KrinikOblivionHideUI : 1"))
    (MODS / "HideUI/enabled.txt").unlink()
    print("installed", sha(NEW / "Scripts/main.lua")[:12])


def remove():
    hashes = json.loads((KEEP / "hashes.json").read_text())
    for name, value in hashes.items():
        (MODS / name).write_bytes((KEEP / name.replace("/", "_")).read_bytes())
        assert sha(MODS / name) == value, name
    (NEW / "Scripts/main.lua").unlink()
    (NEW / "Scripts").rmdir()
    NEW.rmdir()
    for path in KEEP.iterdir():
        path.unlink()
    KEEP.rmdir()
    print("restored", len(hashes), "files")


if __name__ == "__main__":
    running = subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout
    assert "OblivionRemastered-Win64" not in running, "close the game first"
    if sys.argv[1] == "install":
        install(Path(sys.argv[2]))
    elif sys.argv[1] == "remove":
        remove()
    else:
        sys.exit(__doc__)
