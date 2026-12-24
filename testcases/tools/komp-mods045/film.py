"""Clips of an open game for the notes of a release: 60 frames a second, 3840 x 2160, one piece each, the game in front. The game comes from run.py open.

  film.py <run> map <label>                                     the pointer goes to the marker beside Chorrol, then to Bravil and clicks. The quests of run.py more_quests and MQ02 have to stand
  film.py <run> compass <label> <hour> <from yaw> <to yaw> <s>  the hero turns at the spot, the quest SQ05 is tracked before
  film.py <run> dolly <label> <s> x,y,z,yaw,pitch x,y,z,yaw,pitch [hour]   the free camera from one point to the other, no hero, no interface
  film.py <run> day <label> <s> x,y,z,yaw,pitch [from hour] [hours]        the free camera stands and the clock runs
  film.py <run> try <label> <hour> x,y,z,yaw,pitch ...           small stills for the search of a point, nothing is filmed

[OWNER] 24 December 2026 02:28 Minsk · «Картинок и гифок наделаете красивых?» · the list of the clips came from the coordinator, the points were found by eye.
The clip of a staff needs a made staff and an enemy, it is a step of its own: staff() below. [TESTED: 2026-12-24 · map and compass in English, run e1 · testcases/reports/2026-12-24_komp045_c5_c6.md · dolly, day and staff NOT-TESTED]
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run  # noqa: E402

CLEAR = "00038EEE"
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
# Between two points on game frames, soft at both ends. The photo camera of wcam has to stand already.
DOLLY = """
 local v={} for n in arg:gmatch("[^ ,]+") do v[#v+1]=tonumber(n) end
 local s,t0=v[1],os.clock()
 local function frame()
  if not valid(KompPhotoCam) then return end
  local t=math.min(1,math.max(0,(os.clock()-t0-0.4)/s)) t=t*t*(3-2*t)
  local function at(i) return v[1+i]+(v[6+i]-v[1+i])*t end
  MoveCam(KompPhotoCam,{X=at(1),Y=at(2),Z=at(3)},{Pitch=at(5),Yaw=at(4),Roll=0})
  if os.clock()-t0<s+2 then ExecuteInGameThreadAfterFrames(1,frame) end
 end
 frame() return "moving"
"""


class Film:
    def __init__(self, name):
        self.r = run.Run(run.WORK / "runs" / name)
        self.g = self.r.g
        self.r.con("Altar.GraphicsOptions.ShowFPS 0", "set timescale to 0")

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

    def sky(self, hour):
        self.r.con("fw " + CLEAR, f"set gamehour to {hour}")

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

    def stand(self, point):
        answer = self.r.scene.send("wcam", point.replace(",", " "))
        assert "moved" in answer, answer

    def dolly(self, label, seconds, a, b, hour=""):
        if hour:
            self.sky(hour)
        self.stand(a)
        time.sleep(4)
        film = self.g.record(label, int(float(seconds)) + 1)
        time.sleep(.5)
        self.g.ask(DOLLY, f"{seconds} {a} {b}")
        film.wait(40)
        self.r.scene.send("wcam", "stop")

    def day(self, label, seconds, point, begin="4", hours="20"):
        """The clock of the game: one second of ours is timescale seconds of the world."""
        self.sky(begin)
        self.stand(point)
        time.sleep(5)
        film = self.g.record(label, int(float(seconds)) + 1)
        time.sleep(.6)
        self.g.console(f"set timescale to {float(hours) * 3600 / float(seconds):.0f}")
        film.wait(60)
        self.r.con("set timescale to 0")
        self.r.scene.send("wcam", "stop")

    def tries(self, label, hour, *points):
        self.sky(hour)
        time.sleep(2)
        for n, point in enumerate(points):
            self.stand(point)
            time.sleep(1.5)
            self.g.still(f"{label}_{n}", 1280)
        self.r.scene.send("wcam", "stop")

    def staff(self, label, creature, hour, x, y, z, yaw, distance="900", wait="1.6"):
        """The staff in the hand of the hero throws its fire at a creature that comes at him. x y z yaw: the hero, game units. The interface is hidden by the key of the pack."""
        S, a = self.r.altars()
        self.sky(hour)
        a.console("player.equipitem " + a.facts["staff"])
        a.drawn()
        a.first_person()
        a.sweep()
        self.r.scene.send("draw")
        self.r.calm(True)
        self.g.ask(run.MOVE, f"{float(x) * run.UNREAL:.0f} {-float(y) * run.UNREAL:.0f} {float(z) * run.UNREAL:.0f} {yaw}")
        time.sleep(1)
        a.place(creature, int(distance), hold=False)
        self.g.key(0x2E)        # KrinikOblivionHideUI
        time.sleep(1)
        film = self.g.record(label, 7)
        time.sleep(.6)
        self.r.calm(False)
        time.sleep(float(wait))
        a.track("body", "Combat/IA_Game_Combat_Attack", 10, 20, 90)
        time.sleep(1.9)
        a.track("body", "Combat/IA_Game_Combat_Attack", 10, 20, 90)
        film.wait(30)
        self.g.key(0x2E)
        self.r.calm(True)
        print(a.look())


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    name, what, *rest = sys.argv[1:]
    getattr(Film(name), {"try": "tries"}.get(what, what))(*rest)
