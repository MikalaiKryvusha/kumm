"""komp_items_shoot.py over a made up game: which shots pass as done and which are taken. shot_receipt.py [<another copy of komp_items_shoot.py>]
Finding 3 of testcases/reports/2026-12-25_komp050_review3.md. No game, the pictures are black squares."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys

from PIL import Image

K = Path(__file__).resolve().parents[3]
TOOLS, OUT = K / "testcases/tools", K / ".work/review050_shots"
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
spec = importlib.util.spec_from_file_location("shoot", sys.argv[1] if len(sys.argv) > 1 else TOOLS / "komp_items_shoot.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
os.environ["KOMP_ICONS_OUT"] = str(OUT)
ROW = {"label": "trial", "parts": [["/Game/Art/x", []]], "views": [[55, 60]], "zoom": 1}
sky, taken, wrong, suns = .18, 0, 0, "even, suns 1"


class Game:
    """Answers the five questions of the shoot."""
    def __init__(self, _): self.g = self
    def con(self, *_): pass

    def ask(self, body, arg=""):
        global taken
        if body == s.LOAD:
            return "lying"
        if body == s.TAKE:
            words = arg.split()
            folder = next(x for x in words if x.endswith("/"))
            for end in ("mask", "e-5"):
                Image.new("RGB", (s.icon.SIDE, s.icon.SIDE)).save(f"{folder}trial_55_{end}.png")
            taken += 1
            return "taken"
        if body == s.CLEAN:
            return "cleared"
        if body == s.EVEN:
            return suns
        return f"SkyLight visible=true intensity=1 real=true black=true lower={sky:.3f} 0 0 source=0"


s.Run, s.time = Game, type("Clock", (), dict(sleep=staticmethod(lambda _: None), monotonic=staticmethod(lambda: 0.0)))
s.say = lambda *_: None


def play(what, row, want, light=.18):
    """want: how often the camera has to fire, two for a warm shot, or the word a refusal has to hold."""
    global sky, taken, wrong
    sky, taken = light, 0
    (OUT / "plan.txt").write_text(json.dumps(row if isinstance(row, list) else [row]), "utf8")
    try:
        s.main(OUT, OUT / "plan.txt")
        got = taken
    except (RuntimeError, ValueError) as e:
        got = str(e)
    good = got == want if isinstance(want, int) else want in str(got)
    wrong += not good
    print("ok   " if good else "WRONG", what, "->", got)


shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir(parents=True)
for end in ("mask", "e-5"):
    Image.new("RGB", (s.icon.SIDE, s.icon.SIDE)).save(OUT / f"trial_55_{end}.png")
(OUT / "trial.json").write_text(json.dumps([s.icon.SIDE, ROW], sort_keys=True), "utf8")
play("a receipt of the time before the warm camera", ROW, 2)
play("the same once more", ROW, 0)
play("longer warmth", {**ROW, "warm": 2.5}, 2)
play("a cold one by wish", {**ROW, "warm": 0}, 1)
play("the milk room, and the game has its own light", {**ROW, "sky": 15}, "meant for 15")
play("the milk room", {**ROW, "sky": 15}, 2, 15)
play("the light of the game, and the milk room was left on", ROW, "the light of the game", 15)
play("two lights in one plan", [ROW, {**ROW, "label": "other", "sky": 15}], "one light")
suns = "a sun keeps the shadow of the clouds"
play("a cloud that cannot be taken from the sun", {**ROW, "warm": 1}, "keeps the shadow")
suns = "no sun"
play("no sun at all", {**ROW, "warm": 1}, "no sun")
shutil.rmtree(OUT)
sys.exit(1 if wrong else 0)
