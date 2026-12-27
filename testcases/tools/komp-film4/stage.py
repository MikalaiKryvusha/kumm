"""The stage of film 4: camera, hero and the speed of the world by the number of the frame. The shots stand in shots.json, the bars in bars.json, plan 188.

Without the game:
  stage.py dry <shot | all> [every]        the way of the camera frame by frame, its speed, the clock of the world. Ends red when a shot breaks a limit
  stage.py list                            the launches with their shots

Beside an open game, with the yes of the coordinator and the lock held (stand.py do <run> stage.py ...):
  probe                                    a spell flies ten frames at full speed, thirty at a tenth, then at full speed again: does its way per frame follow
  dress [robe form]                        once for a start: the view from outside, an empty bag, robe, gloves, boots and torch on, the body solid, the counter of frames away
  look <shot>[@hour][:weather][,<shot>...] the hero to the place, three small stills on the way of the camera, then one from each other angle of `scout`. s02@20.5:rain
  take <shot> [name]                       the take in 4K, 60 frames a second, straight to F, with half a second more at both ends, then first, middle and last frame and a sheet

The world runs 1/60 s times its speed for every frame of the film, so slow motion is SetGlobalTimeDilation written before the frame is held. The camera moves by the film and not by
the world. A take is refused while r.Lumen.Reflections.Allow or r.Lumen.HardwareRayTracing is not 1.
[TESTED without the game: test_stage.py, the Lua of a take runs against stand-ins of the engine] [NOT-TESTED in the game]
"""
import json
import math
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent
TOOLS, KUMM = HERE.parent, HERE.parents[2]
TAKES = Path("F:/ai_sandbox/KUMM_TEMP/film4/takes")
FPS, HANDLE = 60, 30                # half a second before and behind the cut
CAST = 79       # hero.lead of a shot goes before it: the great fire 000A97E9 against the sand of the Arena bursts 45 frames after the key, take x2_01
#                          # frames from the key of a spell to its projectile, 1.32 s, measured on 20 December, komp-editor/probes/probes51.lua
UNREAL, METRE = 1.42875, 69.99      # units of the game to units of Unreal, units of the game in a metre
LIMITS = {"speed": 25, "turn": 75, "jerk": 3.0}      # metres a second, degrees a second, metres a second from one frame to the next
BT709 = ("-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv")
RAYS = ("r.Lumen.Reflections.Allow", "r.Lumen.HardwareRayTracing")

EASE = {"even": lambda t: t, "soft": lambda t: t * t * (3 - 2 * t), "in": lambda t: t ** 2, "out": lambda t: 1 - (1 - t) ** 2}


def shots():
    data = json.loads((HERE / "shots.json").read_text("utf-8"))
    rows = {s["id"]: s for s in data["shots"]}
    for s in rows.values():
        if "same_as" in s:
            twin = rows[s["same_as"]]
            s.update({k: twin[k] for k in ("hero", "hour", "weather", "camera", "pace", "scout") if k in twin})
    return data, rows


def choice():
    """All shots a stand may film: those of the cut and the spare ones, which wait for the eye to choose them."""
    data, rows = shots()
    return data, rows | {s["id"]: s for s in data["spare"]}


def seconds(shot, music="theme"):
    if "seconds" in shot:                       # a long view has its own length, the music is laid under it afterwards: [begin in the film, length]
        return tuple(shot["seconds"])
    bars = json.loads((HERE / "bars.json").read_text("utf-8"))[music]["bars"]
    first, count = shot["bars"]
    return bars[first - 1], bars[first - 1 + count] - bars[first - 1]


def length(shot):
    """Frames between the cuts. The longer of the two recordings decides, so one take serves both."""
    return math.ceil(max(seconds(shot, m)[1] for m in ("theme", "live")) * FPS)


def front(shot):
    """Frames before the first cut. A spell that flies at the cut has to be begun 1.32 s earlier."""
    return HANDLE + (shot["hero"].get("lead", CAST) if "cast" in shot.get("hero", {}) else 0)


def blend(pair, k):
    return pair[0] + (pair[1] - pair[0]) * k


def spline(points, t):
    """Catmull-Rom through all points, t from 0 to 1."""
    if len(points) == 2:
        return [blend((a, b), t) for a, b in zip(*points)]
    at = min(len(points) - 2, int(t * (len(points) - 1)))
    u = t * (len(points) - 1) - at
    p = [points[max(0, at - 1)], points[at], points[at + 1], points[min(len(points) - 1, at + 2)]]
    return [.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) for a, b, c, d in zip(*p)]


def unreal(p):
    return [p[0] * UNREAL, -p[1] * UNREAL, p[2] * UNREAL]


def pose(camera, k):
    """The camera at part k of its way: (eye, aim) in units of the game, or the six numbers of a camera that follows the hero, in metres."""
    kind = camera["kind"]
    if kind == "follow":
        return [blend(camera["back"], k), blend(camera["side"], k), blend(camera["up"], k), camera["look_ahead"], blend(camera["look_up"], k)]
    if kind == "points":
        return spline(camera["points"], k), spline(camera["looks"], k)
    if kind == "orbit":
        x, y, z = camera["around"]
        far, turn = blend(camera["far"], k) * METRE, math.radians(blend(camera["turn"], k))
        return [x + far * math.sin(turn), y + far * math.cos(turn), z + blend(camera["high"], k) * METRE], [x, y, z + camera["look_up"] * METRE]
    if kind == "pan":                           # one slow turn on a small arc: eyes, two points in units of the game, yaw 0 is north and 90 east, a positive pitch looks up
        bow = 4 * k * (1 - k)                   # bend: how far the middle of the way lies off the straight line, the form of the accepted views in plan 95. A spline slows down at both ends
        eye = [blend(way, k) + b * bow for way, b in zip(zip(*camera["eyes"]), camera.get("bend", [0, 0, 0]))]
        yaw, pitch = math.radians(blend(camera["yaw"], k)), math.radians(blend(camera["pitch"], k))
        far = 1000 * METRE
        return eye, [eye[0] + far * math.cos(pitch) * math.sin(yaw), eye[1] + far * math.cos(pitch) * math.cos(yaw), eye[2] + far * math.sin(pitch)]
    if kind == "street":
        a, b = camera["a"], camera["b"]
        d = math.dist(a[:2], b[:2])
        u, v = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        rise = (b[2] - a[2]) / d

        def on(along, side, high):
            return [a[0] + (u * along + v * side) * METRE, a[1] + (v * along - u * side) * METRE, a[2] + (rise * along + high) * METRE]
        return on(blend(camera["along"], k), blend(camera["side"], k), blend(camera["high"], k)), on(camera["look_along"], 0, camera["look_high"])
    raise ValueError(kind)


