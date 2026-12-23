"""Snow, petals and leaves in the launcher window: dates, picture, chance, price, a film for the eye. Cases of ideas/oblivion/38 and 39.

  komp054_snow.py [check|cost|film|sheet] ...    without a name: check and cost, the cost of all three seasons
  film writes .work/tmp/snow/<day>.webp and <day>.mp4. SNOW_DAY chooses the season, 2026-12-31, 2027-04-20 or 2026-10-20, SNOW_SEED and
  SNOW_SECONDS which chance and how long, SNOW_MORE=;storm begins before a storm. sheet writes shapes.webp, every shape large and small

Trigger: by hand after a change of the snow or of the window. Work: one build, one process per mode, under a minute.
The window of check and film lies on a desktop of its own. cost opens it behind a window that covers the screen, or skips.
KOMP_LAUNCHER_TREE names the tree of the launcher, see komp_launcher_tree.py.
"""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parents[1]
os.environ.setdefault("KOMP_LAUNCHER_TREE", str(ROOT / ".work/launcher054"))
sys.path.insert(0, str(TOOLS))
from komp_launcher_tree import SRC  # noqa: E402

build = runpy.run_path(str(SRC / "build.py"))
modes = sys.argv[1:] or ["check", "cost"]
DAYS = {"snow": "2026-12-31", "petals": "2027-04-20", "leaves": "2026-10-20"}
with tempfile.TemporaryDirectory(dir=ROOT / ".work/tmp") as tmp:
    exe = Path(tmp) / "Snow054.exe"
    done = subprocess.run([build["find_csc"](), "-nologo", "-langversion:latest", "-optimize+", "-main:SnowStand", f"-out:{exe}",
                           *[f"-r:{build['FRAMEWORK_DIR'] / n}" for n in build["REFERENCES"]],
                           *[f"-resource:{f},res.{f.name}" for f in build["RES_DIR"].glob("*") if f.is_file()],
                           *build["SOURCES"], TOOLS / "komp054_snow.cs"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit(done.stdout + done.stderr)
    env = dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=tmp, TEMP=tmp, TMP=tmp, KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/",
               KRINIK_LAUNCHER_NOACTIVATE="1", KRINIK_LAUNCHER_STEAM=tmp, KRINIK_LAUNCHER_SEARCH_ROOTS=tmp)
    jobs = [(m, d) for m in modes for d in (DAYS.values() if m == "cost" and "SNOW_DAY" not in os.environ else [os.environ.get("SNOW_DAY", DAYS["snow"])])]
    for mode, day in jobs:
        run = subprocess.run([exe, mode, tmp], env=dict(env, SNOW_DAY=day), cwd=tmp, timeout=150, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(f"== {mode} {day}", run.stdout.strip(), sep="\n")
        log = Path(tmp) / "KrinikOblivionLauncher.log"
        stopped = [x for x in log.read_text("utf-8-sig").splitlines() if "snow has stopped" in x] if log.exists() else []
        if run.returncode or stopped:
            sys.exit(f"FAIL {mode} {run.returncode} {run.stderr[-500:]} {stopped}")
        if mode == "film":
            out = ROOT / ".work/tmp/snow"
            out.mkdir(exist_ok=True)
            size = run.stdout.strip().splitlines()[-1]
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", size, "-r", "30", "-i", Path(tmp) / "raw.bgra",
                            "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", out / f"{day}.mp4"], check=True)
            subprocess.run(["magick", Path(tmp) / "still.png", "-quality", "92", out / f"{day}.webp"], check=True)
            print(out / f"{day}.webp", out / f"{day}.mp4")
        if mode == "sheet":
            out = ROOT / ".work/tmp/snow"
            out.mkdir(exist_ok=True)
            subprocess.run(["magick", Path(tmp) / "still.png", "-quality", "95", out / "shapes.webp"], check=True)
            print(out / "shapes.webp")
