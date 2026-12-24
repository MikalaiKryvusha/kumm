"""Films of the menu «Графика» and of a lowered bow for the notes of a release, from the hidden game in real time. On a game that run.py open has left open, behind komp_hidden.py --join.

  komp_menu_film.py <run> try <label> <hour> <x,y,z,yaw> ...      the hero to each point, one small still, for the search of a view. A point `+x,+y,+z,yaw` counts from where he stands
  komp_menu_film.py <run> slider <label> <hour> <x,y,z,yaw> <cvar> <first value> <take s> <let s> <total s> "<from>><to>@<s>-<s> ..."
                                                                  the page is opened, the button pressed, the slider set to its first value, then the film: the whole menu, the slider is taken,
                                                                  goes its ways, is let go, the menu is back. The numbers of the player come back at the end
  komp_menu_film.py <run> bow <label> <hour> <x,y,z,yaw>          the hero draws the bow and lowers it by the key that puts a weapon away

The menu fades by the clock on the wall, so no frame may be held as in film.py. The window is copied as fast as Windows gives it, each copy with its own time, and
the encoder makes 30 frames a second of them. The film says how many copies a second it holds: 25 in a window of 1920 x 1080, 11 at 3840 x 2160, below 18 the motion limps. So the
window is made small for the film, KOMP_FILM_SIZE names another size, and is 3840 x 2160 again behind it.
Then komp_release_clip.py cuts the piece for the notes. [TESTED: 24 December 2026 21:02 · the fog slider at the lake, run filmen, looked at in twelve frames]
"""
import os
from pathlib import Path
import subprocess as sp
import sys
import threading
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import film as F  # noqa: E402  its foliage loader wants to be the first
from komp_further166 import SET, Further  # noqa: E402
from komp_menu166 import BACK, FIND, SIZE as RESIZE  # noqa: E402

SIZE = os.environ.get("KOMP_FILM_SIZE", "1920x1080w")

EVENT = 'row.Slider["BndEvt__WBP_Modern_%s_K2Node_ComponentBoundEvent_%d_OnMouseCapture%sEvent__DelegateSignature"](row.Slider)'
TAKE, LET = EVENT % ("Settings_Slider_Slider", 3, "Begin"), EVENT % ("HorizontalSlider_Slider", 1, "End")
PLAY = FIND + """
 local name,take,let,total,ways=arg:match("^(%S+) (%S+) (%S+) (%S+) (.+)$") take,let,total=tonumber(take),tonumber(let),tonumber(total)
 local row for _,w in ipairs(rows) do if cvar(w)==name then row=w end end
 if not row then return "NO ROW" end
 local b,path=row.Slider.SettingData.ScrollbarValueProperties,{}
 for a,z,s,e in ways:gmatch("([%d.]+)>([%d.]+)@([%d.]+)-([%d.]+)") do path[#path+1]={tonumber(a),tonumber(z),tonumber(s),tonumber(e)} end
 local t0,last,taken,gone,h=os.clock(),nil,false,false,nil
 local function put(x) x=b.MinValue+math.floor((x-b.MinValue)/b.StepSize+.5)*b.StepSize if x~=last then last=x row.Slider.Slider:SetValue(x) row.Slider:HandleOnValueChanged(x) end end
 h=LoopInGameThreadAfterFrames(1,function()
  local t=os.clock()-t0
  if t>total or not valid(row) then CancelDelayedAction(h) return end
  if not taken and t>=take then taken=true TAKE end
  for _,m in ipairs(path) do if t>=m[3] and t<=m[4]+.1 then local k=math.min(1,(t-m[3])/(m[4]-m[3])) k=k*k*(3-2*k) put(m[1]+(m[2]-m[1])*k) end end
  if not gone and t>=let then gone=true LET end
 end)
 return ("plays %d ways, from %.4g to %.4g by %.4g"):format(#path,b.MinValue,b.MaxValue,b.StepSize)
""".replace("TAKE", TAKE).replace("LET", LET)


