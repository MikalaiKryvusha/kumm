"""4K frames without the interface for the README gallery: gallery.py <run folder> [<place> ...]

Runs inside komp_run.ps1 after komp_enter.py. The interface goes away with Delete, as a player does it, so every frame
also shows the work of KrinikOblivionHideUI. Weapon sheathed, clear weather, 32 s of rest before the first frame of a place.
Hour, weather and place live only in this process, komp_run.ps1 returns the saves. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_final.md]
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene  # noqa: E402

CLEAR = "00038eee"
# place: travel command, hour, views (yaw, pitch)
PLACES = {
    "market": ("coc ICMarketDistrict01", 23, ((0, 5), (90, 4), (180, 6), (270, 6))),
    "bruma": ("coc BrumaExterior", 16.5, ((200, 4), (145, 5), (245, 6))),
    "lake": ("cow Tamriel 17 -26", 18, ((180, -4), (135, 0), (218, -3))),
}
HIDDEN = """return tostring(FindFirstOf("VAltarHud"):GetPrimaryGameLayout().GameStack:GetRenderOpacity()<0.01)"""


def main(folder, wanted):
    g = Live(folder)

    def cmd(text):
        answer = scene.send("kcscmd", text)
        assert answer == "OK submitted", answer

    def look(yaw, pitch):
        # The mouse or a stick can turn the view by itself, about 20 degrees per second were seen on 22 December.
        g.lua("local pc=controller() pc:SetIgnoreLookInput(true) pc:ExitVanityCamera() pc.PlayerCameraManager:StopVanityCameraTimer() "
              f"pc:SetControlRotation({{Pitch={pitch},Yaw={yaw},Roll=0}}) return 'view'")

    # Both are toggles and are sent once. The hero must not die, nobody may start a fight in the frame.
    cmd("tgm")
    cmd("tcai")
    cmd("set timescale to 0")
    for place in wanted or PLACES:
        travel, hour, views = PLACES[place]
        g.ready()
        cmd(travel)
        time.sleep(48)
        g.ready()
        g.focus()
        g.probe("first")
        g.say("stow", scene.send("stow"))
        if "true" not in g.lua(HIDDEN):
            g.key(0x2E)
            assert "true" in g.lua(HIDDEN), "Delete did not hide the interface"
        cmd("set gamehour to " + str(hour))
        cmd("fw " + CLEAR + " 1")
        look(*views[0])
        time.sleep(32)
        g.ready()
        for number, view in enumerate(views):
            look(*view)
            time.sleep(3)
            g.still(f"{place}{number}", 3840)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