def part(ease, t):
    """The eased part of the way. In the handles the camera goes on with the pace it has at the cut."""
    f = EASE[ease]
    if 0 <= t <= 1:
        return f(t)
    edge, e = (0, 1e-4) if t < 0 else (1, -1e-4)
    return f(edge) + (f(edge + e) - f(edge)) / e * (t - edge)


def pace(shot, t):
    """The speed of the world, blended by its ratio: from 1 to 0.1 every step looks alike."""
    rows = shot.get("pace") or [[0, 1], [1, 1]]
    if t <= rows[0][0]:
        return rows[0][1]
    for (a, x), (b, y) in zip(rows, rows[1:]):
        if t <= b:
            return x * (y / x) ** ((t - a) / (b - a))
    return rows[-1][1]


def track(shot):
    """One row for each frame of the take: kind, five numbers, a zero, the lens, the speed of the world. Nine words, the Lua reads them by their place."""
    camera, frames = shot["camera"], length(shot)
    rows = []
    for n in range(front(shot) + frames + HANDLE):
        t = (n - front(shot)) / (frames - 1)
        k = part(camera.get("ease", "soft"), t)
        lens, speed = blend(camera["fov"], max(0, min(1, k))), pace(shot, t)
        if camera["kind"] == "follow":
            rows.append(["F", *pose(camera, k), 0, lens, speed])
        else:
            eye, aim = map(unreal, pose(camera, k))
            x, y, z = (b - a for a, b in zip(eye, aim))
            rows.append(["A", *eye, math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x)), 0, lens, speed])
    return rows


CALM = 2.8      # per cent of the width a second, the fastest of the first film of Nikolai, 1.2 on the average, measured on Cyrodiil.mp4 on 27 December 2026


def drift(rows):
    """How fast the far picture turns through the frame, in per cent of its width a second. A flight high over the land is calm at 20 m/s, a turn in a room is not."""
    return [abs(math.tan(math.radians((b[5] - a[5] + 180) % 360 - 180))) / (2 * math.tan(math.radians(a[-2] / 2))) * 100 * FPS for a, b in zip(rows, rows[1:]) if a[0] == "A"]


def judge(shot, rows):
    """What a dry run finds wrong, and the numbers for the eye."""
    wrong, steps, turns = [], [], []
    frames, lead = length(shot), front(shot)
    if len(rows) != lead + frames + HANDLE:
        wrong.append(f"{len(rows)} frames instead of {lead + frames + HANDLE}")
    for a, b in zip(rows, rows[1:]):
        scale = 100 if a[0] == "A" else 1
        steps.append(math.dist(a[1:4], b[1:4]) / scale * FPS)
        if a[0] == "A":
            turns.append(max(abs(b[4] - a[4]), abs((b[5] - a[5] + 180) % 360 - 180)) * FPS)
    jerk = max(abs(b - a) for a, b in zip(steps, steps[1:]))
    walk = shot.get("hero", {}).get("walk")
    if walk and shot["camera"]["kind"] == "follow":
        x, y = shot["hero"]["at"][:2]
        swing = abs((math.degrees(math.atan2(walk[0][0] - x, walk[0][1] - y)) - shot["hero"]["yaw"] + 180) % 360 - 180)
        if swing > 12:
            wrong.append(f"he turns {swing:.0f} degrees to his first point and the camera with him")
    if max(steps) > LIMITS["speed"]:
        wrong.append(f"the camera flies {max(steps):.0f} m/s")
    if turns and max(turns) > LIMITS["turn"]:
        wrong.append(f"the view turns {max(turns):.0f} degrees a second")
    if jerk > LIMITS["jerk"]:
        wrong.append(f"a jerk of {jerk:.1f} m/s between two frames")
    moves = drift(rows)
    if shot["camera"]["kind"] == "pan" and max(moves) > CALM:
        wrong.append(f"the picture drifts {max(moves):.1f} % of its width a second, his measure is {CALM}")
    if any(not 0.05 <= r[-1] <= 1 for r in rows):
        wrong.append("the speed of the world leaves 0.05 to 1")
    if any(not 20 <= r[-2] <= 110 for r in rows):
        wrong.append("the lens leaves 20 to 110 degrees")
    world = sum(r[-1] for r in rows[lead:lead + frames]) / FPS
    return wrong, {"frames": frames, "way": sum(steps[lead:lead + frames - 1]) / FPS, "fastest": max(steps), "turn": max(turns, default=0), "world": world, "drift": max(moves, default=0)}


def dry(name="all", every=0):
    _, rows = choice()
    bad = 0
    for shot in rows.values() if name == "all" else [rows[name]]:
        if "camera" not in shot:
            print(f"{shot['id']}  a card, {length(shot)} frames")
            continue
        path = track(shot)
        wrong, n = judge(shot, path)
        begin, long = seconds(shot)
        bad += bool(wrong)
        print(f"{shot['id']}  {begin:6.2f} s, {long:.2f} s, {n['frames']:3d} frames  {shot['camera']['kind']:6s} way {n['way']:5.1f} m, fastest {n['fastest']:4.1f} m/s, turn {n['turn']:3.0f} deg/s, drift {n['drift']:4.1f} %/s, "
              f"world {n['world']:.2f} s  {'WRONG: ' + ', '.join(wrong) if wrong else 'ok'}")
        if every:
            print("   frame  " + ("x        y        z     pitch    yaw" if path[0][0] == "A" else "back     side     up    ahead    look up") + "    lens  speed")
            for i in [*range(front(shot), front(shot) + n["frames"], int(every)), front(shot) + n["frames"] - 1]:
                r = path[i]
                print(f"   {i - front(shot):4d} " + " ".join(f"{v:8.1f}" for v in r[1:6]) + f" {r[-2]:6.1f} {r[-1]:6.2f}")
    return 1 if bad else 0


def listing():
    data, rows = choice()
    for key, about in data["launches"].items():
        print(key, "·", about)
        for s in rows.values():
            if s["launch"] == key:
                print("   ", s["id"], s["title"], "·", s["place"], "·", s["status"])


