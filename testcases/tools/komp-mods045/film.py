"""Clips of an open game for the notes of a release: 60 frames a second, 3840 x 2160, one piece each. The game comes from run.py open.

With the game in front and the real pointer, film from the screen:
  film.py <run> map <label>                                     the pointer goes to the marker beside Chorrol, then to Bravil and clicks. The quests of run.py more_quests and MQ02 have to stand
  film.py <run> compass <label> <hour> <from yaw> <to yaw> <s>  the hero turns at the spot, the quest SQ05 is tracked before

On a hidden desktop too, through komp_hidden.py --join, every frame held and copied as in komp-foliage/film.py, so the motion is counted in frames:
  film.py <run> turn <label> <hour> <from yaw> <to yaw> <s>     the compass clip without the screen
  film.py <run> dolly <label> <s> x,y,z,yaw,pitch x,y,z,yaw,pitch [hour]   the free camera from one point to the other, no hero, no interface
  film.py <run> day <label> <s> x,y,z,yaw,pitch [from hour] [hours]        the free camera stands and the clock of the world runs
  film.py <run> staff <label> <creature> <hour> <yaw> <distance> [x y z]   the staff of run.py keepsakes throws its fire at a creature that comes at the hero
  film.py <run> try <label> <hour> x,y,z,yaw,pitch ...          small stills for the search of a point, nothing is filmed

[OWNER] 24 December 2026 02:28 Minsk · «Картинок и гифок наделаете красивых?» · the list of the clips came from the coordinator, the points were found by eye.
[TESTED: 2026-12-24 · map and compass in English, run e1 · testcases/reports/2026-12-24_komp045_c5_c6.md · turn and staff on a hidden desktop, run r7a, 420 and 360 frames, none lost · dolly and day NOT-TESTED]
"""
import importlib.util
from pathlib import Path
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def foliage():
    """The held frames of komp-foliage. Its film.py asks for a module `run` as ours does, so it is loaded before ours with its own beside it."""
    folder = HERE.parent / "komp-foliage"
    for name, file in (("run", "run.py"), ("held_film", "film.py")):
        spec = importlib.util.spec_from_file_location(name, folder / file)
        made = sys.modules[name] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(made)
    del sys.modules["run"]
    sys.path[:] = [p for p in sys.path if Path(p) != folder]
    return made


held = foliage()
import run  # noqa: E402

CLEAR, FPS = "00038EEE", 60
SWEEP = """
 local a,b,s,p=arg:match("^(%S+) (%S+) (%S+) (%S+)$") a,b,s,p=tonumber(a),tonumber(b),tonumber(s),tonumber(p)
 local pc=controller() local t0=os.clock()
 local function frame()
  if not valid(pc) then return end
  local t=math.min(1,math.max(0,(os.clock()-t0-0.6)/s)) t=t*t*(3-2*t)
  pc:SetControlRotation({Pitch=p,Yaw=a+(b-a)*t,Roll=0})
  if os.clock()-t0<s+3 then ExecuteInGameThreadAfterFrames(1,frame) end
 end
 frame() return "sweep"
"""
# STEPS of komp-foliage/film.py with one more line: `each` runs before a frame is held, n is its number.
STEPS = held.STEPS.replace('  n=n+1\n', '  n=n+1 each(n)\n').replace('local me={} KompFilm=me', 'local me={} KompFilm=me EACH')
assert "each(n)" in STEPS and "EACH" in STEPS, "komp-foliage/film.py has changed its loop"
SOFT = "local function soft(t) t=math.min(1,math.max(0,t)) return t*t*(3-2*t) end "


