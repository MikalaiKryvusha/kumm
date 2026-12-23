"""Bug 280 in the running game: KrinikOblivionRussianNames build 5 in Russian and in English. [TESTED: 2026-12-23 · f2, both languages · testcases/reports/2026-12-23_komp_font280.md]

  python -B -X utf8 testcases/tools/komp_hidden.py .work/font280/<run>.out python -B -X utf8 testcases/tools/komp_font280_run.py go <run> <folder made by names.py>

One command, two starts, about seven minutes. It takes the lock kumm-names itself, puts the library and the script of the language in place of the installed
ones, plays, puts the old files back, compares their check sums and gives the lock back.
  F1  UE4SS.log says «ready» for both repairs
  F2  the 21 bytes stand in the memory of the running game, read from outside. The places of the save repair and of OblivionPerfFix are not touched by it
  F3  Russian: Continue with the hero «Криник», 32 s in the world, then a second load from the load menu
  F4  English: the same hero with English settings, the script without the alphabet, Continue, 32 s in the world
Menus are not opened: on a hidden desktop no key reaches the game. Run f1 asked for the inventory all the same and the remote was blocked by it, 23 December 23:09. A load builds the text of all of them, that is how both crashes came.
A failure leaves the game open when it is in a step of the stand: look, then `komp_font280_run.py back <run>` after the game has been closed.
The steps are those of the names run of 23 December, .work/names044/step.py, with its saves over_ru and over_fen.
"""
import ctypes as ct
import ctypes.wintypes as wt
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import time

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parents[1]
STAND, OUT, WHO = ROOT / ".work/names044", ROOT / ".work/font280", "kumm-names"
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
MOD = WIN / "ue4ss/Mods/KrinikOblivionRussianNames"
FILES = {"main.lua": MOD / "Scripts/main.lua", "library": MOD / "Scripts/KrinikOblivionRussianNames.dll", "version.json": MOD / "version.json"}
BRANCH = ROOT / ".work/ft_font_crash"
PLACES = (0x68dd7cd, 0x68deb3d, 0x68df54a, 0x68dff88, 0x68e0068, 0x68e0355, 0x68e1659, 0x68e1710, 0x68e17c9, 0x68e1885, 0x68e1aa9, 0x68e1b60, 0x68e1c19,
          0x68e1cd5, 0x68e1d6d, 0x68e2573, 0x68e3bc5, 0x68e3d00, 0x68e3e98, 0x68e44bb, 0x68e4704)


def say(*words):
    print(time.strftime("%H:%M:%S"), *words, flush=True)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lock(*args):
    done = subprocess.run(["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs", *args], capture_output=True, text=True, encoding="utf8")
    if done.returncode:
        raise SystemExit("lock: " + (done.stdout + done.stderr).strip())


def step(run, *args):
    done = subprocess.run([sys.executable, "-B", "-u", "-X", "utf8", str(STAND / "step.py"), run, *args], capture_output=True, text=True, encoding="utf8", errors="replace")
    say(run, *args[:2], "|", " ".join((done.stdout + done.stderr[-600:]).split())[-420:])
    if done.returncode:
        raise SystemExit(f"{run} {args[0]} failed, the game may be open")


def memory(run):
    """The third byte of every place in the running game."""
    pid = int((STAND / "runs" / run / "game.txt").read_text().split()[0])
    k32, psapi = ct.WinDLL("kernel32", use_last_error=True), ct.WinDLL("psapi", use_last_error=True)
    k32.OpenProcess.restype = wt.HANDLE
    psapi.EnumProcessModules.argtypes = [wt.HANDLE, ct.c_void_p, wt.DWORD, ct.c_void_p]
    k32.ReadProcessMemory.argtypes = [wt.HANDLE, ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.c_void_p]
    game = k32.OpenProcess(0x410, False, pid)
    modules, need = (wt.HMODULE * 4)(), wt.DWORD()
    if not game or not psapi.EnumProcessModules(game, modules, ct.sizeof(modules), ct.byref(need)):
        raise ct.WinError(ct.get_last_error())
    base, out, one = ct.cast(modules[0], ct.c_void_p).value, [], (ct.c_ubyte * 4)()
    for place in PLACES:
        if not k32.ReadProcessMemory(game, base + place, one, 4, None):
            raise ct.WinError(ct.get_last_error())
        out.append(bytes(one).hex())
    k32.CloseHandle(game)
    return out


