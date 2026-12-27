"""The stage of film 4: camera, hero and the speed of the world by the number of the frame. The shots stand in shots.json, the bars in bars.json, plan 188.

Without the game:
  stage.py dry <shot | all> [every]        the way of the camera frame by frame, its speed, the clock of the world. Ends red when a shot breaks a limit
  stage.py list                            the launches with their shots

Beside an open game, with the yes of the coordinator and the lock held (stand.py do <run> stage.py ...):
  probe                                    a spell flies ten frames at full speed, thirty at a tenth, then at full speed again: does its way per frame follow
  look <shot>[@hour][:weather][,<shot>...] the hero to the place, three small stills on the way of the camera, then one from each other angle of `scout`. s02@20.5:rain
  take <shot> [name]                       the take in 4K, 60 frames a second, straight to F, with half a second more at both ends, then first, middle and last frame and a sheet

The world runs 1/60 s times its speed for every frame of the film, so slow motion is SetGlobalTimeDilation written before the frame is held. The camera moves by the film and not by
the world. A take is refused while r.Lumen.Reflections.Allow or r.Lumen.HardwareRayTracing is not 1.
[TESTED without the game: test_stage.py, the Lua of a take runs against stand-ins of the engine] [NOT-TESTED in the game]
"""
import json
import math
from pathlib import Path
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent
TOOLS, KUMM = HERE.parent, HERE.parents[2]
TAKES = Path("F:/ai_sandbox/KUMM_TEMP/film4/takes")
FPS, HANDLE = 60, 30                # half a second before and behind the cut
CAST = 79                           # frames from the key of a spell to its projectile, 1.32 s, measured on 20 December, komp-editor/probes/probes51.lua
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
    bars = json.loads((HERE / "bars.json").read_text("utf-8"))[music]["bars"]
    first, count = shot["bars"]
    return bars[first - 1], bars[first - 1 + count] - bars[first - 1]


def length(shot):
    """Frames between the cuts. The longer of the two recordings decides, so one take serves both."""
    return math.ceil(max(seconds(shot, m)[1] for m in ("theme", "live")) * FPS)


