"""The films for the notes of 0.4.7, one command for each scene, on the hidden desktop, with the camera of the player. [NOT-TESTED in the game]

  komp_film047.py list                                   the scenes, what each one shows, what it needs installed, its journeys
  komp_film047.py look <scene>[,<scene>...] <lock name>  the same way of the hero with small stills instead of a film: to choose the place and the hour by eye, before the film
  komp_film047.py film <scene>[,<scene>...] <lock name>  films of eight to twenty seconds. The caller holds the lock, the trial pack of 0.4.7 is installed, the game is closed
  komp_film047.py check                                  no game: the Lua of this file is parsed, the scenes are counted

`film` first asks the running game for r.Lumen.Reflections.Allow and r.Lumen.HardwareRayTracing. Both have to be 1, else it takes nothing and ends red: pictures for the notes come from his
own build with the water by rays, house rule 4. `look` goes on any build, its stills are called trial_. Exit code: 0 taken, 1 a scene failed or no rays, 2 no result.

Several scenes share one start while they need four journeys at most. Results: .work/film047/<run>/<scene>.mp4 and <scene>_sheet.webp, nine frames of it for the eye. A piece for the notes is
cut by komp_release_clip.py, the line for it is printed behind each film, then the chosen ones go to github/docs/releases/media/0.4.7.

What makes a frame good, researches/oblivion/KOMP_RELEASE_NOTES.md: a wide view, people who live, nothing of the stand. So the combat AI alone is held (`tcai`), everybody walks and talks. The
hero is not put anywhere while the film runs, he walks: the points are those of the people of the game (PGRD), read from Oblivion.esm on 25 December 2026, nobody has stood there yet.
The film is a copy of the window in real time, class Tape of komp_menu_film.py, about 25 pictures a second in 1920 x 1080.
"""
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import threading
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_menu_film as menu_film  # noqa: E402  first, its foliage loader wants to be before `run`
import komp_session as session  # noqa: E402
import komp_tour as tour  # noqa: E402
import komp_travel047 as travel  # noqa: E402
import turn  # noqa: E402
from run import BEFORE, MOVE, UNREAL  # noqa: E402

