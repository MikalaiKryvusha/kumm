"""The same flight over the lake Rumare for every variant of rays.py: frame time, long frames, memory of the card, a film. Plan 143.

    flight.py <run folder> <label> [film] [part=15:60] [slow=3] <variant>...      110 s each, the hero is immortal and flies, 14:00, clear

`slow` stretches the time: the kit flies 17 to 36 m/s, slow=3 is about a horse. `part` counts the seconds of the fast flight. It
flies only these seconds of the way, for the search of a cause. 40 to 45 s, south-west of the city, is the hardest piece.

The way is the showcase flight of the LTSharpe kit, 138 points around the island of the Imperial City, twice under bridges.
The hero is moved by the velocity of his own movement component as the kit does it. Putting him to a new place in every frame
loses him, the old engine does not follow. `film` records 4K instead of measuring, a recording costs frames.
Results: <run>/<label>_<variant>.json, memory in the same file, films <run>/<label>_<variant>.mp4.
"""
import json
import math
from pathlib import Path
import subprocess as sp
import sys
import threading
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from komp_live import ROOT, scene  # noqa: E402
from rays import Water  # noqa: E402

KIT = ROOT / ".work/komp112/lt202/kit/bench/scenarios/showcase.json"
SCALE, STEP = 1.42875, 0.1
FLY = """local pc=controller() local pawn=pc:K2_GetPawn() local m=pawn.CharacterMovement
 if arg=="land" then
  KompFly=nil local was=KompWalk if not was then return "on foot" end
  KompWalk=nil m.GravityScale,m.BrakingDecelerationFlying,m.MaxFlySpeed=was[1],was[2],was[3]
  pawn:SetActorEnableCollision(true) m:SetMovementMode(3,0) pc:SetIgnoreLookInput(false) return "landed"
 end
 local p={} for line in io.lines("PATHFILE") do local x,y,z=line:match("(%S+) (%S+) (%S+)") p[#p+1]={tonumber(x),tonumber(y),tonumber(z)} end
 local me={} KompFly=me me.state="lift"
 KompWalk=KompWalk or {m.GravityScale,m.BrakingDecelerationFlying,m.MaxFlySpeed}
 pc:SetIgnoreLookInput(true) pawn:SetActorEnableCollision(false) m.GravityScale=0 m.BrakingDecelerationFlying=0 m.MaxFlySpeed=30000 m:SetMovementMode(5,0)
 local start,last,yaw,near=nil,os.clock(),nil,0
 local function at(t) local i=math.max(0,math.min(#p-1.001,t/STEP)) local k=math.floor(i) local f=i-k local a,b=p[k+1],p[k+2] return a[1]+(b[1]-a[1])*f,a[2]+(b[2]-a[2])*f,a[3]+(b[3]-a[3])*f end
 local function frame()
  if KompFly~=me or not valid(pawn) or not valid(m) then return end
  local now=os.clock() local dt=now-last last=now
  local t=start and now-start or 0 local h=math.max(.25,dt)
  local c=pawn:K2_GetActorLocation() local x,y,z=at(t+(start and h or 0))
  if m.MovementMode~=5 then m:SetMovementMode(5,0) end
  local vx,vy,vz=(x-c.X)/h,(y-c.Y)/h,(z-c.Z)/h
  local s=math.sqrt(vx*vx+vy*vy+vz*vz) if s>25000 then vx,vy,vz=vx*25000/s,vy*25000/s,vz*25000/s end
  m.Velocity={X=vx,Y=vy,Z=vz}
  local ax,ay=at(t+2.5) local want=math.deg(math.atan(ay-c.Y,ax-c.X))
  yaw=yaw and yaw+((want-yaw+180)%360-180)*math.min(1,dt/.8) or want
  pc:SetControlRotation({Pitch=PITCH,Yaw=yaw,Roll=0})
  if not start then near=s<400 and near+dt or 0 if near>2 then start=now me.state="fly" end
  else me.off=math.max(me.off or 0,math.sqrt((c.X-x)^2+(c.Y-y)^2)) if t>(#p-1)*STEP then me.state="done" end end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "up"
"""


