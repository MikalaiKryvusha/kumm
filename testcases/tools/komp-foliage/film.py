"""Films of plants in the wind from a game that no screen shows, every frame of 60 a second, 4K. On the running game of run.py.

  film.py scout <run> <cell>...                     the hero to a cell with a name, six directions, 1600 wide, for choosing a view
  film.py place <run> <x> <y> <z>                   the hero to this place of Oblivion, then its place in Unreal numbers
  film.py clock <run>                               the clock the wind is computed with, seconds of the world
  film.py age <run> <seconds>                       lets the world run 20 times faster until its clock shows this
  film.py day <run> [hour]                          clear sky at this hour, before every film
  film.py film <run> <label> "<x y z yaw pitch>" <frames> [clock]    free camera, the film <label>.mp4 begins at this clock
  film.py cost <run> <label> "<x y z yaw pitch>"    three samples of ten seconds at the same camera, PresentMon

How a film gets its 60 frames a second: the engine counts every frame as 1/60 s (GEngine.FixedFrameRate) and a function of ours holds each one for
HOLD seconds, long enough to be shown and copied. So the picture is that of a machine that makes exactly 60, what DLSS sees too, only the film takes
longer to shoot. Windows gives the copy of a window only when the game looks at its messages, once a frame, measured on 23 December 2026: 0.05 s with
the game running, the rest of the hold with a held one. The counter of the game is read around every copy: a missed frame ends the film.
[TESTED: 2026-12-23 · four films of 300 frames, none lost · testcases/reports/2026-12-23_komp_foliage_wind.md]
"""
import ctypes as ct
import ctypes.wintypes as wt
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from komp_hidden_still import Header, gdi, user, window  # noqa: E402
from komp_live import PRESENTMON, Live, scene  # noqa: E402
from run import RUNS, TURN  # noqa: E402

HOLD = .2
CLOCK = """local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 return ("%.4f"):format(k:GetGameTimeInSeconds(controller()))"""
SPEED = """StaticFindObject("/Script/Engine.Default__GameplayStatics"):SetGlobalTimeDilation(controller(),tonumber(arg)) return "speed "..arg"""
STEPS = """local e=FindFirstOf("GameEngine") local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local pc=controller()
 local total,hold,at=arg:match("(%d+) (%S+) (%S+)") total,hold,at=tonumber(total),tonumber(hold),tonumber(at)
 local kept={e.bUseFixedFrameRate,e.FixedFrameRate} e.FixedFrameRate=60 e.bUseFixedFrameRate=true
 local me={} KompFilm=me local n=0
 local function frame()
  if KompFilm~=me then return end
  if n==0 and k:GetGameTimeInSeconds(pc)<at then ExecuteInGameThreadAfterFrames(1,frame) return end
  n=n+1
  local f=io.open("COUNTER","w") f:write(("%d %.6f end"):format(n,k:GetGameTimeInSeconds(pc))) f:close()
  local t=os.clock()+10 repeat local a=io.open("COUNTER.done") local done=a and tonumber(a:read("*a")) or 0 if a then a:close() end until done>=n-1 or os.clock()>t
  t=os.clock()+hold while os.clock()<t do end
  if n<total then ExecuteInGameThreadAfterFrames(1,frame)
  else e.bUseFixedFrameRate=kept[1] e.FixedFrameRate=kept[2] KompFilm=nil end
 end
 ExecuteInGameThreadAfterFrames(2,frame) return "fixed "..tostring(e.bUseFixedFrameRate).." "..e.FixedFrameRate"""


HALT = """local e=FindFirstOf("GameEngine") KompFilm=nil e.bUseFixedFrameRate=false return 'stopped'"""