WORK = travel.KUMM / ".work/film047"
DATA = turn.GAME / "OblivionRemastered/Content/Dev/ObvData/Data"
MODS = turn.PAKS
CAMERA = turn.GAME / "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionTweaks/Scripts/KrinikCameraDistance.lua"
# scene: (journeys, the hour, what has to be installed or None, what the player sees)
SCENES = {
    "brew": (0, 12, MODS / "KrinikOblivionTweaks_AlchemyMarks_P.pak", "the alchemy window, the filters with the flowers, two herbs, a potion"),
    "coach": (2, 10, DATA / "BetterCyrodiilTravel.esp", "the coachman of Cheydinhal, his box, then the arrival in the Imperial City"),
    "road": (1, 20, DATA / "Lanterns of Cyrodiil.esp", "a road and a bridge with lanterns at dusk"),
    "inn": (1, 19.5, DATA / "quaintinns.esp", "the way to the Roxey Inn at dusk, its garden and lights"),
    "shrine": (1, 11, DATA / "quaintwayshrines.esp", "a wayshrine with the statue at its side by day"),
    "gate": (1, 10, DATA / "CountyGates.esp", "the hero walks along the road by the stone posts with the sign of Chorrol"),
    "posts": (4, 10, DATA / "CountyGates.esp", "case G2, no film for the notes: between the posts of Bravil, Bruma, Cheydinhal and Kvatch, where the paths of the people go"),
    "well": (1, 12, MODS / "KrinikOblivionTweaks_Wells_P.pak", "from the road to the well of the Faregyl Inn and a look down on the water"),
    "camera": (1, 15, CAMERA, "the wheel takes the camera from close behind the hero to far and back while he walks"),
    "arrows": (1, 12, DATA / "KrinikOblivionArrows.esp", "twenty arrows in a target, the last one hits, then he picks some up"),
    "spire": (1, 12, None, "the archmage opens Frostcrag Spire with his key"),
}
# lines to walk, units of Tamriel
ROAD = [(29952, 27904, 504), (29941, 27180, 449), (30328, 27026, 471), (30666, 26908, 549), (31051, 26767, 575), (31345, 26655, 557), (31872, 26459, 449), (32485, 26281, 443), (32842, 26209, 447)]
INN = [(49408, 101120, 3064), (49218, 101471, 3025), (48999, 101870, 3052), (48949, 102189, 3068), (48729, 102495, 3034), (48311, 102768, 3032), (47949, 102962, 3032)]
SHRINE, STATUE = [(49408, 6400, 2184), (49664, 6656, 2104), (49920, 6912, 1960), (50432, 7168, 1736), (50688, 7168, 1704)], (50948, 7408, 2244)
# Chorrol has a stone wall between its posts, nobody walks through. The path of the people, y 75008, goes 3 units beside the post -26717 75005, so the hero takes the line of the road, ROAD 068BC3
GATE = [(-26000, 74735, 7652), (-26250, 74723, 7778), (-26500, 74711, 7825), (-26800, 74697, 7859), (-27100, 74682, 7889), (-27350, 74670, 7880), (-27600, 74658, 7850), (-27900, 74644, 7797)]
SIGN = (-26755, 74941)
# town: (its two posts in CountyGates.esp, the link of PGRD in Oblivion.esm that crosses the line between them). At Bravil a stone wall fills it, at the others the wooden gate of a fence
POSTS = {"Bravil": (((28317, -1927), (28448, -1836)), ((28416, -2304, 3512), (28416, -1792, 3456))),
         "Bruma": (((35283, 108508), (35496, 108414)), ((35328, 108288, 4504), (35584, 108800, 4768))),
         "Cheydinhal": (((93883, 84487), (93779, 84276)), ((93440, 84992, 4632), (93952, 84224, 4752))),
         "Kvatch": (((-174747, -11895), (-174792, -11667)), ((-174336, -12032, 8088), (-174848, -11776, 7992)))}
