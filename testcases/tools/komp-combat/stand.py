"""Put KrinikOblivionCombat and its probe into the installed game for one run, and give the game back as it was.

stand.py build <SDK include folder> <module source folder> <out> [build number]     compiles both DLLs
stand.py install <out>        the probe, and the module when the installed pack has none. The pack's own module stays when it is the same file
stand.py control <out>        the probe alone watches the game's own arrows: the pack's module waits in <out>/aside until `remove`
stand.py remove <out>         takes out what `install` or `control` put in and brings the pack's module back, every hash checked
stand.py off | on             control without a restart: the game's own numbers, or the module's
The game has to be closed for install, control and remove. <out>/installed.json tells what this stand did, so a run that broke off is
cleaned by the same `remove`. Nothing is registered in the receipt of the pack.
"""
import datetime as dt
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
MODS = WIN / "MSPR/mods"
# The probe has to load first: Mainspring loads by name.
PROBE, MODULE = "CombatProbe.dll", "KrinikOblivionCombat.dll"
SWITCH = "CombatProbe_off"


def closed():
    running = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True,
                             text=True, encoding="cp866").stdout
    if "Shipping.exe" in running:
        raise SystemExit("the game is running")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copied(source, target):
    """A copy that is proven before anybody deletes the original."""
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    if digest(source) != digest(target):
        raise SystemExit(f"the copy differs: {target}")


def build(sdk, source, out, number=1):
    out.mkdir(parents=True, exist_ok=True)
    runpy.run_path(str(source / "build.py"))["build"](sdk, out, number, dt.datetime.now().astimezone())
    vswhere = Path("C:/Program Files (x86)/Microsoft Visual Studio/Installer/vswhere.exe")
    vs = subprocess.check_output([vswhere, "-latest", "-products", "*", "-requires",
        "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-property", "installationPath"], text=True).strip()
    with tempfile.TemporaryDirectory(dir=out) as d:
        work = Path(d)
        shutil.copy(HERE / "probe.cpp", work)
        shutil.copy(source / "rules.hpp", work)
        (work / "c.cmd").write_text(f'@call "{vs}\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul 2>nul || exit /b 1\n'
            f'cl /nologo /std:c++20 /utf-8 /EHsc /O2 /MT /LD /W4 /WX /external:I"{sdk.resolve()}" /external:W0 '
            '/Fe:CombatProbe.dll probe.cpp /link /Brepro\n', "ascii")
        done = subprocess.run(["cmd.exe", "/d", "/c", r".\c.cmd"], cwd=work, capture_output=True)
        if done.returncode:
            raise SystemExit(done.stdout.decode("cp866", "replace"))
        shutil.copy(work / "CombatProbe.dll", out)
    print("probe", digest(out / "CombatProbe.dll")[:12])


def install(out, mods, module=True):
    note, aside = out / "installed.json", out / "aside" / MODULE
    if note.exists() or aside.exists():
        raise SystemExit(f"an earlier run is not cleaned up, use remove: {note}")
    if (mods / PROBE).exists() or (mods / SWITCH).exists():
        raise SystemExit("already there: the probe or its switch")
    packs = digest(mods / MODULE) if (mods / MODULE).exists() else None
    if module and packs and packs != digest(out / MODULE):
        raise SystemExit(f"the pack holds another module: {packs[:12]}, the stand has {digest(out / MODULE)[:12]}")
    put = [PROBE] + ([MODULE] if module and not packs else [])
    away = packs if packs and not module else None
    # The note comes first: whatever breaks after it is found and undone by remove.
    note.write_text(json.dumps({"mods": mods.as_posix(), "put": {n: digest(out / n) for n in put}, "aside": away}, indent=1))
    if away:
        copied(mods / MODULE, aside)
        (mods / MODULE).unlink()
    for n in put:
        copied(out / n, mods / n)
    print("installed", *put, "· the pack's module", "waits aside" if away else "stays" if packs else "is not there")


def remove(out, mods):
    note, aside = out / "installed.json", out / "aside" / MODULE
    if not note.exists():
        raise SystemExit(f"nothing of this stand is installed: no {note}")
    done = json.loads(note.read_text())
    if Path(done["mods"]) != mods:
        raise SystemExit(f"installed into another folder: {done['mods']}")
    foreign = [n for n, h in done["put"].items() if (mods / n).exists() and digest(mods / n) != h]
    if foreign:
        raise SystemExit(f"not my files: {foreign}")
    for n in done["put"]:
        (mods / n).unlink(missing_ok=True)
    if done["aside"]:
        if not (mods / MODULE).exists():
            copied(aside, mods / MODULE)
        if digest(mods / MODULE) != done["aside"]:
            raise SystemExit(f"the pack's module is not the one that was there: {done['aside'][:12]}")
        aside.unlink(missing_ok=True)
    (mods / SWITCH).unlink(missing_ok=True)
    note.unlink()
    print("removed", *done["put"], "· the pack's module", "is back, " + done["aside"][:12] if done["aside"] else "was not touched")


def main(argv):
    if len(argv) in (5, 6) and argv[1] == "build":
        build(*map(Path, argv[2:5]), *map(int, argv[5:]))
    elif len(argv) == 3 and argv[1] in ("install", "control"):
        closed()
        install(Path(argv[2]), MODS, argv[1] == "install")
    elif len(argv) == 3 and argv[1] == "remove":
        closed()
        remove(Path(argv[2]), MODS)
    elif argv[1:] == ["off"]:
        (MODS / SWITCH).write_bytes(b"")
    elif argv[1:] == ["on"]:
        (MODS / SWITCH).unlink(missing_ok=True)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