class Window:
    """The picture of the game window again and again, without files in between."""

    def __init__(self, pid):
        user.SetProcessDpiAwarenessContext(ct.c_void_p(-4))
        self.h, r = window(pid), wt.RECT()
        user.GetClientRect(self.h, ct.byref(r))
        self.w, self.t = r.right, r.bottom
        self.dc = user.GetWindowDC(self.h)
        self.mem = gdi.CreateCompatibleDC(self.dc)
        self.bmp = gdi.CreateCompatibleBitmap(self.dc, self.w, self.t)
        gdi.SelectObject(self.mem, self.bmp)
        self.head, self.data = Header(40, self.w, -self.t, 1, 32), ct.create_string_buffer(self.w * self.t * 4)

    def grab(self):
        assert user.PrintWindow(self.h, self.mem, 3), "no picture of the window"
        gdi.GetDIBits(self.mem, self.bmp, 0, self.t, self.data, ct.byref(self.head), 0)
        return self.data.raw


def game(name):
    return Live(RUNS / name)


def clock(name):
    return float(game(name).lua(CLOCK).split()[-1])


def scout(name, *cells):
    g = game(name)
    for cell in cells:
        assert scene.send("kcscmd", "coc " + cell) == "OK submitted"
        time.sleep(47)      # the remote refuses commands for 45 s after a travel
        g.no_idle_camera()
        for yaw in range(0, 360, 60):
            place = g.lua(TURN, f"{yaw} 0")
            time.sleep(2.5)
            g.still(f"{cell}_{yaw}", 1600)
        print(cell, place, flush=True)


def place(name, x, y, z):
    g = game(name)
    g.cmd(f"positionworld {x} {y} {z} 0 Tamriel")
    time.sleep(47)
    g.no_idle_camera()
    print(g.lua(TURN, "0 0"))


def age(name, seconds):
    g, wanted = game(name), float(seconds)
    now = float(g.lua(CLOCK).split()[-1])
    if now >= wanted:
        print("the clock shows", now, "already")
        return
    g.lua(SPEED, "20")
    begin = time.time()
    try:
        while now < wanted - 25:
            time.sleep(max(1, (wanted - now - 20) / 20))     # one long wait: every request to the remote may be the one that is lost, EXP-0763
            now = float(g.lua(CLOCK).split()[-1])
            assert time.time() - begin < 600, "the clock does not run"
    finally:
        g.lua(SPEED, "1")
    print("the clock shows", g.lua(CLOCK).split()[-1], "after", round(time.time() - begin), "s")


def camera(g, view):
    answer = scene.send("wcam", view)
    assert answer.startswith("OK"), answer
    time.sleep(1)
    g.lua("""local n=0 for _,c in ipairs(FindAllOf("PlayerCameraManager") or {}) do if c:IsValid() then pcall(function() c:StopAllCameraShakes(true) end) n=n+1 end end return "cameras "..n""")
    time.sleep(3)


def film(name, label, view, frames, at="0"):
    g, frames = game(name), int(frames)
    camera(g, view)
    target, counter = g.run / (label + ".mp4"), g.run / "counter.txt"
    assert not target.exists(), label
    counter.write_text("0 0 end")
    done = Path(str(counter) + ".done")       # the game waits here until the frame before is with the encoder, then holds the new one for HOLD
    done.write_text("0")
    picture = Window(g.pid)
    encoder = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{picture.w}x{picture.t}",
                        "-r", "60", "-i", "pipe:0", "-c:v", "hevc_nvenc", "-preset", "p5", "-cq", "14", "-b:v", "0", "-pix_fmt", "yuv420p", str(target)],
                       stdin=sp.PIPE, creationflags=sp.CREATE_NO_WINDOW)

    def shown():
        for _ in range(200):
            part = counter.read_text().split()
            if len(part) == 3:
                return int(part[0]), float(part[1])
            time.sleep(.002)
        raise SystemExit("no counter")
    print(g.lua(STEPS.replace("COUNTER", counter.as_posix()), f"{frames + 3} {HOLD} {at}"), flush=True)
    last, times, begin = 0, [], time.time()
    try:
        while len(times) < frames:
            n, world = shown()
            if n == last:
                assert time.time() - begin < 90 + frames * HOLD * 4, "the game does not go on"
                time.sleep(.004)
                continue
            assert n == last + 1, f"lost a frame: {last} to {n}"
            time.sleep(.08)     # until the picture of the frame before is on the desktop
            raw = picture.grab()        # comes back when the game looks at its messages, that is between this frame and the next
            assert shown()[0] in (n, n + 1), "the copy took longer than the frame"
            encoder.stdin.write(raw)
            times.append(world)
            last = n
            done.write_text(str(n))
        done.write_text("999999")        # the frames behind the last one are not waited for
        time.sleep(2)
    except BaseException:
        done.write_text("999999")
        g.lua(HALT)     # a film left alone goes on in slow frames, the next command gets no answer in time and the remote is closed until the exit
        raise
    encoder.stdin.close()
    assert encoder.wait() == 0
    steps = [round(b - a, 5) for a, b in zip(times, times[1:])]
    (g.run / (label + ".json")).write_text(json.dumps(dict(view=view, first=times[0], last=times[-1], steps=sorted(set(steps))), indent=1))
    print("film", target.name, "frames", len(times), "clock", times[0], "to", times[-1], "steps", sorted(set(steps))[:4], "shot in", round(time.time() - begin), "s")


