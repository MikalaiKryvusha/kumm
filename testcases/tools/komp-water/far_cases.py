"""The far water of the installed pack, cases W14 and W15 of testcases/TC_komp_water_rays.md, on Nikolai's own view.

  far_cases.py start <run> <folder with his saves>   the installed pack through Play, creatures calm, the hero where he saved
  far_cases.py look <run> <label>                    the log of the switch, its variables, a 4K still and 8 s of frame times
  far_cases.py away <run> <label> <cell>             coc to a cell, then `look`: a house, another town
  far_cases.py back <run> <label>                    his quicksave is loaded after the hero's death, then `look`
  far_cases.py head <run>                            one arrow into the head and one into the body of a target, lines of KrinikOblivionCombat
  far_cases.py stop <run>                            quit, his saves and settings back

Nothing is put into the installation, so a pass speaks for the pack a player gets. The caller holds the lock kumm-water.
[NOT-TESTED]
"""
import json
import os
from pathlib import Path
import re
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import komp_session as session  # noqa: E402

WHO = "kumm-water"
RUNS = HERE.parents[2] / ".work/water_menu/runs"
# What WaterRays.lua of build 13 has to have set while it is on. Typed here from the notebook, not read from the module.
WANTED = {"r.Lumen.HardwareRayTracing": 1, "r.Lumen.Reflections.ScreenTraces": 0, "r.RayTracing.Culling.Radius": 300000,
          "r.Lumen.TraceDistanceScale": 4, "r.RayTracing.Geometry.InstancedStaticMeshes.CullClusterRadius": 150000,
          "r.RayTracing.Geometry.InstancedStaticMeshes.CullAngle": 1, "r.RayTracing.Nanite.Mode": 1, "r.RayTracing.Nanite.CutError": 40}
FAR = """
 local class,near,far=StaticFindObject("/Script/Engine.StaticMeshComponent"),0,0
 for _,copy in ipairs(FindAllOf("WorldPartitionHLOD") or {}) do
  local mesh=copy:IsValid() and copy:GetComponentByClass(class)
  if mesh and mesh:IsValid() then if mesh.bRayTracingFarField then far=far+1 else near=near+1 end end
 end
 return ("near %d far %d"):format(near,far)
"""


def water():
    import menu
    return menu


def look(name, label):
    menu = water()
    game = menu.Menu(RUNS / name)
    game.no_idle_camera()
    time.sleep(2)
    game.vars(label + "_vars")
    got = json.loads((RUNS / name / (label + "_vars.json")).read_text())
    wrong = {k: got.get(k) for k, v in WANTED.items() if k in got and abs(float(got[k]) - v) > .01}
    pieces = game.lua(FAR)
    game.still(label, 3840)
    r = game.measure(label + "_fps", 8)
    menu.log(name)
    left = int(re.search(r"far (\d+)", pieces)[1])
    print("PASS" if not wrong and left == 0 else "FAIL", label, "wrong variables", wrong, "· not read", sorted(WANTED.keys() - got.keys()), "·", pieces,
          "· fps", r["fps"], "gpu", r["MsGPUBusy"][1], "worst", r["MsBetweenPresents"][3], flush=True)


def away(name, label, cell):
    from komp_live import scene
    assert scene.send("kcscmd", "coc " + cell) == "OK submitted"
    time.sleep(47)  # the remote refuses commands for 45 s after a travel
    look(name, label)


def back(name, label):
    from komp_live import scene
    from komp_load import main as load
    scene.send("kcscmd", "player.kill")
    time.sleep(5)
    load(str(RUNS / name), "quicksave", "ru", "35")
    look(name, label)


def head(name):
    """The module of the pack alone, its own lines say what it did. The probe of the combat stand is not here."""
    sys.path.insert(0, str(HERE.parent / "komp-combat"))
    from cases import Combat
    game = Combat(RUNS / name)
    game.log("^$")
    game.ready_up()
    game.place()
    game.crouch("off")
    doubled = []
    for aim in ("head9", "head9", "head14", "body"):
        game.step(250)
        game.first_person()
        game.track(aim, "Combat/IA_Game_Combat_Attack", 25, 155, 230)
        time.sleep(155 / 60 + 2.4)
        text = "\n".join(game.log("arrow into|headshot|FAULT"))
        doubled += re.findall(r"headshot ([\d.]+) -> ([\d.]+)", text)
        print("shot", aim, "bone", re.findall(r"arrow into «([^»]*)»", text), "doubled", re.findall(r"headshot ([\d.]+) -> ([\d.]+)", text), flush=True)
    ok = bool(doubled) and all(abs(float(b) / float(a) - 2) < .1 for a, b in doubled)
    print("PASS" if ok else "FAIL", "head shots of the pack", doubled, flush=True)


def start(name, saves):
    os.environ["KOMP_CALM"] = "1"
    session.start(RUNS / name, WHO, saves)
    time.sleep(30)  # house rule 7


def stop(name):
    session.stop(RUNS / name)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("start", "look", "away", "back", "head", "stop"):
        raise SystemExit(__doc__)
    globals()[sys.argv[1]](*sys.argv[2:])
