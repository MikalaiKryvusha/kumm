"""Does a shot taken cold, or in another light, pass as done? The real main() of komp_items_shoot.py over one plan, no game: it may not get as far as asking it."""
import json, os, sys, runpy
from pathlib import Path
from PIL import Image
K = Path(__file__).resolve().parents[3]
out = K / ".work/review050_shots"
out.mkdir(parents=True, exist_ok=True)
os.environ["KOMP_ICONS_OUT"] = str(out)
sys.path[:0] = [str(K / "testcases/tools"), str(K / "testcases/tools/komp-mods045")]
import komp_items_shoot as s
row = {"label": "trial", "parts": [["/Game/Art/x", []]], "views": [[55, 60]], "zoom": 1}
for end in ("mask", "e-5"):
    Image.new("RGB", (s.icon.SIDE, s.icon.SIDE)).save(out / f"trial_55_{end}.png")
(out / "trial.json").write_text(json.dumps([s.icon.SIDE, row], sort_keys=True), "utf8")      # the receipt of the version before the warm camera, the same words
(out / "plan.txt").write_text(json.dumps([row]), "utf8")
class Asked(Exception): pass
def run(*_): raise Asked()
s.Run = run
for what, plan in (("the same plan, taken before the warm camera", row), ("the same with warm 2.5 written into the plan", {**row, "warm": 2.5})):
    (out / "plan.txt").write_text(json.dumps([plan]), "utf8")
    try:
        s.main(out.parent, out / "plan.txt"); print(what, "-> passes as done, no shot")
    except Asked:
        print(what, "-> is taken anew")
