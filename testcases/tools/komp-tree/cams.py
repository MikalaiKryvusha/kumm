"""4K pictures from free points in an open run and one sheet of them. SEAT=seat python cams.py RUN N SHEET "NAME X Y Z YAW PITCH" ...

NAME becomes .work/plays/RUN/NAME.webp. «at:TX,TY,TZ» in the place of YAW PITCH looks at that point. The sheet goes to .work/SEAT/SHEET.webp.
The camera is the free camera of actions.wcam, the hero stays visible, so the breath of the people goes on. Prints the next operation.
"""
import math
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("D:/work/ai_sandbox/KUMM")
S = ROOT/"testcases/tools/komp-scene"
seat = os.environ["SEAT"]
run, n, sheet, views = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
W = ROOT/".work"/seat
cam, look = W/"_cam.lua", W/"_look.play"
cam.write_text("local hero = controller():K2_GetPawn()\nlocal hidden = hero.bHidden\nlocal moved = actions.wcam(arg)\nhero:SetActorHiddenInGame(hidden)\nreturn tostring(moved)\n", "utf8", newline="\n")
env = {**os.environ, "TEMP": str(ROOT/".work/tmp"), "TMP": str(ROOT/".work/tmp")}
names = []
if views[0].startswith("@"):      # @FILE PREFIX: one view a line, every name gets the prefix
    views = [views[1] + row for row in Path(views[0][1:]).read_text("utf8").splitlines() if row.strip()]
for view in views:
    p = view.split()
    name, x, y, z = p[0], *map(float, p[1:4])
    if p[4].startswith("at:"):
        t = list(map(float, p[4][3:].split(",")))
        yaw = math.degrees(math.atan2(t[1]-y, t[0]-x))
        pitch = math.degrees(math.atan2(t[2]-z, math.hypot(t[0]-x, t[1]-y)))
    else:
        yaw, pitch = map(float, p[4:6])
    said = subprocess.run([sys.executable, "-B", "-X", "utf8", str(S/"trial/lua_once.py"), run, str(n), str(cam), f"{x:.0f} {y:.0f} {z:.0f} {yaw:.1f} {pitch:.1f}"], capture_output=True, text=True, encoding="utf8", env=env, cwd=ROOT)
    if said.returncode:
        sys.exit(said.stdout[-600:] + said.stderr[-600:])
    n = int(re.findall(r"next (\d+)", said.stdout)[-1])
    look.write_text(f"shot {name}\n", "utf8", newline="\n")
    shot = subprocess.run(["bash", "testcases/tools/komp-scene/trial.sh", "play", run, str(n), look.as_posix()], capture_output=True, text=True, encoding="utf8", env=env, cwd=ROOT)
    found = re.findall(r"^next (\d+)", shot.stdout, re.M)
    if shot.returncode or not found:
        sys.exit(shot.stdout[-900:] + shot.stderr[-600:])
    n = int(found[-1])
    names.append(ROOT/f".work/plays/{run}/{name}.webp")
across = 1 if len(names) == 1 else 2
cells = "".join(f"[{i}:v]scale={1600 if across == 1 else 1200}:-2[a{i}];" for i in range(len(names)))
if len(names) > 1:
    lay = "|".join(f"{i % 2*1200}_{i//2*675}" for i in range(len(names)))
    cells += "".join(f"[a{i}]" for i in range(len(names))) + f"xstack=inputs={len(names)}:layout={lay}:fill=black"
else:
    cells = "[0:v]scale=1600:-2"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *[w for f in names for w in ("-i", str(f))], "-filter_complex", cells, "-frames:v", "1", "-quality", "86", str(W/f"{sheet}.webp")], check=True)
print("next", n)