# --- the game ----------------------------------------------------------------------------------------------------------------------------------------------
# Before the loop of the held frames: the track, the camera of our own, the way of the hero. PLACE and WAY are filled in by take().
STAGE = """
 local T={} for line in io.lines("TRACK") do local r={} for w in line:gmatch("%S+") do r[#r+1]=tonumber(w) or w end T[#T+1]=r end
 local way,castat,says=WAY,CAST,SAYS
 local console=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics") local pc=controller() local hero=pc:K2_GetPawn()
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local forward=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
 local cast=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Cast.IA_Game_Combat_Cast")
 local attack=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 local blows,opponent,foe=BLOWS,OPPONENT,nil
 local gaze,ahead={GAZE},pc:GetControlRotation().Yaw
 for _,p in ipairs(opponent and FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then
  local o=p.ActorValuesPairingComponent.ObjectRefComponent if valid(o) and ("%08x"):format(o.FormIDInstance)==opponent then foe=p end end end
 local alive,watched={},{WATCHED}         -- who of the people of this shot still lives. The frame of a death goes into a file beside the track, the cutter wants it
 for _,p in ipairs(#watched>0 and FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then
  local o=p.ActorValuesPairingComponent.ObjectRefComponent for _,w in ipairs(watched) do if valid(o) and ("%08x"):format(o.FormIDInstance)==w then alive[w]=p end end end end
 if not (KompFilmCamera and valid(KompFilmCamera)) then
  local l=hero:K2_GetActorLocation() local place={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=l.X,Y=l.Y,Z=l.Z+200},Scale3D={X=1,Y=1,Z=1}}
  KompFilmCamera=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject("/Script/Engine.CameraActor"),place,1,nil,1)
  gs:FinishSpawningActor(KompFilmCamera,place,1)
  KompFilmCamera.CameraComponent.bConstrainAspectRatio=false
 end
 local pp=KompFilmCamera.CameraComponent.PostProcessSettings local focus=FOCUS
 pp.bOverride_DepthOfFieldFstop=focus~=nil pp.bOverride_DepthOfFieldFocalDistance=focus~=nil
 if focus then pp.DepthOfFieldFocalDistance=focus[1] pp.DepthOfFieldFstop=focus[2] end
 pc:SetViewTargetWithBlend(KompFilmCamera,0,0,0,false)
 local at,yaw,speed,heading=1,pc:GetControlRotation().Yaw,nil,nil
 LAMPS
 local function turnto(a,b,most) local d=(b-a+180)%360-180 return a+math.max(-most,math.min(most,d)) end
 local function each(n)
  local r=T[math.min(n,#T)] if not r or not valid(KompFilmCamera) or not valid(hero) then return end
  if not speed or math.abs(r[9]-speed)>.0005 then speed=r[9] gs:SetGlobalTimeDilation(pc,speed) end
  if wave then wave(n) end if march then march(n) end
  while says[1] and n>=says[1][1] do console:ExecuteConsoleCommand(pc.Player,table.remove(says,1)[2],pc,true) end
  local l=hero:K2_GetActorLocation()
  while way[at] and way[at+1] and (way[at][1]-l.X)^2+(way[at][2]-l.Y)^2<160^2 do at=at+1 end
  local to=way[at]
  if to and (way[at+1] or (to[1]-l.X)^2+(to[2]-l.Y)^2>110^2) and valid(input) and valid(forward) then
   yaw=turnto(yaw,math.deg(math.atan(to[2]-l.Y,to[1]-l.X)),1.6*speed)
   pc:SetControlRotation({Pitch=-4,Yaw=yaw,Roll=0}) input:InjectInputVectorForAction(forward,{X=STRIDE,Y=0,Z=0},{},{})
  end
  if foe and valid(foe) then local t=foe:K2_GetActorLocation() yaw=turnto(yaw,math.deg(math.atan(t.Y-l.Y,t.X-l.X)),6*speed) pc:SetControlRotation({Pitch=-4,Yaw=yaw,Roll=0}) end
  if #gaze>0 then local a,b=gaze[1],gaze[1] for _,g in ipairs(gaze) do if g[1]<=n then a,b=g,g elseif b==a then b=g end end
   local k=b[1]>a[1] and math.max(0,(n-a[1])/(b[1]-a[1])) or 0 k=k*k*(3-2*k)
   pc:SetControlRotation({Pitch=a[2]+(b[2]-a[2])*k,Yaw=ahead+a[3]+(b[3]-a[3])*k,Roll=0}) end
  for w,p in pairs(alive) do if valid(p) and p:IsDead() then alive[w]=nil local f=io.open("OBITUARY","a") if f then f:write(n.." "..w.."\\n") f:close() end end end
  for i,b in ipairs(blows) do if n==b and #watched>0 and not alive[opponent] then blows[i],b=-9,-9 end if n>=b and n<b+4 and valid(input) and valid(attack) then input:InjectInputVectorForAction(attack,{X=1,Y=0,Z=0},{},{}) end end
  if AIM and castat and n<castat+60 then pc:SetControlRotation({Pitch=AIM,Yaw=yaw,Roll=0}) end
  if castat and n>=castat and n<castat+4 and valid(input) and valid(cast) then input:InjectInputVectorForAction(cast,{X=1,Y=0,Z=0},{},{}) end
  local eye,look
  if r[1]=="A" then eye,look={X=r[2],Y=r[3],Z=r[4]},{Pitch=r[5],Yaw=r[6],Roll=0}
  else
   heading=heading and turnto(heading,yaw,.8) or yaw
   local c,s=math.cos(math.rad(heading)),math.sin(math.rad(heading)) local foot=l.Z-FOOT
   eye={X=l.X-c*r[2]*100-s*r[3]*100,Y=l.Y-s*r[2]*100+c*r[3]*100,Z=foot+r[4]*100}
   local a={X=l.X+c*r[5]*100,Y=l.Y+s*r[5]*100,Z=foot+r[6]*100} local x,y,z=a.X-eye.X,a.Y-eye.Y,a.Z-eye.Z
   look={Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0}
  end
  KompFilmCamera:K2_SetActorLocationAndRotation(eye,look,false,{},true) KompFilmCamera.CameraComponent:SetFieldOfView(r[8])
 end
"""
# Every lamp within reach goes out, then each is lit when the wave has come to it: a flash, then its own power. The state follows from the number of the frame alone, so a still can ask
# for any frame. KompLights keeps the power each lamp had, OFF gives it back. Light and flame of one lamp belong to one actor.
WAVE_LUA = """
 local first,perframe,reach,fade=FIRST,PERFRAME,REACH,10
 if not KompLights then
  KompLights={} local by={} local foot=hero:K2_GetActorLocation()
  for _,kind in ipairs({"PointLightComponent","SpotLightComponent"}) do for _,c in ipairs(FindAllOf(kind) or {}) do if valid(c) and c:IsVisible() and c.Intensity>0 and valid(c:GetOwner()) then
   local p=c:K2_GetComponentLocation() local d=math.sqrt((p.X-foot.X)^2+(p.Y-foot.Y)^2+(p.Z-foot.Z)^2)
   if d<reach and not (KEEP and d<250) then
    local own=c:GetOwner():GetFullName() local lamp=by[own] or {d=d<250 and 0 or d,lights={},fires={}}
    if not by[own] then by[own]=lamp KompLights[#KompLights+1]=lamp end lamp.lights[#lamp.lights+1]={c,c.Intensity}
   end end end end
  for _,c in ipairs(FindAllOf("NiagaraComponent") or {}) do if valid(c) and valid(c:GetOwner()) then
   local lamp=by[c:GetOwner():GetFullName()] if lamp then lamp.fires[#lamp.fires+1]=c end end end
 end
 local function wave(n)
  for _,lamp in ipairs(KompLights) do
   local t=(n-first-lamp.d/perframe)/fade
   local k=t<=0 and 0 or t<1 and 2.2*t or t<4 and 2.2-1.2*(t-1)/3 or 1
   if lamp.k~=k then
    for _,l in ipairs(lamp.lights) do if valid(l[1]) then l[1]:SetIntensity(l[2]*k) end end
    if (k>0)~=lamp.burns then lamp.burns=k>0 for _,c in ipairs(lamp.fires) do if valid(c) then c:SetVisibility(lamp.burns,false) end end end
    lamp.k=k
   end
  end
 end
"""
OFF = """
 for _,lamp in ipairs(KompLights or {}) do
  for _,l in ipairs(lamp.lights) do if valid(l[1]) then l[1]:SetIntensity(l[2]) end end
  for _,c in ipairs(lamp.fires) do if valid(c) then c:SetVisibility(true,false) end end
 end KompLights=nil
 StaticFindObject("/Script/Engine.Default__GameplayStatics"):SetGlobalTimeDilation(controller(),1)
 controller():SetViewTargetWithBlend(GameCamera(),0,0,0,false)
 if KompFilmCamera and valid(KompFilmCamera) then KompFilmCamera:K2_DestroyActor() end KompFilmCamera=nil return "the game's own camera"
"""
FOOT = 90       # the middle of the body over the ground, units of Unreal
WHERE = 'local l=controller():K2_GetPawn():K2_GetActorLocation() return ("%.0f %.0f %.0f"):format(l.X,l.Y,l.Z)'
DRAWN = "return tostring(controller():K2_GetPawn().WeaponsPairingComponent:IsWeaponDrawn())"       # fists count too
WITHOUT = """
 local n=0 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do if valid(o) and valid(o:GetOwner()) and o:GetOwner():GetFullName():lower():find(arg,1,true) then
  o:GetOwner():SetActorHiddenInGame(true) n=n+1 end end return n.." hidden with "..arg
"""
# The hour of the sky and the weathers over it with their blend, ATMSubsystem, from film 3
SKY = """
 local a=FindFirstOf("ATMSubsystem") local out={("%.3f"):format(a:GetTime())}
 a.ActiveEvents:ForEach(function(_,v) local i=v:get() if valid(i) then out[#out+1]=("%s:%.2f"):format(i.PresetBase:GetFName():ToString(),i.CachedAlpha) end end) return table.concat(out," ")
"""
ALONE = '''local h=controller():K2_GetPawn() local a=h:K2_GetActorLocation() local n=0
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and p:GetFullName()~=h:GetFullName() then local l=p:K2_GetActorLocation()
  if math.sqrt((l.X-a.X)^2+(l.Y-a.Y)^2)<tonumber(arg)*100 then p:SetActorHiddenInGame(true) n=n+1 end end end return n.." hidden"'''