WELL, WATER = [(22272, -768, 1360), (22528, -256, 1352), (22625, 180, 1327), (22528, 512, 1312)], (22446, 876, 1450)
OPEN = [(23808, 256, 1680), (23282, 525, 1536), (23013, 930, 1376), (22736, 1205, 1380), (22401, 1269, 1382), (21990, 1454, 1404)]
SPIRE_DOOR = (64920, 144482, 39300, 269)                    # before the door, his heading towards it: the game lets him out here with 89
TARGET, HERBS = "00000D45", ("0003365D", "0003365F", "00033678", "00033677")    # TargetHay01 · apple, beef, ginkgo, garlic: the first two share Restore Fatigue
POTION = {"ru": "Восстановление запаса сил", "en": "Restore Fatigue"}
# The hero walks a line by the player's own key, the view turns with him, softly. arg: seconds pitch;x,y;x,y in units of Unreal
WALK = """
 local head,rest=arg:match("^([^;]+);(.+)$") local seconds,pitch=head:match("^(%S+) (%S+)$") seconds,pitch=tonumber(seconds),tonumber(pitch)
 local way={} for x,y in rest:gmatch("(%-?[%d.]+),(%-?[%d.]+)") do way[#way+1]={tonumber(x),tonumber(y)} end
 local pc=controller() local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
 if not valid(input) or not valid(ia) then return "no input" end
 local began,at,yaw=os.clock(),1,pc:GetControlRotation().Yaw
 local function frame()
  if os.clock()-began>seconds or not valid(pc) or not valid(input) then return end
  local l=pc:K2_GetPawn():K2_GetActorLocation()
  while way[at+1] and (way[at][1]-l.X)^2+(way[at][2]-l.Y)^2<160^2 do at=at+1 end
  local to=way[at]
  if way[at+1] or (to[1]-l.X)^2+(to[2]-l.Y)^2>110^2 then
   local turn=(math.deg(math.atan(to[2]-l.Y,to[1]-l.X))-yaw+180)%360-180
   yaw=yaw+math.max(-1.6,math.min(1.6,turn*.05))
   pc:SetControlRotation({Pitch=pitch,Yaw=yaw,Roll=0})
   input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
  end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "walks "..#way.." points"
"""
# The view goes to a direction, softly. arg: seconds yaw pitch
GAZE = """
 local s,yaw,pitch=arg:match("^(%S+) (%S+) (%S+)$") s,yaw,pitch=tonumber(s),tonumber(yaw),tonumber(pitch)
 local pc=controller() local from,began=pc:GetControlRotation(),os.clock()
 local a,b=from.Yaw,(from.Pitch+180)%360-180 local turn=(yaw-a+180)%360-180
 local function frame()
  if not valid(pc) then return end
  local t=math.min(1,(os.clock()-began)/s) local k=t*t*(3-2*t)
  pc:SetControlRotation({Pitch=b+(pitch-b)*k,Yaw=a+turn*k,Roll=0})
  if t<1 then ExecuteInGameThreadAfterFrames(1,frame) end
 end
 frame() return "looks"
"""
# One full draw at a thing that stands still. arg: its number, how far to the side, how high above its foot
SHOOT = """
 local ref,side,up=arg:match("^(%x+) (%S+) (%S+)$") side,up=tonumber(side),tonumber(up)
 local pc,at=controller(),nil
 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then at=o:GetOwner():K2_GetActorLocation() end end
 if not at then return "gone" end
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
 if not valid(input) or not valid(ia) then return "no input" end
 local began=os.clock()
 local function frame()
  local n=(os.clock()-began)*60
  if n>200 or not valid(pc) then return end
  local c=pc.PlayerCameraManager:GetCameraLocation() local x,y,z=at.X-c.X,at.Y-c.Y,at.Z+up-c.Z local d=math.sqrt(x*x+y*y) x,y=x-y/d*side,y+x/d*side
  pc:SetControlRotation({Pitch=math.deg(math.atan(z,d)),Yaw=math.deg(math.atan(y,x)),Roll=0})
  if n>=15 and n<=145 then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "draws"
"""
# The arrow that lies nearest: the view goes there, and Activate picks it up.
PICK = """
 local pc=controller() local c=pc.PlayerCameraManager:GetCameraLocation() local best,near
 for _,a in ipairs(FindAllOf("VAmmunition") or {}) do if valid(a) then local p=a:K2_GetActorLocation() local d=(p.X-c.X)^2+(p.Y-c.Y)^2+(p.Z-c.Z)^2 if not near or d<near then best,near=p,d end end end
 if not best then return "no arrow" end
 local x,y,z=best.X-c.X,best.Y-c.Y,best.Z-c.Z
 pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0}) return ("arrow at %.0f"):format(math.sqrt(near))
"""
ARROWS = 'local n=0 for _,a in ipairs(FindAllOf("VAmmunition") or {}) do if valid(a) then n=n+1 end end return tostring(n)'
FILTERS = 'local p=FindFirstOf("WBP_ModernMenu_AlchemyMenu_C") if not valid(p) then return "no page" end p:ToggleFilterWidget(arg=="open") return arg'
# House rule 4: a picture for the notes is taken with the water by rays, as his own build shows it, never with SSR.
RAYS = ("r.Lumen.Reflections.Allow", "r.Lumen.HardwareRayTracing")
CVARS = """
 local k,out=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"),{}
 for n in arg:gmatch("%S+") do out[#out+1]=n.."="..tostring(k:GetConsoleVariableIntValue(n)) end return table.concat(out," ")
"""
LUA = {"CVARS": CVARS, "WALK": WALK, "GAZE": GAZE, "SHOOT": SHOOT, "PICK": PICK, "ARROWS": ARROWS, "FILTERS": FILTERS}


