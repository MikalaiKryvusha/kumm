"""Put KrinikOblivionCombat, KrinikOblivionStealth and their probe into the installed game for one run, and give the game back as it was.

stand.py build <SDK include folder> <mods folder of the public tree> <out> <Combat's build> <Stealth's build>     compiles all three DLLs
stand.py install <out>        the probe, and each module the installed pack lacks. The pack's own module stays when it is the same file
stand.py newer <out>          the same, another build in the pack gives way to the one of <out> and waits in <out>/aside until `remove`
stand.py combat <out>         only Combat runs, Stealth waits aside · stand.py stealth <out>   the other way round
stand.py control <out>        no module runs, the probe alone watches the game's own numbers
stand.py remove <out>         takes out what a command above put in and brings the pack's modules back, every hash checked
stand.py off | on             control without a restart: the game's own numbers, or the modules'
The game has to be closed for all but the last. <out>/installed.json tells what this stand did, so a run that broke off is cleaned by the
same `remove`. Nothing is registered in the receipt of the pack.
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
PROBE, COMBAT, STEALTH = "CombatProbe.dll", "KrinikOblivionCombat.dll", "KrinikOblivionStealth.dll"
MODULES = (COMBAT, STEALTH)
SWITCH = "CombatProbe_off"
# command: the modules that run, and whether they may take the place of another build
WAYS = {"install": (MODULES, False), "newer": (MODULES, True), "combat": ((COMBAT,), True), "stealth": ((STEALTH,), True), "control": ((), False)}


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


def made(out, name):
    """Where the build of a file lies: a module has its own folder, because each has a version.json."""
    return out / name if name == PROBE else out / Path(name).stem / name


def build(sdk, mods, out, *numbers):
    stamp = dt.datetime.now().astimezone().replace(microsecond=0)
    for name, number in zip(MODULES, numbers, strict=True):
        runpy.run_path(str(mods / Path(name).stem / "build.py"))["build"](sdk, made(out, name).parent, number, stamp)
    vswhere = Path("C:/Program Files (x86)/Microsoft Visual Studio/Installer/vswhere.exe")
    vs = subprocess.check_output([vswhere, "-latest", "-products", "*", "-requires",
        "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-property", "installationPath"], text=True).strip()
    with tempfile.TemporaryDirectory(dir=out) as d:
        work = Path(d)
        shutil.copy(HERE / "probe.cpp", work)
        shutil.copy(mods / "KrinikOblivionStealth/rules.hpp", work)
        (work / "c.cmd").write_text(f'@call "{vs}\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul 2>nul || exit /b 1\n'
            f'cl /nologo /std:c++20 /utf-8 /EHsc /O2 /MT /LD /W4 /WX /external:I"{sdk.resolve()}" /external:W0 '
            '/Fe:CombatProbe.dll probe.cpp /link /Brepro\n', "ascii")
        done = subprocess.run(["cmd.exe", "/d", "/c", r".\c.cmd"], cwd=work, capture_output=True)
        if done.returncode:
            raise SystemExit(done.stdout.decode("cp866", "replace"))
        shutil.copy(work / PROBE, out)
    print("probe", digest(out / PROBE)[:12])


def install(out, mods, wanted=MODULES, newer=False):
    note, aside = out / "installed.json", out / "aside"
    if note.exists() or aside.exists() and any(aside.iterdir()):
        raise SystemExit(f"an earlier run is not cleaned up, use remove: {note}")
    if (mods / PROBE).exists() or (mods / SWITCH).exists():
        raise SystemExit("already there: the probe or its switch")
    packs = {m: digest(mods / m) for m in MODULES if (mods / m).exists()}
    own = {m: digest(made(out, m)) for m in (PROBE, *wanted)}
    other = [m for m in wanted if m in packs and packs[m] != own[m]]
    if other and not newer:
        raise SystemExit(f"the pack holds another module: {[(m, packs[m][:12], own[m][:12]) for m in other]}")
    put = {m: h for m, h in own.items() if packs.get(m) != h}
    away = {m: h for m, h in packs.items() if own.get(m) != h}
    # The note comes first: whatever breaks after it is found and undone by remove.
    note.write_text(json.dumps({"mods": mods.as_posix(), "put": put, "aside": away}, indent=1))
    for m in away:
        copied(mods / m, aside / m)
        (mods / m).unlink()
    for m in put:
        copied(made(out, m), mods / m)
    print("installed", *put, "· waits aside:", *(away or ["nothing"]), "· the pack's own runs:", *([m for m in wanted if m not in put] or ["none"]))


def remove(out, mods):
    note, aside = out / "installed.json", out / "aside"
    if not note.exists():
        raise SystemExit(f"nothing of this stand is installed: no {note}")
    done = json.loads(note.read_text())
    if Path(done["mods"]) != mods:
        raise SystemExit(f"installed into another folder: {done['mods']}")
    # A file is ours, or the pack's own that never left or came back already. Anything else came from somebody in between.
    foreign = [m for m, h in done["put"].items() if (mods / m).exists() and digest(mods / m) not in (h, done["aside"].get(m))]
    foreign += [m for m, h in done["aside"].items() if m not in done["put"] and (mods / m).exists() and digest(mods / m) != h]
    if foreign:
        raise SystemExit(f"not my files: {foreign}")
    for m, h in done["put"].items():
        if (mods / m).exists() and digest(mods / m) == h:
            (mods / m).unlink()
    for m, h in done["aside"].items():
        if not (mods / m).exists():
            copied(aside / m, mods / m)
        if digest(mods / m) != h:
            raise SystemExit(f"the pack's {m} is not the one that was there: {h[:12]}")
    for m in done["aside"]:
        (aside / m).unlink(missing_ok=True)
    (mods / SWITCH).unlink(missing_ok=True)
    note.unlink()
    print("removed", *done["put"], "· back in place:", *([f"{m} {h[:12]}" for m, h in done["aside"].items()] or ["nothing was away"]))


def main(argv):
    if len(argv) == 7 and argv[1] == "build":
        build(Path(argv[2]), Path(argv[3]), Path(argv[4]), int(argv[5]), int(argv[6]))
    elif len(argv) == 3 and argv[1] in WAYS:
        closed()
        install(Path(argv[2]), MODS, *WAYS[argv[1]])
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
