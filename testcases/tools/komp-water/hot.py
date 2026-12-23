"""The fresh main.lua and WaterRays.lua of the branch into the running game, then the mod starts anew. The copies of komp_dev_files give the originals back."""
import sys
sys.path[:0] = ["testcases/tools", "testcases/tools/komp-water", "testcases/tools/komp-scene"]
import menu
from komp_live import Live
changed, added = menu.files()
for path, body in {**changed, **added}.items():
    if path.suffix == ".lua":
        path.write_bytes(body); print("written", path.name, len(body))
Live(".work/water_menu/runs/" + sys.argv[1]).lua('RestartMod("KrinikOblivionGraphics") return "queued"')