GANG = 'local n=0 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent if valid(o) and arg:find(("%08x"):format(o.FormIDInstance)) and not p:IsDead() then n=n+1 end end end return tostring(n)'
# The great moon at a place of the sky, azimuth and height in degrees, the order of film 3, plan 95. Its light does not follow the disc.
MOON = """
 local a=FindFirstOf("BP_Moon_Masser_C") local m=a.Masser local p=a:K2_GetActorLocation() local t,e,r=math.rad(AZIMUTH-90),math.rad(HEIGHT),25000000
 m:K2_SetWorldLocation({X=p.X+r*math.cos(e)*math.cos(t),Y=p.Y+r*math.cos(e)*math.sin(t),Z=p.Z+r*math.sin(e)},false,{},true) return "the moon stands"
"""
# The aurora as Nikolai chose it for the stone of the Tower, plan 95, scene tower4kE. It lives by the game's own clock, so it is asked for right before the take.
AURORA = """
 local n=0 for _,a in ipairs(FindAllOf("BP_Aurora_01_C") or {}) do if valid(a) and a:K2_GetActorLocation().X<200000 then
  a["Aurora Night Time Percentage"]=100 a["Aurora Probability Percentage"]=100 a["Aurora Current Probability"]=100 a["Aurora Current Night Time"]=100
  a.NS_Aurora_01:Activate(true) a.Timeline_IN:PlayFromStart() if a.NS_Aurora_01:IsActive() then n=n+1 end end end
 return n.." auroras burn"
"""
# The marched people of a shot: path leads them from point to point by their own legs, walk pushes them in one direction, glide carries them, which Nikolai saw at once and refused.
MARCH = """
 local gang={} for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then
  local o=p.ActorValuesPairingComponent.ObjectRefComponent if valid(o) then gang[("%08x"):format(o.FormIDInstance)]=p end end end
 local rows={ROWS}
 local function march(n)
  local k=math.max(0,(n-FIRST)/LONG)
  for _,r in ipairs(rows) do local p=gang[r[1]] if p and valid(p) then
   if r[2]=="path" then
    local l=p:K2_GetActorLocation() r.at=r.at or 1 r.yaw=r.yaw or p:K2_GetActorRotation().Yaw
    while r.way[r.at] and (r.way[r.at][1]-l.X)^2+(r.way[r.at][2]-l.Y)^2<70^2 do r.at=r.at+1 end
    local to=r.way[r.at] local want=to and math.deg(math.atan(to[2]-l.Y,to[1]-l.X)) or r.yaw
    local d=(want-r.yaw+180)%360-180 r.yaw=r.yaw+math.max(-2,math.min(2,d))
    if to and n>=FIRST-LEAD then p:AddMovementInput({X=math.cos(math.rad(r.yaw)),Y=math.sin(math.rad(r.yaw)),Z=0},r[3],true) p:K2_SetActorRotation({Pitch=0,Yaw=r.yaw,Roll=0},false) end
    if n%10==1 then local f=io.open("NOTE","a") if f then f:write(("%d %s %.0f %.0f %.0f %.0f %d\\n"):format(n,r[1],l.X/1.42875,-l.Y/1.42875,l.Z/1.42875,r.yaw+90,r.at)) f:close() end end
   elseif r[2]=="walk" then p:AddMovementInput({X=r[3],Y=r[4],Z=0},r[5],true)
   else p:K2_SetActorLocation({X=r[3]+(r[6]-r[3])*k,Y=r[4]+(r[7]-r[4])*k,Z=r[5]+(r[8]-r[5])*k+90},false,{},true) end end end
 end
"""