def yaw_to(a, b):
    """The heading from one place to another, both in units of Tamriel, as the remote wants it."""
    (x, y), (u, v) = travel.unreal(a), travel.unreal(b)
    return math.degrees(math.atan2(v - y, u - x))


def crossed(way, posts):
    """How the hero came past two posts, out of the places he stood at: 'through' between them, 'around' beside them, 'stopped' before them. Units of Tamriel."""
    (ax, ay), (bx, by) = posts
    wide = math.dist(*posts)
    # his place along the line of the posts, 0 at the first and 1 at the second, and his distance from that line
    seen = [(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / wide ** 2, ((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / wide) for x, y in way]
    if seen[0][1] * seen[-1][1] >= 0 or abs(seen[-1][1]) < 40:      # 40 units, half a metre: he himself stands in the line still
        return "stopped"
    at = next(t + (u - t) * a / (a - b) for (t, a), (u, b) in zip(seen, seen[1:]) if a * b <= 0 and a != b)
    return "through" if 0 <= at <= 1 else "around"


class Film(tour.Tour, travel.Travel):
    trial = False

    # -- the picture
    def begin(self):
        self.con("Altar.GraphicsOptions.ShowFPS 0", "tcai", "fw 00038EEE", "player.setav strength 200")
        self.g.keep(calm=True)                      # nobody fights, everybody lives
        self.god(True)

    def rays(self):
        """Asked in the running game before the first film. Without the rays nothing is filmed."""
        said = self.g.ask(CVARS, " ".join(RAYS))
        good = said.split() == [f"{n}=1" for n in RAYS]
        self.check("the water is drawn by rays", good, said, "" if good else "· no film: pictures for the notes are taken with reflections by rays alone, house rule 4. `look` goes on any build")
        return good

    def roll(self, label, seconds, act):
        """The film, or in a trial a small still every second and a half. `act` runs while it is taken."""
        began = time.monotonic()
        if self.trial:
            failed, n = [], 0

            def doing():
                try:
                    act()
                except (Exception, SystemExit) as why:
                    failed.append(why)
            thread = threading.Thread(target=doing, daemon=True)
            thread.start()                          # a still is a copy of the window, the remote belongs to `act` meanwhile
            while thread.is_alive() or time.monotonic() - began < seconds or n < 3:
                self.g.still(f"trial_{label}_{n}", 1280)
                n += 1
                time.sleep(1.2)
            if failed:
                raise failed[0]
            self.say("SEE", label, n, "trial stills of the way, for our eye, not for the notes")
            return
        self.g.ask(menu_film.RESIZE, menu_film.SIZE)
        time.sleep(4)
        path = self.g.run / f"{label}.mp4"
        try:
            with menu_film.Tape(self.g.pid, path):
                began = time.monotonic()
                time.sleep(.6)
                act()
                time.sleep(max(0, seconds - (time.monotonic() - began)))
        finally:
            self.g.ask(menu_film.RESIZE, "3840x2160")
        sheet = path.with_name(f"{label}_sheet.webp")
        subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-i", str(path), "-vf", f"fps=9/{seconds},scale=853:-2,tile=3x3", "-frames:v", "1", "-c:v", "libwebp", "-quality", "88",
                        str(sheet)], check=True, creationflags=subprocess.CREATE_NO_WINDOW)
        self.check(f"{label} is filmed", path.stat().st_size > 1e6 and sheet.exists(), f"{path.stat().st_size / 1e6:.0f} MB")
        self.say("SEE", label, sheet, f"· cut: komp_release_clip.py {path} 0,0,1920,1080 1 {min(8, seconds - 2)} 960 {WORK / (label + '.webp')}")

    # -- the hero
    def arrive(self, line, hour, view=1):
        """He stands at the first point of a line and looks along it, in the view from behind."""
        self.go((*line[0][:2], line[0][2] + 60))
        self.crouch(False)
        self.view(view)
        self.con(f"set gamehour to {hour}", "set timescale to 1")
        self.g.ask("controller():SetIgnoreLookInput(true) controller():SetControlRotation({Pitch=-6,Yaw=tonumber(arg),Roll=0}) return arg", f"{yaw_to(line[0], line[1]):.0f}")
        time.sleep(6)                               # the notices of the journey go, the light settles

    def walk(self, line, seconds, pitch=-5):
        said = self.g.ask(WALK, f"{seconds} {pitch};" + ";".join("{:.0f},{:.0f}".format(*travel.unreal(p)) for p in line[1:]))
        assert said.startswith("walks"), said

    def gaze(self, seconds, yaw, pitch):
        self.g.ask(GAZE, f"{seconds} {yaw:.0f} {pitch}")

    def way(self, label, line, seconds, pitch=-5, last=None):
        """The usual scene: along a line, at its end the view goes to a thing."""
        began = self.here()

        def act():
            self.walk(line, seconds - (3.5 if last else .5), pitch)
            if last:
                time.sleep(seconds - 4.5)
                self.gaze(2.5, yaw_to(line[-1], last), 4)
        self.roll(label, seconds, act)
        gone = math.dist(began, self.here()) / UNREAL
        self.check(f"{label}: the hero has walked", gone > 500, f"{gone:.0f} units of {sum(math.dist(a[:2], b[:2]) for a, b in zip(line, line[1:])):.0f}")

    # -- the scenes
    def road(self, hour):
        self.arrive(ROAD, hour)
        self.way("road", ROAD, 16)

    def inn(self, hour):
        self.arrive(INN, hour)
        self.way("inn", INN, 14, last=(47924, 102949))

    def shrine(self, hour):
        self.arrive(SHRINE, hour)
        self.way("shrine", SHRINE, 12, last=STATUE)

    def gate(self, hour):
        self.arrive(GATE, hour)
        self.way("gate", GATE, 14, pitch=2)
        (ax, ay, _), (bx, by, _), (x, y) = GATE[0], GATE[-1], self.place()
        past = ((x - SIGN[0]) * (bx - ax) + (y - SIGN[1]) * (by - ay)) / math.dist((ax, ay), (bx, by))
        self.check("gate: the hero has come past the sign", past > 250, f"{past:.0f} units behind it")

    def place(self):
        x, y = self.here()
        return x / UNREAL, -y / UNREAL

    def posts(self, hour):
        """The people follow their path and not their eyes. So the hero walks the very link, and the places he comes by say whether he got through, went around or was stopped."""
        for town, (posts, (a, b)) in POSTS.items():
            far = 1 + 300 / math.dist(a[:2], b[:2])
            line, way = [a, b, tuple(p + (q - p) * far for p, q in zip(a, b))], []
            self.arrive(line, hour)

            def act():
                way.append(self.place())
                self.walk(line, 9)
                for _ in range(20):
                    time.sleep(.5)
                    way.append(self.place())
            self.roll("G2_" + town, 9, act)
            how = crossed(way, posts)
            self.check(f"G2 the hero comes through between the posts of {town}", how == "through", how, "· his places", " ".join(f"{x:.0f},{y:.0f}" for x, y in way[::3]))

    def well(self, hour):
        self.arrive(WELL, hour)
        self.way("well_way", WELL, 10, last=WATER)
        x, y = travel.unreal((WATER[0] + 80, WATER[1]))
        self.view(0)
        self.say("INFO", "at the rim:", self.g.ask(MOVE, f"{x:.0f} {y:.0f} {(WATER[2] + 50) * UNREAL:.0f} 180"))
        time.sleep(3)

        def act():
            self.gaze(3, 180, -52)
            time.sleep(4)
            self.gaze(4, 205, -60)
        self.roll("well", 9, act)

    def camera(self, hour):
        from komp_hidden_still import user, window
        self.arrive(OPEN, hour)

        def notches(n, up):
            for _ in range(n):
                user.PostMessageW(window(self.g.pid), 0x020A, ((120 if up else -120) & 0xFFFF) << 16, 540 << 16 | 960)     # as wheel() of komp-camera/run.py
                time.sleep(.22)
        notches(12, True)

        def act():
            self.walk(OPEN, 13)
            time.sleep(1.5)
            notches(16, False)
            time.sleep(2)
            notches(16, True)
        self.roll("camera", 14, act)

    def spire(self, hour):
        x, y, z, heading = SPIRE_DOOR
        self.go((x, y, z))
        self.con("setstage MG18KingofWorms 100")
        self.quiet()
        self.crouch(False)
        self.view(0)
        self.con(f"set gamehour to {hour}")
        self.g.ask("controller():SetIgnoreLookInput(true) controller():SetControlRotation({Pitch=0,Yaw=tonumber(arg),Roll=0}) return arg", str(heading - 90))
        time.sleep(6)

        def act():
            time.sleep(1.5)
            self.g.press("Actions/IA_Game_Actions_Activate", 3)
        self.roll("spire", 9, act)

    def coach(self, hour):
        self.go((112352, 92083, 7300))
        self.crouch(False)
        self.purse(500)
        self.con(f"set gamehour to {hour}")
        self.g.ask("controller():SetIgnoreLookInput(false) return 'on'")
        self.say("INFO", "before", self.g.ask(BEFORE, travel.COACHMAN))
        self.view(0)
        self.g.ask(BEFORE, travel.COACHMAN)
        time.sleep(4)
        sys.path.insert(0, str(HERE / "komp-voices"))
        from king import ANSWER, TALK

        def act():
            time.sleep(1)
            self.g.press("Actions/IA_Game_Actions_Activate", 3)
            time.sleep(3)
            options = dict(x.split("=", 1) for x in self.g.ask(TALK).split("\t")[4].split(" / ") if "=" in x)
            self.g.ask(ANSWER, next(k for k, v in options.items() if v == self.words["travel"]))
            box = self.box()
            time.sleep(3)                           # long enough to read the prices
            self.press(box, self.label("Imperial City", 80))
        self.roll("coach", 16, act)
        time.sleep(50)
        self.check("coach: he has arrived", self.near(travel.ENDS["Imperial City"]) < 600)
        self.crouch(False)
        self.g.ask("controller():SetIgnoreLookInput(true) return 'off'")
        here = float(self.g.ask("return tostring(controller():GetControlRotation().Yaw)"))
        self.roll("coach_arrival", 9, lambda: self.gaze(7, here + 110, -3))

    def brew(self, hour):
        import komp_brew201 as today
        stand = today.Brew.__new__(today.Brew)
        stand.g, stand.bad = self.g, []
        stand.stock()
        for herb, n in zip(HERBS, (*today.COUNTS, 1, 1)):
            self.con(f"player.additem {herb} {n}")
        self.con("player.setav alchemy 5", "tai")   # a stranger who speaks to him now would lie over the window
        time.sleep(5)                               # the notices of the things go

        def act():
            time.sleep(.5)
            stand.open()
            time.sleep(1)
            self.say("INFO", "filters", self.g.ask(FILTERS, "open"))
            time.sleep(4)
            self.g.ask(FILTERS, "shut")
            time.sleep(1)
            stand.fill(HERBS[:2])
            time.sleep(1.5)
            self.g.ask(today.CREATE, POTION[self.language])
        self.roll("brew", 20, act)
        stand.leave()
        self.con("tai")

    def arrows(self, hour):
        self.arrive(OPEN[3:], hour, view=0)
        target = self.g.put(TARGET, 420)
        self.g.ready_up()
        for n in range(19):
            self.g.ask(SHOOT, f"{target} {(n * 7) % 30 - 15} {40 + (n * 11) % 45}")
            time.sleep(4.6)
        lie = int(self.g.ask(ARROWS))
        self.check("arrows: more than the fifteen of the game lie there", lie > 15, lie, "of 19")
        spot = tuple(v / UNREAL for v in map(float, self.g.ask("""
 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then local p=o:GetOwner():K2_GetActorLocation() return p.X.." "..(-p.Y) end end
""", target).split()))

        def act():
            self.g.ask(SHOOT, f"{target} 0 62")
            time.sleep(4.8)
            self.walk([OPEN[3], spot], 3, -8)
            time.sleep(3.2)
            for _ in range(5):
                self.g.ask(PICK)
                time.sleep(.5)
                self.g.press("Actions/IA_Game_Actions_Activate", 2)
                time.sleep(.5)
        self.roll("arrows", 16, act)
        self.check("arrows: he has picked some up", int(self.g.ask(ARROWS)) < lie + 1, self.g.ask(ARROWS), "are left")


