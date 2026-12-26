"""komp_items_shoot.py over a made up game: which shots pass as done and which are taken. shot_receipt.py [<another copy of komp_items_shoot.py>]
Finding 3 of testcases/reports/2026-12-25_komp050_review3.md. No game, the pictures are black squares."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch
import subprocess
import shutil
import sys

from PIL import Image

K = Path(__file__).resolve().parents[3]
TOOLS, OUT = K / "testcases/tools", Path(tempfile.mkdtemp(dir=K / ".work/tmp"))
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
spec = importlib.util.spec_from_file_location("shoot", sys.argv[1] if len(sys.argv) > 1 else TOOLS / "komp_items_shoot.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
os.environ["KOMP_ICONS_OUT"] = str(OUT)
ROW = {"label": "trial", "parts": [["/Game/Art/x", []]], "views": [[55, 60]], "zoom": 1}
s.icon.SIDE = 128
fault = ""
clock, events = [0.0], []
sky, taken, wrong, suns = .18, 0, 0, "even, suns 1"


class Game:
    """Answers the five questions of the shoot."""
    def __init__(self, _): self.g = self
    def con(self, *_): pass

    def ask(self, body, arg=""):
        global taken
        if body == s.LOAD:
            return "lying"
        if body == s.PREVIEW:
            events.append(("warm", clock[0]))
            return "failed: preview" if fault=="preview" else "taken"
        if body == s.TAKE:
            events.append(("take", clock[0]))
            words = arg.split()
            folder = next(x for x in words if x.endswith("/"))
            for end in ["mask", *("e"+ev for ev in words[words.index(folder)+6:])]:
                image = Image.new("RGBA", (128,128), "black")
                offset = 4 if taken and fault == "mask" else 0
                if end == "mask":
                    if fault != "empty":
                        image.paste((0,0,0,0), (32+offset,32,96+offset,96))
                elif taken and (fault=="colour" or fault=="middle" and end=="e-5.25"):
                    image.paste("white", (50,50,70,70))
                image.save(f"{folder}{words[words.index(folder)+1]}_{words[words.index(folder)+3]}_{end}.png")
            taken += 1
            return "taken"
        if body == s.CLEAN:
            return "cleared"
        if body == s.EVEN:
            return suns
        return f"SkyLight visible=true intensity=1 real=true black=true lower={sky:.3f} 0 0 source=0"


s.Run, s.time = Game, type("Clock", (), dict(sleep=staticmethod(lambda t: clock.__setitem__(0,clock[0]+t)), monotonic=staticmethod(lambda: clock[0])))
s.say = lambda *_: None


def play(what, row, want, light=.18):
    """want: how often the camera has to fire, two for a warm shot, or the word a refusal has to hold."""
    global sky, taken, wrong
    events.clear()
    sky, taken = light, 0
    (OUT / "plan.txt").write_text(json.dumps(row if isinstance(row, list) else [row]), "utf8")
    try:
        s.main(OUT, OUT / "plan.txt")
        got = taken
    except (RuntimeError, ValueError, OSError) as e:
        got = str(e)
    good = got == want if isinstance(want, int) else want in str(got)
    if taken and isinstance(want,int):
        for i,event in enumerate(events):
            if event[0]=="take" and events[i-1][0]=="warm":
                start = max([j for j in range(i) if events[j][0]=="take"],default=-1)+1
                assert event[1]-events[start][1] >= max(30,row.get("warm",0))
                assert events[i+1][0]=="take" and events[i+1][1]-event[1]>=1
    wrong += not good
    print("ok   " if good else "WRONG", what, "->", got)


for code in (s.PREVIEW,s.TAKE,s.LOAD,s.CLEAN):
    subprocess.run(["luac","-p","-"],input=code.encode(),check=True)
for end in ("mask", "e-5"):
    Image.new("RGB", (s.icon.SIDE, s.icon.SIDE)).save(OUT / f"trial_55_{end}.png")
(OUT / "trial.json").write_text(json.dumps([s.icon.SIDE, ROW], sort_keys=True), "utf8")
play("a receipt of the time before the warm camera", ROW, 2)
play("the same once more", ROW, 0)
def check(condition, message):
    if not condition:
        raise RuntimeError(message)


receipt = OUT / "trial.json"
receipt.write_text(s.recipe(ROW), "utf8")
play("reject recipe-only receipt with current settings", ROW, 2)
receipt.write_bytes(receipt.read_bytes()[:20])
play("truncated receipt", ROW, 2)
multi = {**ROW, "views": [[55,60],[64,22]], "exposure": -5.125}
play("two angles", multi, 4)
play("two angles cached", multi, 0)
for name in s.shot_names(multi):
    path = OUT / name
    with Image.open(path) as old:
        changed = old.copy()
    changed.putpixel((50,50), (255,0,0,255))
    changed.save(path)
    play("one pixel in "+name, multi, 4)
    play("clean cache "+name, multi, 0)
path.unlink()
play("one file missing", multi, 4)

replace = Path.replace
for failure in ("trial_55_e-5.png","trial.json"):
    def interrupt(self, dest):
        if dest.name == failure:
            raise OSError("interrupted publication")
        return replace(self, dest)
    with patch.object(Path, "replace", interrupt):
        play("interruption "+failure, ROW, "interrupted publication")
    check(not receipt.exists() and not s.reusable(ROW,OUT) and not s.reusable(multi,OUT),
          "interruption left a reusable capture")
    play("repair incomplete publication", ROW, 2)
    play("same after repair", ROW, 0)
    play("prepare previous receipt", multi, 4)

write = Path.write_bytes


def short_write(self, data):
    return write(self, data[:17] if self.name == "receipt.tmp" else data)


with patch.object(Path, "write_bytes", short_write):
    play("partial receipt write", ROW, "Incomplete receipt")
check(not receipt.exists(), "partial receipt published")
play("retry after partial receipt", ROW, 2)
play("previous view before swap", multi, 4)


def swap(self, dest):
    result = replace(self, dest)
    if dest.name == "trial_55_mask.png":
        Image.new("RGBA", (128,128), "red").save(dest)
    return result


with patch.object(Path, "replace", swap):
    play("pixel change during publication", ROW, "Changed during publication")
check(not receipt.exists(), "unexpected receipt on mismatch")
play("retry after swapped file", ROW, 2)
bracket = dict(ROW, exposures=[-5, -5.25, -5.5])
play("one pose, three exposures",bracket,2)
check(len(list(s.shot_names(bracket)))==4, "capture must include three colours and one mask")
check([t for kind,t in events if kind=="take"][0]-events[0][1]==30,"each pose warms exactly once")
play("unchanged bracket",bracket,0)
(OUT/"trial_55_e-5.25.png").unlink()
fault="middle"
play("unstable middle colour",bracket,"not settled")
fault=""
play("whole bracket after loss",bracket,2)
play("two poses, three exposures",dict(bracket,views=multi["views"]),4)
for invalid in ([],[-5,-5.0],[float("inf")],[True],["-5"]):
    play("invalid exposure list",dict(ROW,exposures=invalid),"Invalid exposures")
play("conflicting settings",dict(bracket,exposure=-4),"Invalid exposures")
play("longer warmth", {**ROW, "warm": 35}, 2)
play("cannot disable warm-up", {**ROW, "warm": 0}, 2)
play("minimum enforced for eight seconds", {**ROW, "label":"trial", "warm": 8, "views":[[55,30],[64,22]]}, 4)
for fault, why in [("preview","failed: preview"), ("mask","not settled"), ("colour","not settled"), ("empty","empty")]:
    play(fault,ROW,why)
    assert not (OUT/"pending.txt").exists()
fault = ""
play("clean retry",ROW,2)
play("the milk room, and the game has its own light", {**ROW, "sky": 15}, "meant for 15")
play("the milk room", {**ROW, "sky": 15}, 2, 15)
play("the light of the game, and the milk room was left on", ROW, "the light of the game", 15)
play("two lights in one plan", [ROW, {**ROW, "label": "other", "sky": 15}], "one light")
suns = "a sun keeps the shadow of the clouds"
play("a cloud that cannot be taken from the sun", {**ROW, "warm": 1}, "keeps the shadow")
suns = "no sun"
play("no sun at all", {**ROW, "warm": 1}, "no sun")
# Exercise the real page cropper on a disposable set of three exposures.
sys.modules["komp_items_shoot"] = s
review_spec = importlib.util.spec_from_file_location("review", Path(s.__file__).with_name("komp_retake.py"))
review = importlib.util.module_from_spec(review_spec)
review_spec.loader.exec_module(review)
suns = "even, suns 1"
demo = OUT / "demo"
demo.mkdir()
images = demo / "icons"
images.mkdir()
(demo/"tools").mkdir()
(demo/"tools/icon_review.html").write_text("__CATALOG__ __ITEMS__", "utf8")
review.ROOT = demo
jobs = []
for number, exposure in enumerate((-5.125, -5.25, -5.375)):
    job = dict(ROW, label=f"test_{number}", turn=0, exposure=exposure, n=971,
               pictures=["demo"], title="Demo", kind="misc", why="", note="")
    jobs.append(job)
    play("page capture "+job["label"], job, 2)
    for name in (*s.shot_names(job),job["label"]+".json"):
        shutil.copyfile(OUT/name,images/name)
review.make_page(jobs,demo,demo/"ok.html")
check((demo/"ok.html").stat().st_size>100, "empty page")
for name in (*s.shot_names(job),job["label"]+".json"):
    file = images/name
    clean = file.read_bytes()
    if name.endswith(".json"):
        file.write_text(s.recipe(job),"utf8")
    else:
        Image.new("RGBA",(128,128),"red").save(file)
    try:
        review.make_page(jobs,demo,demo/"bad.html")
    except ValueError as exc:
        check("stale capture" in str(exc),str(exc))
    else:
        raise RuntimeError(f"review accepted {name}")
    check(not (demo/"bad.html").exists(),"partial page")
    file.write_bytes(clean)
review.make_page(jobs,demo,demo/"retry.html")
check((demo/"ok.html").read_bytes()==(demo/"retry.html").read_bytes(),"different page on retry")
print("ok    verified crop, reject both swaps and recipe-only receipt, identical retry")
shutil.rmtree(OUT)
sys.exit(1 if wrong else 0)