def lua(shot, trackfile):
    """The Lua that stands before the loop of the held frames."""
    hero = shot["hero"]
    way = ",".join("{%.1f,%.1f}" % (x * UNREAL, -y * UNREAL) for x, y in hero.get("walk", []))
    # hero.aim: the height of his look in degrees until the ball has left, without it the great fire goes into the floor five metres before him, takes s10_01 and s10_02
    cast = front(shot) + 1 - hero.get("lead", CAST) + round(hero["cast"] * length(shot)) if "cast" in hero else "nil"      # hero.cast: when the spell leaves the hand, a part of the shot
    said = sorted((front(shot) + 1 + round(part * length(shot)), line) for part, line in shot.get("say", []))      # say: [part of the shot, line of the console], @1 @2 @3 are the mages
    says = "{" + ",".join("{%d,%s}" % (n, json.dumps(line)) for n, line in said) + "}"
    # hero.strike: the parts of the shot at which the key of the blow goes down for four frames. hero.face: the number of the person he keeps his eyes on, 1 is the first of `people`
    blows = "{" + ",".join(str(front(shot) + 1 + round(part * length(shot))) for part in hero.get("strike", [])) + "}"
    # hero.gaze: [[part of the shot, degrees up, degrees to the right of where he stands], ...], his look between them, eased. Whether head and eyes follow in a close view is NOT-TESTED in the game
    gaze = ",".join("{%d,%.2f,%.2f}" % (front(shot) + 1 + round(part * length(shot)), up, right) for part, up, right in hero.get("gaze", []))
    watched = ",".join(map(json.dumps, shot.get("mages", []))) if "people" in shot else ""
    opponent = json.dumps(shot["mages"][hero["face"] - 1]) if "face" in hero and "mages" in shot else "nil"
    focus = "{%.0f,%.2f}" % (shot["focus"][0] * 100, shot["focus"][1]) if "focus" in shot else "nil"      # focus: [metres to the sharp plane, f-stop]
    lamps = "local wave\n"
    if "wave" in shot:                          # from: the part of the shot at which the hero's own light is lit, speed: metres a second, reach: metres
        w = shot["wave"]            # keep: his own torch burns on. from 9: the lamps stay out for the whole shot
        lamps = (WAVE_LUA.replace("PERFRAME", f"{w['speed'] * 100 / FPS:.2f}").replace("FIRST", str(front(shot) + 1 + round(w["from"] * length(shot)))).replace("REACH", str(w["reach"] * 100)).replace("KEEP", str(w.get("keep", False)).lower()))
    if "march" in shot and "mages" in shot:      # march: [[mage 1 to 3, "walk", yaw, how hard] or [mage, "glide", from, to]], places in units of the game
        rows = []
        for who, how, a, b in shot["march"]:
            if how == "path":                   # [who, "path", how hard 0 to 1, [[x, y], ...]]: he starts walking before the first cut, so the picture opens on a man under way
                rows.append("{%s,\"path\",%.3f,way={%s}}" % (json.dumps(shot["mages"][who - 1]), a, ",".join("{%.1f,%.1f}" % (x * UNREAL, -y * UNREAL) for x, y in b)))
                continue
            here = [math.cos(math.radians(a - 90)), math.sin(math.radians(a - 90)), b] if how == "walk" else [*unreal(a), *unreal(b)]
            rows.append("{%s,%s,%s}" % (json.dumps(shot["mages"][who - 1]), json.dumps(how), ",".join(f"{v:.3f}" for v in here)))
        lamps += "\n" + MARCH.replace("ROWS", ",".join(rows)).replace("FIRST", str(front(shot) + 1)).replace("LONG", str(length(shot))).replace("LEAD", str(front(shot))).replace("NOTE", Path(trackfile).with_name(Path(trackfile).stem + "_people.txt").as_posix())
    else:
        lamps += "\n local march"
    return STAGE.replace("LAMPS", lamps).replace("TRACK", Path(trackfile).as_posix()).replace("WAY", "{" + way + "}").replace("CAST", str(cast)).replace("FOOT", str(FOOT)).replace("SAYS", says).replace("BLOWS", blows).replace("OPPONENT", opponent).replace("WATCHED", watched).replace("GAZE", gaze).replace("OBITUARY", Path(trackfile).with_name(Path(trackfile).stem + "_deaths.txt").as_posix()).replace("STRIDE", str(hero.get("stride", 1))).replace("AIM", str(hero.get("aim", "nil"))).replace("FOCUS", focus)


def named(shot, run):
    """@1 @2 @3 in the lines of a shot become the numbers of the mages this run has placed, mages.json."""
    if "march" not in shot and "face" not in shot.get("hero", {}) and not any("@" in line for _, line in shot.get("say", [])):
        return shot
    mages, out = json.loads((Path(run) / "mages.json").read_text()), []
    for part, line in shot.get("say", []):
        for n, ref in reversed(list(enumerate(mages, 1))):          # @12 before @1
            line = line.replace(f"@{n}", f'"{ref}"')
        assert "@" not in line, line
        out.append([part, line])
    return dict(shot, say=out, mages=mages)


def write(shot, file):
    Path(file).write_text("\n".join(" ".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in row) for row in track(shot)) + "\n", "ascii")


def stand(name):
    """The stand of the coordinator, only imported beside a game."""
    sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
    import komp_film047 as F
    import komp_travel047 as travel
    return travel.Travel(KUMM / ".work/sliders8/runs" / name), F          # where stand.py keeps its runs


# The counter of frames in the corner is a setting of the game, the guard brings his settings back after the run. Particles at 4 of our slider make the rain visibly thicker, coordinator 19.
COUNTER_OFF = 'local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") for _,line in ipairs({"Altar.GraphicsOptions.ShowFPS 0","fx.Niagara.QualityLevel 4"}) do k:ExecuteConsoleCommand(controller(),line,controller(),false) end return "no counter, particles 4"'


def solid(r):
    """Every mesh of the hero without the fade that a near camera or a new thing starts."""
    import komp_rings
    print("solid", r.g.ask(komp_rings.SOLID))


# The windows of a skill that has reached a new mastery, of a new quest and of a message. The game stands still behind them: run f4b lost two takes to «Повышено мастерство: Тяжёлые доспехи».
WINDOW = """
 for _,w in ipairs(FindAllOf("WBP_GenericMenu_Specific_SkillIncrease_C") or {}) do if valid(w) and w:IsVisible() and valid(w.ContinueButton) then
  w.BndEvt__WBP_GenericMenu_Specific_SkillIncrease_ContinueButton_K2Node_ComponentBoundEvent_0_CommonButtonBaseClicked__DelegateSignature(w,w.ContinueButton) return "closed the notice of a skill" end end
 for _,w in ipairs(FindAllOf("WBP_ModernMenu_QuestSkillPopup_C") or {}) do if valid(w) and w:IsVisible() then return "a notice fades" end end
 return "no window"
"""
SKILLS = "heavyarmor lightarmor block blade blunt handtohand armorer athletics acrobatics destruction restoration alteration conjuration illusion mysticism marksman sneak".split()


