"""Put KrinikOblivionCombat and its probe into the installed game for one run, and take them out again.

stand.py build <SDK include folder> <module source folder> <out> [build number]     compiles both DLLs
stand.py install <out>        copies them into MSPR/mods, refuses when anything of that name is there
stand.py control <out>        the same without the module: the probe alone watches the game's own arrows
stand.py remove <out>         removes exactly the files it installed, checks their hashes first
stand.py off | on             control without a restart: the game's own numbers, or the module's
The game has to be closed for install and remove. Nothing is registered in the receipt, so a forgotten file is a foreign file.
"""
import datetime as dt
import hashlib
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
MODS = WIN / "MSPR/mods"
SWITCH = MODS / "CombatProbe_off"
# The probe has to load first: Mainspring loads by name.
NAMES = ("CombatProbe.dll", "KrinikOblivionCombat.dll")


def closed():
    running = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True,
                             text=True, encoding="cp866").stdout
    if "Shipping.exe" in running:
        raise SystemExit("the game is running")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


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


def main(argv):
    if len(argv) in (5, 6) and argv[1] == "build":
        build(*map(Path, argv[2:5]), *map(int, argv[5:]))
    elif len(argv) == 3 and argv[1] in ("install", "control"):
        closed()
        names = NAMES if argv[1] == "install" else NAMES[:1]
        taken = [n for n in NAMES if (MODS / n).exists()]
        if taken or SWITCH.exists():
            raise SystemExit(f"already there: {taken or SWITCH.name}")
        for n in names:
            shutil.copy(Path(argv[2]) / n, MODS / n)
        print("installed", *names)
    elif len(argv) == 3 and argv[1] == "remove":
        closed()
        present = [n for n in NAMES if (MODS / n).exists()]
        foreign = [n for n in present if digest(MODS / n) != digest(Path(argv[2]) / n)]
        if foreign:
            raise SystemExit(f"not my files: {foreign}")
        for n in present:
            (MODS / n).unlink()
        SWITCH.unlink(missing_ok=True)
        print("removed", *present)
    elif argv[1:] == ["off"]:
        SWITCH.write_bytes(b"")
    elif argv[1:] == ["on"]:
        SWITCH.unlink(missing_ok=True)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