def inside(mode, scenes, name):
    folder, language = WORK / name, travel.edition()
    film = None
    try:
        session.start(folder, turn.WHO, turn.SAVES["full", language], language)
        film = Film(folder)
        film.trial = mode == "look"
        film.g.ready()
        film.begin()
        for scene in scenes.split(",") if film.trial or film.rays() else ():
            film.case(scene, lambda s=scene: getattr(film, s)(SCENES[s][1]))
    finally:
        if folder.exists():
            session.stop(folder)
    session.say("RESULT", scenes, "FAILED: " + "; ".join(film.bad) if film and film.bad else "taken, now the eye" if film else "NO RUN")
    sys.exit(1 if not film or film.bad else 0)


def go(mode, scenes, who):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    wanted = scenes.split(",")
    assert set(wanted) <= SCENES.keys(), f"there are {', '.join(SCENES)}"
    lacking = [f"{s}: {SCENES[s][2].name}" for s in wanted if SCENES[s][2] and not SCENES[s][2].exists()]
    assert not lacking, f"the installed pack lacks {lacking}"
    assert sum(SCENES[s][0] for s in wanted) <= 4, "four journeys at most in one start, the memory of the machine ends there"
    assert not session.running(), "a game is open"
    WORK.mkdir(parents=True, exist_ok=True)
    name = f"{mode}_{wanted[0]}_{time.strftime('%H%M')}"
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", mode, scenes, name]).returncode
    text = output.read_text("utf8", "replace")
    code = code if " RESULT " in text else 2
    print("\n".join(x for x in text.splitlines() if re.search(r"(^| )(PASS|FAIL|RESULT|INFO|SEE) |Error|GONE", x)), "\nexit", code, "·", output, flush=True)
    sys.exit(code)


