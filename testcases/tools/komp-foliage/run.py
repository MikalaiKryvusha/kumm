"""The foliage archives of KrinikOblivionTweaks in the installed game. Branch feature/foliage-motion, step tools/pack050/foliage.py.

  run.py put <folder>              every archive of the folder, three files each, into ~mods of the closed game, remembers them
  run.py out                       takes exactly them out again, ~mods is as before
  run.py start <run>               the game through Play at the lake Rumare of the clean test save, 32 s in the world
  run.py look <run> <label> <yaw>[/<pitch>] ...     one 4K still of the hero's own view for each direction
  run.py stop <run>                quit, saves back
  run.py probe <run> <folder>      all of it in one go: put, start, six directions, stop, out

Lock kumm-nexus, taken by `probe`, for the other steps by the caller. While Nikolai uses the machine all of it goes through komp_hidden.py.
A step that fails leaves the game open and the files in place: look, then `stop` and `out`. [TESTED: 2026-12-23 · five starts, ~mods as before after each · testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import komp_session as session  # noqa: E402

ROOT = HERE.parents[2]
RUNS, WHO = ROOT / ".work/foliage/runs", "kumm-nexus"
MODS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/~mods")
NOTE = ROOT / ".work/foliage/installed.json"
SAVES = ROOT / ".work/save276/overlay_clean"
TURN = """local yaw,pitch=arg:match("(%S+) (%S+)") local pc=controller() pc:SetIgnoreLookInput(true)
 pc:SetControlRotation({Pitch=tonumber(pitch),Yaw=tonumber(yaw),Roll=0})
 local p=pc:K2_GetPawn():K2_GetActorLocation() return ("%.0f %.0f %.0f"):format(p.X,p.Y,p.Z)"""


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def listing():
    return sorted(p.name for p in MODS.iterdir())


def put(folder):
    if session.running() or NOTE.exists():
        raise SystemExit("the game runs or an archive is in already: " + str(NOTE))
    files = sorted(f for f in Path(folder).iterdir() if f.is_file())
    whole = {f.stem + end for f in files for end in (".pak", ".utoc", ".ucas")}
    if not files or {f.name for f in files} != whole or any((MODS / f.name).exists() for f in files):
        raise SystemExit(f"not whole archives or a name is taken: {files}")
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text(json.dumps(dict(before=listing(), files={f.name: digest(f) for f in files}), indent=1), "utf8")
    for f in files:
        shutil.copyfile(f, MODS / f.name)
    session.say("in", [f.name for f in files])


def out():
    note = json.loads(NOTE.read_text("utf8"))
    if session.running():
        raise SystemExit("the game runs")
    for name, sha in note["files"].items():
        file = MODS / name
        if file.exists():
            if digest(file) != sha:
                raise SystemExit("another file under our name: " + name)
            file.unlink()
    if listing() != note["before"]:
        raise SystemExit(f"~mods differs from before: {set(listing()) ^ set(note['before'])}")
    NOTE.unlink()
    session.say("out, ~mods as before,", len(note["before"]), "names")


def start(name):
    os.environ["KOMP_CALM"] = "1"
    session.start(RUNS / name, WHO, SAVES)


def look(name, label, *views):
    from komp_live import Live
    game = Live(RUNS / name)
    for i, view in enumerate(views):
        yaw, _, pitch = view.partition("/")
        place = game.lua(TURN, f"{yaw} {pitch or 0}")
        time.sleep(3)
        game.still(f"{label}_{i}_yaw{yaw}", 3840)
        session.say(label, view, place)


def stop(name):
    session.stop(RUNS / name)


def probe(name, folder):
    with session.with_lock(WHO, "does the game take shaders of plants from ~mods, one start", 15):
        put(folder)
        start(name)
        look(name, "probe", *(str(a) for a in range(0, 360, 60)))
        stop(name)
        out()


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("put", "out", "start", "look", "stop", "probe"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