def front(shot):
    """Frames before the first cut. A spell that flies at the cut has to be begun 1.32 s earlier."""
    return HANDLE + (CAST if "cast" in shot.get("hero", {}) else 0)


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
    if max(steps) > LIMITS["speed"]:
        wrong.append(f"the camera flies {max(steps):.0f} m/s")
    if turns and max(turns) > LIMITS["turn"]:
        wrong.append(f"the view turns {max(turns):.0f} degrees a second")
    if jerk > LIMITS["jerk"]:
        wrong.append(f"a jerk of {jerk:.1f} m/s between two frames")
    if any(not 0.05 <= r[-1] <= 1 for r in rows):
        wrong.append("the speed of the world leaves 0.05 to 1")
    if any(not 20 <= r[-2] <= 110 for r in rows):
        wrong.append("the lens leaves 20 to 110 degrees")
    world = sum(r[-1] for r in rows[lead:lead + frames]) / FPS
    return wrong, {"frames": frames, "way": sum(steps[lead:lead + frames - 1]) / FPS, "fastest": max(steps), "turn": max(turns, default=0), "world": world}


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
        print(f"{shot['id']}  {begin:6.2f} s, {long:.2f} s, {n['frames']:3d} frames  {shot['camera']['kind']:6s} way {n['way']:5.1f} m, fastest {n['fastest']:4.1f} m/s, turn {n['turn']:3.0f} deg/s, "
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
 local way,castat=WAY,CAST
 local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics") local pc=controller() local hero=pc:K2_GetPawn()
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local forward=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
 local cast=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Cast.IA_Game_Combat_Cast")
 if not (KompFilmCamera and valid(KompFilmCamera)) then
  local l=hero:K2_GetActorLocation() local place={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=l.X,Y=l.Y,Z=l.Z+200},Scale3D={X=1,Y=1,Z=1}}
  KompFilmCamera=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject("/Script/Engine.CameraActor"),place,1,nil,1)
  gs:FinishSpawningActor(KompFilmCamera,place,1)
  KompFilmCamera.CameraComponent.bConstrainAspectRatio=false
 end
 pc:SetViewTargetWithBlend(KompFilmCamera,0,0,0,false)
 local at,yaw,speed,heading=1,pc:GetControlRotation().Yaw,nil,nil
 local function turnto(a,b,most) local d=(b-a+180)%360-180 return a+math.max(-most,math.min(most,d)) end
 local function each(n)
  local r=T[math.min(n,#T)] if not r or not valid(KompFilmCamera) or not valid(hero) then return end
  if not speed or math.abs(r[9]-speed)>.0005 then speed=r[9] gs:SetGlobalTimeDilation(pc,speed) end
  local l=hero:K2_GetActorLocation()
  while way[at] and way[at+1] and (way[at][1]-l.X)^2+(way[at][2]-l.Y)^2<160^2 do at=at+1 end
  local to=way[at]
  if to and (way[at+1] or (to[1]-l.X)^2+(to[2]-l.Y)^2>110^2) and valid(input) and valid(forward) then
   yaw=turnto(yaw,math.deg(math.atan(to[2]-l.Y,to[1]-l.X)),1.6*speed)
   pc:SetControlRotation({Pitch=-4,Yaw=yaw,Roll=0}) input:InjectInputVectorForAction(forward,{X=1,Y=0,Z=0},{},{})
  end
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
OFF = """
 StaticFindObject("/Script/Engine.Default__GameplayStatics"):SetGlobalTimeDilation(controller(),1)
 controller():SetViewTargetWithBlend(GameCamera(),0,0,0,false)
 if KompFilmCamera and valid(KompFilmCamera) then KompFilmCamera:K2_DestroyActor() end KompFilmCamera=nil return "the game's own camera"
"""
FOOT = 90       # the middle of the body over the ground, units of Unreal


def lua(shot, trackfile):
    """The Lua that stands before the loop of the held frames."""
    hero = shot["hero"]
    way = ",".join("{%.1f,%.1f}" % (x * UNREAL, -y * UNREAL) for x, y in hero.get("walk", []))
    cast = front(shot) + 1 - CAST + round(hero["cast"] * length(shot)) if "cast" in hero else "nil"      # hero.cast: when the spell leaves the hand, a part of the shot
    return STAGE.replace("TRACK", Path(trackfile).as_posix()).replace("WAY", "{" + way + "}").replace("CAST", str(cast)).replace("FOOT", str(FOOT))


def write(shot, file):
    Path(file).write_text("\n".join(" ".join(f"{v:.4f}" if isinstance(v, float) else str(v) for v in row) for row in track(shot)) + "\n", "ascii")


def stand(name):
    """The stand of the coordinator, only imported beside a game."""
    sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
    import komp_film047 as F
    import komp_travel047 as travel
    return travel.Travel(KUMM / ".work/sliders8/runs" / name), F          # where stand.py keeps its runs


def ready(r, F, shot, data, here):
    """The hero at his mark, the hour before the weather, the clock running until the weather has come, then still."""
    hero = shot["hero"]
    x, y, z = hero["at"]
    if hero.get("unreal"):
        x, y, z = x / UNREAL, -y / UNREAL, z / UNREAL
    place = shot.get("cell") or shot["world"]
    if place != here:
        r.calm(True)
        r.travel("coc " + shot["cell"] if "cell" in shot else f"player.positionworld {x} {y} {z} {hero['yaw']} {shot['world']}")
    r.g.ask(F.MOVE, f"{x * UNREAL:.0f} {-y * UNREAL:.0f} {z * UNREAL + FOOT:.0f} {hero['yaw'] - 90}")
    worn = [data["wear"]["robe"]] + [data["wear"]["torch"]] * bool(hero.get("torch"))
    for form in worn:
        r.con(f"player.additem {form} 1", f"player.equipitem {form}")
    if "spell" in hero:
        r.con("player.addspell " + hero["spell"], "SelectPlayerSpell " + hero["spell"])
    r.con(f"set gamehour to {shot['hour']}", "set timescale to 10", "fw " + data["weather"][shot["weather"]])
    time.sleep(18)
    r.con("set timescale to 0")
    r.g.ask('FindFirstOf("VAltarHud"):GetPrimaryGameLayout().GameStack:SetRenderOpacity(0) return "clean"')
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
        views = [("a", path[front(shot)]), ("b", path[(front(shot) + len(path) - HANDLE) // 2]), ("c", path[len(path) - HANDLE - 1])]
        for n, camera in enumerate(shot.get("scout", []), 1):
            other = track(dict(shot, camera=camera))
            views.append((f"other{n}", other[len(other) // 2]))
        file = r.g.run / f"look_{shot['id']}.txt"
        for label, view in views:
            file.write_text(" ".join(map(str, view)) + "\n", "ascii")
            still = dict(shot, hero={k: v for k, v in shot["hero"].items() if k not in ("walk", "cast")})
            print(shot["id"], label, r.g.ask(lua(still, file) + ' each(1) return "stands"'))
            time.sleep(2.5)
            r.g.still(f"look_{shot['id']}{mark}_{label}", 1280)
    print(r.g.ask(OFF))
    return 0


def take(name, shot_id, label=None):
    data, rows = choice()
    shot = rows[shot_id]
    wrong, _ = judge(shot, track(shot))
    assert not wrong, wrong
    r, F = stand(name)
    said = r.g.ask(F.CVARS, " ".join(RAYS))
    assert said.split() == [f"{n}=1" for n in RAYS], "no take without the rays: " + said
    number = 1 + len(list(TAKES.glob(shot_id + "_*.mp4")))
    target = TAKES / f"{shot_id}_{label or f'{number:02d}'}.mp4"
    assert not target.exists(), target
    ready(r, F, shot, data, None)
    file = r.g.run / f"track_{target.stem}.txt"
    write(shot, file)
    try:
        frames = shoot(r.g, F.menu_film.F, lua(shot, file), len(track(shot)), target)
    finally:
        print(r.g.ask(OFF))
    target.with_suffix(".json").write_text(json.dumps({"shot": shot, "frames": frames, "rays": said, "verdict": ""}, indent=1, ensure_ascii=False), "utf-8")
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
    encoder = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{picture.w}x{picture.t}", "-r", str(FPS), "-i", "pipe:0",
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "hevc_nvenc", "-preset", "p5", "-cq", "14", "-b:v", "0", "-pix_fmt", "yuv420p", *BT709, str(target)], stdin=sp.PIPE, creationflags=sp.CREATE_NO_WINDOW)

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
    return {"look": look, "take": take, "probe": probe}[what](name, *rest)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "dry":
        sys.exit(dry(*sys.argv[2:]))
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        sys.exit(listing())
    if len(sys.argv) > 2 and sys.argv[2] in ("look", "take", "probe"):
        sys.exit(main(*sys.argv[1:]))
    sys.exit(__doc__)
