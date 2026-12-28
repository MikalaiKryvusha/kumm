"""The turn of the seat mods045 on the candidate of 0.4.5, one step after the other: turn.py <step>. The lock kumm-mods045 is held from `take` to `give`. [TESTED: 2026-12-24 · take, install full ru, cases, back · testcases/reports/2026-12-24_komp045_r1.md · load and give NOT-TESTED]

  take                          the lock, a copy of the receipt, the three compass files Nikolai has by hand go out of ~mods, with their digests
  install <full|fixed> <ru|en>  the candidate over what is installed, komp_switch.ps1
  cases <run name> [again]      run.py on a hidden desktop, Full RU, `again` is the second set
  load <run name> <full|fixed> <ru|en>  start, Continue, 32 s in the world, a still, the logs, quit
  back <current-pack> <current-catalogue-sha> <target-catalogue-sha> <current-receipt-sha> <target-receipt-sha>
                                restore with four independently retained SHA-256 values
  give                          the lock, only when `back` has said PASS
"""
import hashlib
import os
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[2]
TOOLS, WORK = KUMM / "testcases/tools", KUMM / ".work/mods045"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
RECEIPT, PAKS = GAME / ".komp/installation.json", GAME / "OblivionRemastered/Content/Paks/~mods"
CANDIDATE, HIS = KUMM / ".work/komp045/c7", KUMM / ".work/own044b/Krinik_Oblivion_Mod_Pack_0_4_4"
KEEP = WORK / "his"
COMPASS = ["0000_KrinikOblivionHUD_P" + end for end in (".pak", ".ucas", ".utoc")]
sys.path.insert(0, str(TOOLS))
from komp_session import LOCK, take_lock  # noqa: E402
WHO = "kumm-mods045"
SAVES = {("full", "ru"): KUMM / ".work/save276/overlay_clean", ("full", "en"): KUMM / ".work/names044/over_fen",
         ("fixed", "ru"): KUMM / ".work/names044/over_ru", ("fixed", "en"): KUMM / ".work/names044/over_en"}


def sha(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()


def recipe():
    return json.loads(RECEIPT.read_text("utf-8-sig"))["recipeId"]


def mine():
    result = subprocess.run([*LOCK, "status"], capture_output=True, text=True, encoding="utf8")
    if result.returncode != 3 or not result.stdout.startswith(f"BUSY {WHO} "):
        raise RuntimeError("The machine lease is not mine")
    if os.path.lexists(RECEIPT.with_name("restore.pending.json")):
        raise RuntimeError("Unresolved restore. Inspect the transaction before another action.")


def hidden(output, *command):
    print("exit", subprocess.run([sys.executable, "-B", "-X", "utf8", str(TOOLS / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", *map(str, command)]).returncode)
    print("\n".join(output.read_text("utf8", "replace").splitlines()[-12:]))


def take():
    if not __debug__ or os.path.lexists(RECEIPT.with_name("restore.pending.json")):
        raise RuntimeError("Cannot start a turn with disabled assertions or an unresolved restore")
    take_lock(WHO, "the candidate of 0.4.5, four editions", 60)
    assert not KEEP.exists(), "an earlier turn has not been brought back"
    KEEP.mkdir(parents=True)
    shutil.copy2(RECEIPT, KEEP / "installation.json")
    for name in COMPASS:
        shutil.copy2(PAKS / name, KEEP / name)
        assert sha(KEEP / name) == sha(PAKS / name)
        (PAKS / name).unlink()
    print("he has", recipe()[:12], "· compass files kept:", [sha(KEEP / n)[:8] for n in COMPASS])


def install(edition, language):
    mine()
    pack = next(p.parent for p in [CANDIDATE / "catalog.json", *CANDIDATE.glob("*/catalog.json")] if p.exists())
    done = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(TOOLS / "komp_switch.ps1"), "-Pack", str(pack), "-Expect", recipe()[:12],
                           "-Edition", edition, "-Lang", language, "-Voice", "SynthVoiceRu" if language == "ru" else "original",
                           "-Launcher", str(GAME / "KrinikOblivionLauncher_0.5.4.exe"), "-Backup", str(WORK / f"back_{edition}_{language}_{time.strftime('%H%M%S')}"), "-Apply"],
                          capture_output=True, text=True, encoding="utf8", errors="replace")
    print("\n".join([x for x in done.stdout.splitlines() if x[:3] not in ("  ~", "  +", "  -")][-8:]), done.stderr[-600:])
    print("exit", done.returncode, "installed", edition, language, recipe()[:12])


def load(name, edition, language):
    mine()
    hidden(WORK / f"{name}.out", HERE / "turn.py", "inside", name, edition, language)


def inside(name, edition, language):
    """On the hidden desktop."""
    sys.path[:0] = [str(TOOLS), str(HERE)]
    import komp_session as session
    import run as cases
    from komp_live import Live
    folder = WORK / "runs" / name
    try:
        session.start(folder, WHO, SAVES[edition, language], language)
        game = Live(folder)
        game.ready()
        game.still("world", 1920)
        cases.libraries(folder)
        session.say("PASS", name, edition, language, "started and loaded")
    finally:
        if folder.exists():
            session.stop(folder)


def back(current_pack, current_catalogue, target_catalogue, current_receipt, target_receipt):
    mine()
    done = subprocess.run([sys.executable, "-B", "-X", "utf8", str(TOOLS / "komp_restore.py"), str(HIS), str(KEEP / "installation.json"), str(WORK / f"back_last_{time.strftime('%H%M%S')}"),
                           "--current-pack", current_pack, "--current-catalogue", current_catalogue,
                           "--target-catalogue", target_catalogue, "--current-receipt", current_receipt,
                           "--target-receipt", target_receipt],
                          capture_output=True, text=True, encoding="utf8", errors="replace",
                          env=dict(os.environ,KOMP_LOCK_WHO=WHO))
    print("\n".join(done.stdout.splitlines()[-6:]), done.stderr[-600:])
    if done.returncode != 0:
        raise RuntimeError("his build is NOT back")
    for name in COMPASS:
        assert not (PAKS / name).exists(), name + " is there already"
        shutil.copy2(KEEP / name, PAKS / name)
        assert sha(PAKS / name) == sha(KEEP / name)
    old, new = (json.loads(p.read_text("utf-8-sig")) for p in (KEEP / "installation.json", RECEIPT))
    same = old["recipeId"] == new["recipeId"]
    print("PASS" if same else "FAIL", "his build", new["recipeId"][:12], "and the three compass files are back")
    if same:
        (KEEP / "back.txt").write_text(time.strftime("%Y-%m-%d %H:%M:%S"), "ascii")


def give():
    assert (KEEP / "back.txt").exists(), "first `back`"
    KEEP.rename(WORK / ("his_" + time.strftime("%H%M%S")))
    print(subprocess.run([*LOCK, "release", "--who", WHO], capture_output=True, text=True, encoding="utf8").stdout.strip())


if __name__ == "__main__":
    step, *rest = sys.argv[1:]
    if step == "cases":
        mine()
        hidden(WORK / f"{rest[0]}.out", HERE / "run.py", "go", rest[0], "held", *rest[1:])
    else:
        {f.__name__: f for f in (take, install, load, inside, back, give)}[step](*rest)
