"""Quality levels set on the page as a player does it, at one view, with a variant of rays.py on: a 4K still and 8 s of frame times for each.

    levels.py <run folder> <variant> <pitch,yaw> <name>[:<row>=<level>[:<row>=<level>]...]...

`row` is the end of Altar.GraphicsOptions.<row>. A name without rows measures the state as it is. The hero stands where the view is.
"""
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
import menu  # noqa: E402
from rays import L, Water  # noqa: E402

run, variant, view = Path(sys.argv[1]), sys.argv[2], sys.argv[3].split(",")
rays = Water(run)
if rays.have[L + "HardwareRayTracing"] == 0 and variant != "stock":
    rays.use(variant)
game = menu.Menu(run)
AIM = "local pc=controller() pc:SetControlRotation({Pitch=%s,Yaw=%s,Roll=0}) pc:SetIgnoreLookInput(true) return 'aim'" % tuple(view)
for step in sys.argv[4:]:
    name, *sets = step.split(":")
    if sets:
        game.page("page_" + name)
        for one in sets:
            row, level = one.split("=")
            game.step("Altar.GraphicsOptions." + row, level)
        game.leave("keep")
    time.sleep(3)
    game.lua(AIM)
    time.sleep(1.5)
    game.still("lv_" + name, 3840)
    r = game.measure("lv_" + name, 8)
    print("LEVEL", name, "fps", r["fps"], "gpu", r["MsGPUBusy"][1], "cpu", r["MsCPUBusy"][1], flush=True)