def day(name, hour="13"):
    """Clear sky at one hour. The world has its own calendar, an hour of its clock is ten of them."""
    print(scene.send("whour", hour), scene.send("kcscmd", "fw 38EEE"))
    time.sleep(8)


def cost(name, label, view):
    """Frame time at a still camera. On a hidden desktop nothing is in front and PresentMon knows no time of the video card there, it stays 0, so the load of
    the card is asked from nvidia-smi: near 100 % the card decides about the frame. On the screen the game has to be in front the whole time, and the
    waiting for the monitor is off, else the card rests and its clock falls. Compare only runs of one kind."""
    import csv
    import statistics
    g = game(name)
    shown = not os.environ.get("KOMP_HIDDEN")
    if shown:
        g.focus()
        print(scene.send("kcscmd", "r.VSync 0"), scene.send("kcscmd", "t.MaxFPS 0"))
    camera(g, view)
    time.sleep(30)          # house rule 7
    rows = []
    for k in range(3):
        target = g.run / f"{label}_{k}.csv"
        load = sp.Popen(["nvidia-smi", "--query-gpu=utilization.gpu,power.draw,clocks.sm", "--format=csv,noheader,nounits", "-lms", "500"], stdout=sp.PIPE, text=True,
                        creationflags=sp.CREATE_NO_WINDOW)
        sp.run([str(PRESENTMON), "--process_id", str(g.pid), "--output_file", str(target), "--no_console_stats", "--session_name", "KOMP_FOLIAGE",
                "--terminate_on_proc_exit", "--timed", "10", "--terminate_after_timed"], check=True, creationflags=sp.CREATE_NO_WINDOW)
        load.terminate()
        card = [[float(v) for v in line.split(",")] for line in load.communicate()[0].splitlines() if line.count(",") == 2]
        data = list(csv.DictReader(target.open(encoding="utf-8-sig")))[1:]
        rows.append({key: round(statistics.median(float(r[key]) for r in data if r.get(key, "NA") != "NA"), 3) for key in ("MsBetweenPresents", "MsCPUBusy", "MsGPUBusy")}
                    | dict(frames=len(data), sync=sorted({r["SyncInterval"] for r in data}), card_percent_watt_mhz=[round(statistics.median(c), 1) for c in zip(*card)]))
        print(label, k, rows[-1], flush=True)
        assert not shown or g.focused(), "something else came in front, the sample is worth nothing"
    (g.run / (label + "_cost.json")).write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("scout", "place", "clock", "age", "day", "film", "cost"):
        raise SystemExit(__doc__)
    answer = globals()[sys.argv[1]](*sys.argv[2:])
    if answer is not None:
        print(answer)