def table():
    for name, (journeys, hour, needs, shows) in SCENES.items():
        here = "nothing to look for, bug 308" if needs is None else needs.name + (" · installed" if needs.exists() else " · NOT installed")
        print(f"{name:8} {journeys} journeys, {hour:g} h · {shows} · needs the trial pack: {here}")


def check():
    """The Lua is parsed by the interpreter of the machine, every scene has its method, no line has a step the hero cannot walk."""
    for name, body in LUA.items():
        done = subprocess.run(["lua", "-"], input=f"assert(load([==[local arg=... {body}]==],'{name}'))", capture_output=True, text=True, encoding="utf8")
        assert not done.returncode, (name, done.stderr)
    assert all(callable(getattr(Film, s, None)) for s in SCENES)
    for name, line in dict(ROAD=ROAD, INN=INN, SHRINE=SHRINE, GATE=GATE, WELL=WELL, OPEN=OPEN).items():
        steps = [(math.dist(a[:2], b[:2]), abs(a[2] - b[2])) for a, b in zip(line, line[1:])]
        assert all(s < 800 and rise < s for s, rise in steps), (name, steps)
        print("PASS", name, f"{sum(s for s, _ in steps):.0f} units, the steepest step {max(r / s for s, r in steps):.2f}")
    print("PASS", len(LUA), "pieces of Lua parse,", len(SCENES), "scenes have their method")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "inside":
        turn.WHO = os.environ["KOMP_LOCK_WHO"]
        inside(*rest)
    elif step in ("look", "film") and len(rest) == 2:
        go(step, *rest)
    elif step in ("list", "check"):
        {"list": table, "check": check}[step]()
    else:
        raise SystemExit(__doc__)