def open_world(r):
    """Closes what stands over the world. True when nothing was there."""
    first = r.g.ask(WINDOW)
    for _ in range(12):
        if r.g.ask(WINDOW) == "no window":
            break
        time.sleep(1)
    else:
        raise AssertionError("a window stays over the world")
    r.quiet()
    return first == "no window"


def dress(name, robe=None):
    data, _ = shots()
    r, F = stand(name)
    import komp_rings  # its imports know the way to komp-combat
    import cases
    r.god(True)                     # three mages kill him in five seconds, run f4b, and a load menu stands over the world
    r.calm(True)
    print(r.g.ask(OFF), r.g.ask(COUNTER_OFF))
    for _ in range(5):
        seen = r.g.ask(cases.VIEW)
        print("view", seen)
        if int(seen.split()[1]) != 0:
            break
        r.g.press("Actions/IA_Game_Actions_TogglePOV", 1)       # in the view of his own eyes the game hides the body and leaves bow and arm in the air
        time.sleep(1.5)
    else:
        raise AssertionError("the view does not change")
    r.con("player.removeallitems")
    time.sleep(4)
    r.con(*(f"player.setav {skill} 100" for skill in SKILLS))       # no mastery is left to be reached in a fight
    open_world(r)
    for form in [robe or data["wear"]["robe"], *data["wear"]["more"], data["wear"]["torch"]]:
        r.con(f"player.additem {form} 1", f"player.equipitem {form}")
        time.sleep(1)
    time.sleep(2)
    solid(r)
    return 0


def hour(r, target):
    """The hour in steps of 2.5, the last one stands in hour.txt of the run. The steps are caution: what stopped the sky in runs f4c to f4e was a long jump by MOVE, `ready` travels instead."""
    note = r.g.run / "hour.txt"
    now = float(note.read_text()) if note.exists() else target
    while abs(target - now) > 2.5:
        now += 2.5 if target > now else -2.5
        r.con(f"set gamehour to {now}")
        time.sleep(2.5)
    r.con(f"set gamehour to {target}")
    note.write_text(str(target))


def ready(r, F, shot, data, here):
    """The hero at his mark, the hour before the weather, the clock running until the weather has come, then still."""
    r.g.ask(OFF)
    hero = shot["hero"]
    x, y, z = hero["at"]
    if hero.get("unreal"):
        x, y, z = x / UNREAL, -y / UNREAL, z / UNREAL
    place, note = shot.get("cell") or shot["world"], r.g.run / "place.txt"      # the note of the last journey of this run: a second command does not travel again
    sky, wanted = r.g.run / "sky.txt", f"{place} {shot['weather']} {shot['hour']}"     # what stands over this place already. The clock is still, so it stays: a second view here does not wait 20 s for it
    far = 0
    if "world" in shot and note.exists():           # a long jump by MOVE inside one world stopped the sky for the rest of the start, runs f4c, f4d, f4e. A journey does not
        now = [float(v) for v in r.g.ask(WHERE).split()]
        far = math.dist(now[:2], (x * UNREAL, -y * UNREAL)) / 100
    if far > 60 or place != (here or note.exists() and note.read_text("utf-8")):
        note.unlink(missing_ok=True)
        sky.unlink(missing_ok=True)
        r.calm(True)
        r.travel("coc " + shot["cell"] if "cell" in shot else f"player.positionworld {x} {y} {z} {hero['yaw']} {shot['world']}")
        note.write_text(place, "utf-8")
    mark = f"{x * UNREAL:.0f} {-y * UNREAL:.0f} {z * UNREAL + FOOT:.0f} {hero['yaw'] - 90}"
    if r.g.ask(F.MOVE, mark) != "true":
        print("NOT AT HIS MARK, something stands there:", shot["id"])
    time.sleep(1.5)
    off = [abs(float(a) - float(b)) for a, b in zip(r.g.ask(WHERE).split(), mark.split())]
    if max(off[:2]) > 200 or off[2] > 250:        # a jump inside one world can end under land that is not loaded, REMOTE.md
        print("HE IS NOT WHERE HE SHOULD BE, off by", off[:3], "a journey instead")
        assert "cell" not in shot, "no journey back into a cell he is in"
        sky.unlink(missing_ok=True)
        r.travel(f"player.positionworld {x} {y} {z} {hero['yaw']} {shot['world']}")
        r.g.ask(F.MOVE, mark)
    if hero.get("torch"):           # a torch burns down and is gone: the one of `dress` had left him before the third place of run f4e
        r.con(f"player.unequipitem {data['wear']['torch']}", f"player.additem {data['wear']['torch']} 1", f"player.equipitem {data['wear']['torch']}")
    else:
        r.con(f"player.unequipitem {data['wear']['torch']}")
    bare = r.g.run / "off.txt"      # hero.off: forms he takes off for this view alone, the hood for his face. The next view puts them on again
    before, off = bare.read_text().split() if bare.exists() else [], hero.get("off", [])
    if before != off:
        r.con(*(f"player.equipitem {form}" for form in before if form not in off), *(f"player.unequipitem {form}" for form in off))
        bare.write_text(" ".join(off))
        time.sleep(1.5)
    armed = r.g.run / "arm.txt"     # behind a fight the next view would show him with the bare blade in his hands: it goes away first, then out of his hands
    if "arm" not in hero:           # and near a gate he raises his fists by himself, run f5c: four frames of the key, with one the hands stay as they are, REMOTE.md
        if r.g.ask(DRAWN) == "true":
            r.g.press("Combat/IA_Game_Combat_ReadyItem", 4)
            time.sleep(2)
        if armed.exists():
            r.con(*(f"player.unequipitem {form}" for form in armed.read_text().split()))
            armed.unlink()
    if "arm" in hero:               # the forms of his weapon and shield. He draws before the take: with empty hands the key shuts the channel, so the weapon is asked for first
        r.con(*(line for form in hero["arm"] for line in (f"player.additem {form} 1", f"player.equipitem {form}")))
        time.sleep(1.5)
        if r.g.ask(DRAWN) == "false":
            r.g.press("Combat/IA_Game_Combat_ReadyItem", 4)
            time.sleep(2)
        armed.write_text(" ".join(hero["arm"]))
        print("his weapon is drawn:", r.g.ask(DRAWN))
    if "spell" in hero:
        r.con("player.addspell " + hero["spell"], "SelectPlayerSpell " + hero["spell"])
    stands = sky.exists() and sky.read_text("utf-8") == wanted
    if not stands:                  # `set gamehour` puts a storm out even when it names the hour that is there, run f5c, 20:46
        hour(r, shot["hour"])
    if stands:
        print("the sky stands already:", wanted, "·", r.g.ask(SKY))
    elif "settle" in shot:          # the storm over Kvatch needs hours of the game to come, plan 95: `set timescale to 600`. The hour runs away meanwhile and is set again
        # A weather is an event of the clock: an hour set back before its beginning puts it out, alpha 0.00, run f5c. So the hour goes back first and runs up to the shot
        r.con(f"set gamehour to {shot['hour'] - 1.5}")
        time.sleep(2)
        r.con(f"fw {data['weather'][shot['weather']]} 1", f"set timescale to {shot['settle']}")
        for _ in range(40):
            time.sleep(1)
            if float(r.g.ask(SKY).split()[0]) >= shot["hour"]:
                break
        r.con("set timescale to 0")
        time.sleep(3)
        print("the sky:", r.g.ask(SKY))
    else:
        r.con("set timescale to 10", "fw " + data["weather"][shot["weather"]])
        time.sleep(18)
        r.con("set timescale to 0")
    sky.write_text(wanted, "utf-8")
    r.g.ask('FindFirstOf("VAltarHud"):GetPrimaryGameLayout().GameStack:SetRenderOpacity(0) return "clean"')
    if "without" in shot:           # things with this word in the name of their class are hidden, the butterflies of the pier. NOT-TESTED in the game
        print(r.g.ask(WITHOUT, shot["without"].lower()))
    if "alone" in shot:             # metres: passers-by within them are hidden for this start, they would argue with him for the eye
        print(r.g.ask(ALONE, str(shot["alone"])))
    if shot.get("aurora"):
        print(r.g.ask(AURORA))
        time.sleep(8)                           # it fades in
    if "moon" in shot:
        print(r.g.ask(MOON.replace("AZIMUTH", str(shot["moon"][0])).replace("HEIGHT", str(shot["moon"][1]))))
    solid(r)
    open_world(r)
    return place