class Film:
    def __init__(self, name):
        self.r = run.Run(run.WORK / "runs" / name)
        self.g = self.r.g
        self.r.con("Altar.GraphicsOptions.ShowFPS 0", "set timescale to 0")

    # -- the held frames ----------------------------------------------------------------------------------------------------
    def shoot(self, label, seconds, each="local function each(n) end", before=""):
        """komp-foliage/film.py film() without its camera, `each` is Lua for one frame, `before` stands in front of everything."""
        g, frames = self.g, int(float(seconds) * FPS)
        target, counter = g.run / (label + ".mp4"), g.run / "counter.txt"
        assert not target.exists(), label
        counter.write_text("0 0 end")
        done = Path(str(counter) + ".done")
        done.write_text("0")
        picture = held.Window(g.pid)
        encoder = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{picture.w}x{picture.t}",
                            "-r", "60", "-i", "pipe:0", "-c:v", "hevc_nvenc", "-preset", "p5", "-cq", "14", "-b:v", "0", "-pix_fmt", "yuv420p", str(target)],
                           stdin=sp.PIPE, creationflags=sp.CREATE_NO_WINDOW)

        def shown():
            for _ in range(200):
                part = counter.read_text().split()
                if len(part) == 3:
                    return int(part[0])
                time.sleep(.002)
            raise SystemExit("no counter")
        self.g.ask(before + STEPS.replace("EACH", each).replace("COUNTER", counter.as_posix()), f"{frames + 3} {held.HOLD} 0")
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
            done.write_text("999999")
            time.sleep(2)
        except BaseException:
            done.write_text("999999")
            self.g.lua(held.HALT)
            raise
        encoder.stdin.close()
        assert encoder.wait() == 0
        run.session.say("FILM", target.name, "frames", taken, "shot in", round(time.time() - begin), "s")

    def sky(self, hour):
        self.r.con("fw " + CLEAR, f"set gamehour to {hour}")

    def stand(self, point):
        answer = self.r.scene.send("wcam", point.replace(",", " "))
        assert "moved" in answer, answer
        time.sleep(1)
        self.g.ask('for _,c in ipairs(FindAllOf("PlayerCameraManager") or {}) do if valid(c) then pcall(function() c:StopAllCameraShakes(true) end) end end return "still"')

    def dolly(self, label, seconds, a, b, hour=""):
        if hour:
            self.sky(hour)
        self.stand(a)
        time.sleep(4)
        n = float(seconds) * FPS
        self.shoot(label, seconds, SOFT + f"local A,B={{{a}}},{{{b}}} local function each(n) local t=soft((n-20)/{n - 40:.0f}) local v={{}} for i=1,5 do v[i]=A[i]+(B[i]-A[i])*t end "
                   "if valid(KompPhotoCam) then MoveCam(KompPhotoCam,{X=v[1],Y=v[2],Z=v[3]},{Pitch=v[5],Yaw=v[4],Roll=0}) end end")
        self.r.scene.send("wcam", "stop")

    def day(self, label, seconds, point, begin="4", hours="20"):
        """The clock of the world runs through these hours while the film lasts, a frame is 1/60 s of it."""
        self.sky(begin)
        self.stand(point)
        time.sleep(6)
        self.g.console(f"set timescale to {float(hours) * 3600 / float(seconds):.0f}")
        try:
            self.shoot(label, seconds)
        finally:
            self.r.con("set timescale to 0")
            self.r.scene.send("wcam", "stop")

    def turn(self, label, hour, a, b, seconds):
        """The compass at the turn of the hero, without the screen. The quest has to be tracked before, by its marker or by the key ]."""
        self.sky(hour)
        self.r.scene.send("stow")
        self.g.ask("controller():SetControlRotation({Pitch=3,Yaw=tonumber(arg),Roll=0}) return arg", a)
        time.sleep(7)
        n = float(seconds) * FPS
        self.shoot(label, float(seconds) + 2, SOFT + f"local eye=controller() local function each(n) eye:SetControlRotation({{Pitch=3,Yaw={a}+({b}-({a}))*soft((n-30)/{n:.0f}),Roll=0}}) end")
        self.g.still(label + "_end", 3840)

    def staff(self, label, creature, hour, yaw, distance, *place):
        """The hero with the made staff, a creature comes at him, two shots. The interface is out of the picture by the opacity KrinikOblivionHideUI uses, its key needs the screen."""
        S, a = self.r.altars()
        self.sky(hour)
        a.console("player.equipitem " + a.facts["staff"])
        a.drawn()
        a.first_person()
        a.sweep()
        self.r.calm(True)
        if place:
            x, y, z = map(float, place)
            self.g.ask(run.MOVE, f"{x * run.UNREAL:.0f} {-y * run.UNREAL:.0f} {z * run.UNREAL:.0f} {yaw}")
        self.g.ask("controller():SetControlRotation({Pitch=-2,Yaw=tonumber(arg),Roll=0}) return arg", yaw)
        time.sleep(1)
        a.place(creature, int(distance), hold=False)
        print(a.look())
        self.g.ask(HIDE, "0")
        self.r.calm(False)
        from cases import FIND
        aim = ("local input=FindFirstOf('EnhancedInputLocalPlayerSubsystem') local ia=StaticFindObject('/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack') "
               "local function each(n) if not valid(best) then return end local t=best:K2_GetActorLocation() local c=pc.PlayerCameraManager:GetCameraLocation() "
               "local x,y,z=t.X-c.X,t.Y-c.Y,t.Z+10-c.Z local want={Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0} "
               "if n<200 then pc:SetControlRotation(want) end "
               "if (n>=70 and n<=76) or (n>=190 and n<=196) then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end end")
        # FIND of komp-combat reads its target from arg, here arg belongs to the frames
        find = "local pc,best do local arg='" + a.state["target"] + " x x' " + FIND.replace("local pc", "pc").replace(" local best", " ") + " end "
        try:
            self.shoot(label, 6, aim, find)
        finally:
            self.g.ask(HIDE, "1")
            self.r.calm(True)
        print(a.look())

    def tries(self, label, hour, *points):
        self.sky(hour)
        time.sleep(2)
        for n, point in enumerate(points):
            self.stand(point)
            time.sleep(1)
            self.g.still(f"{label}_{n}", 1280)
        self.r.scene.send("wcam", "stop")

    # -- the screen and the real pointer ----------------------------------------------------------------------------------------
    def glide(self, a, b, seconds):
        """The real pointer from a to b, soft at both ends."""
        steps, begun = max(2, int(seconds * 90)), time.perf_counter()
        for i in range(steps + 1):
            t = i / steps
            t = t * t * (3 - 2 * t)
            self.g.hover(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            time.sleep(max(0, begun + seconds * (i + 1) / steps - time.perf_counter()))

    def map(self, label):
        from komp_live import user
        start, chorrol, bravil = (1500, 1150), (944, 664), (1982, 1694)
        self.r.map(label + "_open")
        self.g.hover(*start)
        time.sleep(.6)
        film = self.g.record(label, 9)
        time.sleep(1.2)
        self.glide(start, chorrol, 1.1)
        time.sleep(1.5)
        self.glide(chorrol, bravil, 1.4)
        time.sleep(1.4)
        user.mouse_event(2, 0, 0, 0, 0)
        time.sleep(.07)
        user.mouse_event(4, 0, 0, 0, 0)
        film.wait(30)
        self.g.still(label + "_end", 3840)
        self.r.close()

    def compass(self, label, hour, a, b, seconds):
        self.sky(hour)
        self.r.scene.send("stow")
        self.r.markers_log()
        for _ in range(9):
            self.g.key(0xDD)
            time.sleep(.5)
            if any("now SQ05" in x for x in self.r.markers_log()):
                break
        time.sleep(8)       # the message of the quest goes
        self.g.ask("controller():SetControlRotation({Pitch=3,Yaw=tonumber(arg),Roll=0}) return arg", a)
        time.sleep(1)
        film = self.g.record(label, int(float(seconds)) + 3)
        time.sleep(.8)
        self.g.ask(SWEEP, f"{a} {b} {seconds} 3")
        film.wait(40)
        self.g.still(label + "_end", 3840)


# The opacity of the gameplay layer, as KrinikOblivionHideUI sets it. Its key needs the screen.
HIDE = """
 local layer=FindFirstOf("VAltarHud"):GetPrimaryGameLayout().GameStack layer:SetRenderOpacity(tonumber(arg)) return "opacity "..layer:GetRenderOpacity()
"""


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    name, what, *rest = sys.argv[1:]
    getattr(Film(name), {"try": "tries"}.get(what, what))(*rest)