class Tape:
    """The window of the game in real time, from `with` to its end."""

    def __init__(self, pid, target):
        assert not target.exists(), target
        self.picture, self.target, self.copies, self.over = F.held.Window(pid), target, 0, False
        self.encoder = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-use_wallclock_as_timestamps", "1", "-f", "rawvideo", "-pix_fmt", "bgr0",
                                 "-s", f"{self.picture.w}x{self.picture.t}", "-i", "pipe:0", "-r", "30", "-fps_mode", "cfr", "-c:v", "hevc_nvenc", "-preset", "p5", "-cq", "14", "-b:v", "0",
                                 "-pix_fmt", "yuv420p", str(target)], stdin=sp.PIPE, creationflags=sp.CREATE_NO_WINDOW)
        self.thread = threading.Thread(target=self.run, daemon=True)

    def run(self):
        while not self.over:
            self.encoder.stdin.write(self.picture.grab())
            self.copies += 1

    def __enter__(self):
        self.began = time.time()
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.over = True
        self.thread.join(10)
        seconds = time.time() - self.began
        self.encoder.stdin.close()
        assert self.encoder.wait() == 0, "the encoder has failed"
        rate = self.copies / seconds
        print("PASS" if rate >= 18 else "FAIL", "FILM", self.target.name, f"{self.picture.w}x{self.picture.t}, {seconds:.1f} s, {self.copies} copies, {rate:.0f} a second", flush=True)


class Movie:
    def __init__(self, name):
        self.film = F.Film(name)
        self.g, self.r = self.film.g, self.film.r
        self.r.god(True)
        self.r.calm(True)

    def go(self, hour, point):
        self.film.sky(hour)
        x, y, z, yaw = point.split(",")
        if point.startswith("+"):
            here = self.g.ask(F.run.WHERE).split()
            x, y, z = (str(float(a) + float(b)) for a, b in zip(here, (x, y, z)))
        print("MOVE", self.g.ask(F.run.MOVE, f"{float(x):.0f} {float(y):.0f} {float(z):.0f} {yaw}"))
        self.r.scene.send("stow")
        time.sleep(3)
        self.look(yaw)
        print("AT", self.g.ask(F.run.WHERE), "yaw", yaw, flush=True)

    def look(self, yaw, pitch=-3):
        self.g.ask("controller():SetControlRotation({Pitch=%s,Yaw=tonumber(arg),Roll=0}) return arg" % pitch, yaw)
        time.sleep(1)

    def tries(self, label, hour, *points):
        for n, point in enumerate(points):
            self.go(hour, point)
            time.sleep(2)
            self.g.still(f"{label}_{n}", 1280)

    def slider(self, label, hour, point, cvar, first, take, let, total, ways):
        self.go(hour, point)
        game = Further(self.g.run)
        self.g.ask(RESIZE, SIZE)
        time.sleep(4)
        game.page()
        game.press()
        print("SET", game.lua(SET, f"{cvar} {first}"))
        time.sleep(9)           # the new grass, and the menu is whole again five seconds after a step
        with Tape(self.g.pid, self.g.run / (label + ".mp4")):
            time.sleep(.3)
            print(game.lua(PLAY, f"{cvar} {take} {let} {total} {ways}"))
            time.sleep(float(total) + .3)
        game.lua(BACK)
        time.sleep(1.6)
        game.note("the world after the film", *game.leave())
        self.g.ask(RESIZE, "3840x2160")

    def bow(self, label, hour, point):
        sys.path.insert(0, str(HERE / "komp-combat"))
        from cases import Combat
        import komp_bow_undraw as bow
        game = Combat(self.g.run)
        game.ready_up()
        game.no_idle_camera()
        self.go(hour, point)
        game.ask(bow.TIMELINE, "20 20 .5 2.5")          # the weapon comes out, `stow` had put it away
        self.g.ask(RESIZE, SIZE)
        time.sleep(5)
        with Tape(self.g.pid, self.g.run / (label + ".mp4")):
            time.sleep(.3)
            print(game.ask(bow.TIMELINE, ".4 5 3 6"))
            time.sleep(6.2)
        print("SAID", game.ask(bow.SAID))
        self.g.ask(RESIZE, "3840x2160")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    movie, (what, *rest) = Movie(sys.argv[1]), sys.argv[2:]
    {"try": movie.tries, "slider": movie.slider, "bow": movie.bow}[what](*rest)