def look(name, *ids):
    data, rows = choice()
    r, F = stand(name)
    print("rays", r.g.ask(F.CVARS, " ".join(RAYS)))
    here = None
    for word in ",".join(ids).split(","):
        word, _, weather = word.partition(":")
        key, _, hour = word.partition("@")
        shot = dict(rows[key], **({"hour": float(hour)} if hour else {}), **({"weather": weather} if weather else {}))
        mark = "".join("_" + v for v in (hour, weather) if v)
        here = ready(r, F, shot, data, here)
        path = track(shot)
        marks = [front(shot), (front(shot) + len(path) - HANDLE) // 2, len(path) - HANDLE - 1]
        views = [(label, path[at], at) for label, at in zip("abc", marks)]
        for n, camera in enumerate(shot.get("scout", []), 1):
            views.append((f"other{n}", track(dict(shot, camera=camera))[marks[1]], marks[1]))
        file = r.g.run / f"look_{shot['id']}.txt"
        for label, view, at in views:
            file.write_text((" ".join(map(str, view)) + "\n") * (at + 1), "ascii")
            still = {k: v for k, v in shot.items() if k not in ("say", "march")} | {"hero": {k: v for k, v in shot["hero"].items() if k not in ("walk", "cast", "strike", "face")}}
            print(shot["id"], label, r.g.ask(lua(still, file) + f' each({at + 1}) return "stands"'))
            time.sleep(2.5)
            r.g.still(f"look_{shot['id']}{mark}_{label}", 1280)
    print(r.g.ask(OFF))
    return 0


def following(shot_id):
    """The number after the highest one. Refused takes are deleted, so a count of the files gives a number that is taken."""
    known = [int(m[1]) for m in (re.fullmatch(re.escape(shot_id) + r"_(\d+)", p.stem) for p in TAKES.glob(shot_id + "_*.mp4")) if m]
    return f"{max(known, default=0) + 1:02d}"


def take(name, shot_id, label=None):
    data, rows = choice()
    shot = rows[shot_id]
    wrong, _ = judge(shot, track(shot))
    assert not wrong, wrong
    r, F = stand(name)
    said = r.g.ask(F.CVARS, " ".join(RAYS))
    assert said.split() == [f"{n}=1" for n in RAYS], "no take without the rays: " + said
    target = TAKES / f"{shot_id}_{label or following(shot_id)}.mp4"
    assert not target.exists(), target
    shot = named(shot, r.g.run)
    ready(r, F, shot, data, None)
    if "mages" in shot:
        assert r.g.ask(GANG, " ".join(shot["mages"])) == str(len(shot["mages"])), "the mages of mages.json are not here alive, mages.py put first"
    if any("timescale" in line for _, line in shot.get("say", [])):      # the clock runs in this take, the sky behind it is another one
        (r.g.run / "sky.txt").unlink(missing_ok=True)
    file = r.g.run / f"track_{target.stem}.txt"
    write(shot, file)
    if shot.get("alive"):                       # seconds the world lives before the first frame: nobody stands there switched off, [OWNER] 27 December 2026 18:01, remark 9
        r.calm(False)
        time.sleep(shot["alive"])
    try:
        frames = shoot(r.g, F.menu_film.F, lua(shot, file), len(track(shot)), target)
    finally:
        print(r.g.ask(OFF))
    spoiled = "" if open_world(r) else "REJECTED, a window of the game stood over the world"
    print(spoiled or "no window came during the take")
    deaths = file.with_name(file.stem + "_deaths.txt")
    if deaths.exists():         # counted from the first frame between the cuts, the handle is not in it
        print("DEATHS", "; ".join(f"frame {int(n) - 1 - front(shot)} of the shot, {int(n) - 1} of the file, person {shot['mages'].index(ref) + 1}" for n, ref in map(str.split, deaths.read_text().splitlines())))
    target.with_suffix(".json").write_text(json.dumps({"shot": shot, "frames": frames, "rays": said, "verdict": spoiled}, indent=1, ensure_ascii=False), "utf-8")
    print(proofs(target, frames, front(shot)))
    return 0


def shoot(g, film, before, frames, target):
    """The loop of komp-mods045/film.py with a target of its own, that one writes beside the run on D."""
    held = film.held
    counter = g.run / "counter.txt"
    done = Path(str(counter) + ".done")
    counter.write_text("0 0 end")
    done.write_text("0")
    picture = held.Window(g.pid)
    # A take for the film loses nothing: at -cq 14 the key frame of the coder pulsed every 250 frames in the dark stone of the Tower, 0.50 against 0.19, coordinator 25 saw it on 27 December
    small = os.environ.get("FILM_SMALL")        # the height of a trial take, 1080. A take for the film goes without it, in 4K
    encoder = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{picture.w}x{picture.t}", "-r", str(FPS), "-i", "pipe:0",
                        "-vf", (f"scale=-2:{small}:flags=lanczos," if small else "") + "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "hevc_nvenc", "-preset", "p5", *(("-cq", "14", "-b:v", "0") if small else ("-tune", "lossless")), "-pix_fmt", "yuv420p", *BT709, str(target)], stdin=sp.PIPE, creationflags=sp.CREATE_NO_WINDOW)

    def shown():
        for _ in range(200):
            words = counter.read_text().split()
            if len(words) == 3:
                return int(words[0])
            time.sleep(.002)
        raise SystemExit("no counter")
    g.ask(before + film.STEPS.replace("EACH", "").replace("COUNTER", counter.as_posix()), f"{frames + 3} {held.HOLD} 0")
    last, taken, begin = 0, 0, time.time()
    try:
        while taken < frames:
            n = shown()
            if n == last:
                assert time.time() - begin < 90 + frames * held.HOLD * 4, "the game does not go on"
                time.sleep(.004)
                continue
            assert n == last + 1, f"lost a frame: {last} to {n}"
            time.sleep(.08)
            raw = picture.grab()
            assert shown() in (n, n + 1), "the copy took longer than the frame"
            encoder.stdin.write(raw)
            taken, last = taken + 1, n
            done.write_text(str(n))
    except BaseException:
        done.write_text("999999")
        g.lua(held.HALT)
        encoder.kill()
        raise
    done.write_text("999999")
    time.sleep(2)
    encoder.stdin.close()
    assert encoder.wait() == 0
    print("take", target.name, "frames", taken, "shot in", round(time.time() - begin), "s")
    return taken


def proofs(target, frames, lead):
    """First, middle and last frame between the cuts in full size and a sheet of twelve, webp beside the take."""
    marks = (lead, (lead + frames - HANDLE) // 2, frames - HANDLE - 1)
    pick = "+".join(f"eq(n\\,{n})" for n in marks)
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", str(target), "-vf", f"select='{pick}'", "-fps_mode", "vfr", "-c:v", "libwebp", "-quality", "88", str(target.with_suffix("")) + "_%d.webp"], check=True)
    step = max(1, (frames - lead - HANDLE) // 12)
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", str(target), "-vf", f"select='gte(n\\,{lead})*not(mod(n-{lead}\\,{step}))',scale=960:-1,tile=4x3", "-frames:v", "1", "-c:v", "libwebp",
            "-quality", "85", str(target.with_suffix("")) + "_sheet.webp"], check=True)
    return "proofs beside " + str(target)


# One spell in one flight at two speeds. n: the frame, k: frames since the projectile was seen. The answer lies in LOG: k, place, speed of the world.
PROBE = """
 local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics") local pc=controller()
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local cast=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Cast.IA_Game_Combat_Cast")
 local ball,born,rows,speed,names=nil,nil,{},1,{}
 local function pace(v) if v~=speed then speed=v gs:SetGlobalTimeDilation(pc,v) end end
 local function each(n)
  if n>=5 and n<9 and valid(input) and valid(cast) then input:InjectInputVectorForAction(cast,{X=1,Y=0,Z=0},{},{}) end
  if not ball then for _,o in ipairs(FindAllOf("VMagicSpellVFXBlueprint") or {}) do if valid(o) then
   local name=o:GetFullName() names[name:match("^%S+")]=true if name:find("Projectile") then ball,born=o,n end end end end
  if ball and rows then
   local k=n-born pace((k>=10 and k<40) and .1 or 1)
   if valid(ball) and k<=60 then local p=ball:K2_GetActorLocation() rows[#rows+1]=("%d %.2f %.2f %.2f %.3f"):format(k,p.X,p.Y,p.Z,speed) end
  end
  if rows and (n>=FRAMES or ball and (not valid(ball) or n-born>60)) then pace(1)
   local f=io.open("LOG","w") for name in pairs(names) do f:write("# "..name.."\\n") end f:write(table.concat(rows,"\\n").."\\n") f:close() rows=nil end
 end
"""


def verdict(text):
    """The way of the projectile per frame at a tenth of the speed against its way at full speed. The frame of a change belongs to neither."""
    rows = [list(map(float, line.split())) for line in text.splitlines() if line and line[0] != "#"]
    ways = {int(b[0]): math.dist(a[1:4], b[1:4]) for a, b in zip(rows, rows[1:])}
    fast, slow = [w for k, w in ways.items() if 2 <= k <= 10], [w for k, w in ways.items() if 13 <= k <= 40]
    if len(fast) < 5 or len(slow) < 10:
        return False, f"the flight is too short: {len(fast)} fast frames, {len(slow)} slow ones"
    a, b = sorted(fast)[len(fast) // 2], sorted(slow)[len(slow) // 2]
    if a < 1:
        return False, "the thing with the light does not move, another object flies"
    return .08 <= b / a <= .12, f"{a:.1f} units a frame at full speed, {b:.1f} at a tenth, ratio {b / a:.3f}"


def probe(name, spell="000A97DF"):
    """A weak ball of fire up over the water, so that nothing stands in its way."""
    r, F = stand(name)
    print("rays", r.g.ask(F.CVARS, " ".join(RAYS)))
    r.con("player.addspell " + spell, "SelectPlayerSpell " + spell)
    r.g.ask("controller():SetControlRotation({Pitch=12,Yaw=controller():GetControlRotation().Yaw,Roll=0}) return arg")
    time.sleep(2)
    log, frames = r.g.run / "probe.txt", 200
    log.unlink(missing_ok=True)
    shoot(r.g, F.menu_film.F, PROBE.replace("LOG", log.as_posix()).replace("FRAMES", str(frames)), frames, r.g.run / "probe.mp4")
    good, words = verdict(log.read_text("utf-8"))
    print("PROBE", "pass" if good else "FAIL", words)
    print(log.read_text("utf-8")[:1500])
    return 0 if good else 1


def main(name, what, *rest):
    """The way stand.py calls a script: the name of the run comes first."""
    return {"look": look, "take": take, "probe": probe, "dress": dress}[what](name, *rest)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "dry":
        sys.exit(dry(*sys.argv[2:]))
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        sys.exit(listing())
    if len(sys.argv) > 2 and sys.argv[2] in ("look", "take", "probe", "dress"):
        sys.exit(main(*sys.argv[1:]))
    sys.exit(__doc__)
