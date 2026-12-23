"""The 13 blank staves in the hand of the hero, their names in the inventory, and whole 4K stills of the inventory for mockups. [TESTED: 2026-12-24 · names and stills, partial · testcases/reports/2026-12-24_komp045_look1.md]

  komp_staves_look.py go <run name>      behind komp_hidden.py, the candidate installed, the lock kumm-mods045 held. The game stays open afterwards
  komp_staves_look.py lua <run name> <file.lua> [arg]     one more reading or action in that game, behind komp_hidden.py --join kumm-mods045
  komp_staves_look.py still <run name> <label>            one more 4K still, the same way
  komp_staves_look.py stop <run name>    quits, the saves of Nikolai come back

Names: the rows of the inventory have to be exactly those of STAVES in the step of the pack, tools/pack050/staves.py of the branch. Looks: a still of each staff from the
front, for the notes of the release and for his eye. The things for the inventory stills are given to the hero of the test save, nothing of it is saved.
"""
from pathlib import Path
import runpy
import sys
import time

TOOLS = Path(__file__).resolve().parent
KUMM = TOOLS.parents[1]
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-combat"), str(TOOLS / "komp-texts")]
import komp_session as session  # noqa: E402

WORK, WHO, SAVE = KUMM / ".work/mods045/runs", "kumm-mods045", KUMM / ".work/save276/overlay_clean"
STAVES = runpy.run_path(str(KUMM / ".work/ft_045/tools/pack050/staves.py"))["STAVES"]
NUMBER = {"UnenchantedStaff01": 0x800, "UnenchantedStaff02": 0x801, "UnenchantedStaff03": 0x802, "UnenchantedGoblinStaff": 0x803, "UnenchantedCrystalStaff": 0x804,
          "UnenchantedBonesStaff": 0x805, "UnenchantedNatureStaff": 0x806, "UnenchantedIceStaff": 0x807, "UnenchantedScampStaff": 0x808, "ReplicaSanguineRose": 0x809,
          "ReplicaSkullofCorruption": 0x80A, "ReplicaWabbajack": 0x80B, "ReplicaStaffofSheogorath": 0x80C}
# Weapons and armour of every price, so that a mockup has a list worth looking at. Numbers of Oblivion.esm.
GOODS = ("000229B9", "0002521F", "00035DD2", "000229BF", "00035E5D", "00035E6E", "00035E78", "0001C6CE", "000229A2", "0001C6D3", "00036347", "000229A0", "00036340", "0002AD85")
CLOSE = """
 local menu for _,m in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(m) and m:IsActivated() then menu=m end end
 if not menu then return "no menu" end
 menu:GetViewModelRef():RegisterCloseMenuHandler() return "closed"
"""
# The camera before the hero, a little from his weapon side, he stands still and does not turn with it.
FACE = """
 local pc=controller() local p=pc:K2_GetPawn()
 pc:SetIgnoreLookInput(true) pc.PlayerCameraManager:StopVanityCameraTimer()
 pc:SetControlRotation({Pitch=-4,Yaw=p:K2_GetActorRotation().Yaw+tonumber(arg),Roll=0}) return "from the front"
"""


def game(name):
    from texts import Texts
    return Texts(WORK / name)


def go(name):
    session.start(WORK / name, WHO, SAVE, "ru")
    g = game(name)
    g.no_idle_camera()
    g.ready()
    from texts import MENU, ROWS, form, scene
    for thing in GOODS:
        g.console(f"player.additem {thing} 1")
    g.ask(MENU, "Inventory")
    time.sleep(2.5)
    g.still("inventory_goods", 3840)
    g.ask(CLOSE)
    time.sleep(1.5)
    for number in NUMBER.values():
        g.console(f"player.additem {form(('KrinikOblivionStaves.esp', number))} 1")
    g.ask(MENU, "Inventory")
    time.sleep(2.5)
    rows = g.ask(ROWS).splitlines()
    g.still("inventory_staves", 3840)
    names = {russian for _, russian, *_ in STAVES.values()}
    found = names & set(rows)
    session.say("PASS" if found == names else "FAIL", "names", len(found), "of", len(names), "not there:", sorted(names - found), "missing text:", [r for r in rows if "MISSING" in r])
    g.ask(CLOSE)
    time.sleep(1.5)
    session.say(scene.send("draw"))
    for key, number in NUMBER.items():
        g.console(f"player.equipitem {form(('KrinikOblivionStaves.esp', number))}")
        time.sleep(1.2)
        for turn in (160, 200):
            g.ask(FACE, str(turn))
            time.sleep(.9)
            g.still(f"{key}_{turn}", 3840)
    session.say("the game stays open")


def lua(name, file, arg=""):
    print(game(name).ask(Path(file).read_text("utf8"), arg))


def still(name, label):
    game(name).still(label, 3840)


def stop(name):
    session.stop(WORK / name)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("go", "lua", "still", "stop"):
        raise SystemExit(__doc__)
    {f.__name__: f for f in (go, lua, still, stop)}[sys.argv[1]](*sys.argv[2:])