def route():
    """The points of the kit as places of Unreal, one for every tenth of a second, corners rounded by a Catmull-Rom curve."""
    points = json.loads(KIT.read_text("utf-8-sig"))["scenes"][0]["path"]
    way = [(x * SCALE, -y * SCALE, z * SCALE) for x, y, z, _, _ in points]
    clock = [0.0]
    for a, b, p, q in zip(way, way[1:], points, points[1:]):
        clock.append(clock[-1] + math.dist(a, b) / ((p[4] + q[4]) / 2 * SCALE))
    out, k = [], 0
    for i in range(int(clock[-1] / STEP) + 1):
        while k < len(way) - 2 and clock[k + 1] <= i * STEP:
            k += 1
        f = (i * STEP - clock[k]) / (clock[k + 1] - clock[k])
        a, b, c, d = way[max(0, k - 1)], way[k], way[k + 1], way[min(len(way) - 1, k + 2)]
        out.append(tuple(.5 * (2 * q + (r - p) * f + (2 * p - 5 * q + 4 * r - s) * f * f + (3 * q - p - 3 * r + s) * f ** 3)
                         for p, q, r, s in zip(a, b, c, d)))
    return out


def memory(stop, rows):
    while not stop.wait(2):
        rows.append(int(sp.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True,
                               creationflags=sp.CREATE_NO_WINDOW).stdout))


def main(folder, label, *more):
    film = "film" in more
    part = next((m[5:] for m in more if m.startswith("part=")), "0:999")
    a, b = (int(float(v) / STEP) for v in part.split(":"))
    slow = int(next((m[5:] for m in more if m.startswith("slow=")), "1"))
    way = route()[a:b]
    way = [tuple(p + (q - p) * i / slow for p, q in zip(u, v)) for u, v in zip(way, way[1:]) for i in range(slow)]
    first = [round(v) for v in (way[0][0] / SCALE, -way[0][1] / SCALE, way[0][2] / SCALE)]
    path = Path(folder).resolve() / "way.txt"
    path.write_text("\n".join("%.1f %.1f %.1f" % p for p in way))
    w = Water(folder)
    if not (w.run / "god.txt").exists():  # tgm is a toggle, a second one makes him mortal again
        print("tgm", scene.send("kcscmd", "tgm"))
        (w.run / "god.txt").write_text("on")
    fly = FLY.replace("PATHFILE", path.as_posix()).replace("STEP", str(STEP)).replace("PITCH", "-4")
    for variant in [v for v in more if v != "film" and "=" not in v]:
        name = f"{label}_{variant}"
        w.lua(fly, "land")
        w.cmd(f"positionworld {first[0]} {first[1]} {first[2]} 330 Tamriel")
        time.sleep(47)  # the remote is silent for 45 s after a travel, and the world settles
        w.ready()
        w.no_idle_camera()
        scene.send("whour", "14")
        w.view = None  # another place than before
        w.use(variant)
        assert w.lua(fly, "go") == "OK up"
        for _ in range(40):
            time.sleep(.5)
            if "fly" in w.lua('return KompFly and KompFly.state or "none"'):
                break
        else:
            raise SystemExit("the hero does not reach the first point")
        length = len(way) * STEP - 4
        if film:
            w.record(name, length).wait(length + 30)
        else:
            stop, rows = threading.Event(), []
            t = threading.Thread(target=memory, args=(stop, rows))
            t.start()
            r = w.measure(name, int(length))
            stop.set()
            t.join()
            r |= dict(memory_first=rows[0], memory_most=max(rows), memory_last=rows[-1])
            (w.run / (name + ".json")).write_text(json.dumps(r, indent=1))
            print(f"{variant:9} fps {r['fps']:5.1f} · gpu {r['MsGPUBusy'][1]:5.2f} ms · frame p99 {r['MsBetweenPresents'][2]:5.1f}, worst {r['MsBetweenPresents'][3]:5.1f} ms"
                  f" · card {rows[0]} to {max(rows)} MB", flush=True)
        print("end", w.lua('return KompFly.state.." off the way "..math.floor(KompFly.off or -1)'), flush=True)
        w.ready()
    w.lua(fly, "land")
    w.view = None
    w.use("stock")


if __name__ == "__main__":
    main(*sys.argv[1:])