def back(run):
    folder = OUT / run / "installed"
    was = json.loads((OUT / run / "installed.json").read_text("utf8"))
    for name, path in FILES.items():
        shutil.copyfile(folder / name, path)
        assert sha(path) == was[name], name
    say("the installed module is back,", len(FILES), "files compared")


def go(run, made):
    names = runpy.run_path(str(BRANCH / "tools/pack050/names.py"))
    versions = runpy.run_path(str(BRANCH / "tools/pack041/mod_versions.py"))
    record = json.loads(versions["LEDGER"].read_bytes())[names["NAME"]]
    assert versions["fingerprint"](BRANCH, names["NAME"]) == record["code"], "the build number is older than the code"
    library = (made / (names["NAME"] + ".dll")).read_bytes()
    lock("take", "--who", WHO, "--what", "bug 280, letters in the old fonts, two starts", "--minutes", "12")
    failed = []
    folder = OUT / run / "installed"
    folder.mkdir(parents=True)
    for name, path in FILES.items():
        shutil.copyfile(path, folder / name)
    (OUT / run / "installed.json").write_text(json.dumps({n: sha(p) for n, p in FILES.items()}), "utf8")

    def case(name, ok, *words):
        say(name, "PASS" if ok else "FAIL", *words)
        if not ok:
            failed.append(name)
    try:
        FILES["library"].write_bytes(library)
        FILES["version.json"].write_text(json.dumps(versions["metadata"](record), indent=2) + "\n", "utf8", newline="\n")
        for language, overlay in (("ru", "over_ru"), ("en", "over_fen")):
            game = f"{run}{language}"
            FILES["main.lua"].write_bytes(names["script"](record, language))
            step(game, "start", str(STAND / overlay))
            log = (WIN / "ue4ss/UE4SS.log").read_text("utf8", "replace")
            lines = [x.split("] ", 1)[-1] for x in log.splitlines() if "KrinikOblivionRussianNames]" in x]
            case(f"F1 {language}", sum(x.endswith(": ready") for x in lines) == 2, lines)
            bytes_now = memory(game)
            case(f"F2 {language}", all(x[2:6] == "0fb6" for x in bytes_now), len(bytes_now), "places", sorted({x[2:6] for x in bytes_now}))
            step(game, "cont", language)
            if language == "ru":
                step(game, "send", "kcscmd", "player.kill")
                time.sleep(6)
                step(game, "row", "autosave 1 - Криник (3B35", "Вы уверены, что хотите загрузить")
            case(f"F{3 if language == 'ru' else 4} {language}", all(x[2:6] == "0fb6" for x in memory(game)), "loaded and stayed, the bytes still stand")
            step(game, "stop")
    finally:
        if subprocess.run(["tasklist", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe", "/NH"], capture_output=True).stdout.count(b"Oblivion"):
            say("THE GAME IS OPEN: look, close it by its process id, then", f"{Path(__file__).name} back {run}, and release the lock {WHO}")
        else:
            back(run)
            lock("release", "--who", WHO)
    say("RESULT", "FAIL " + ", ".join(failed) if failed else "PASS")


if __name__ == "__main__":
    if sys.argv[1:2] == ["go"]:
        go(sys.argv[2], Path(sys.argv[3]).resolve())
    elif sys.argv[1:2] == ["back"]:
        back(sys.argv[2])
    else:
        raise SystemExit(__doc__)
