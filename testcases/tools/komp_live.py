"""Helpers for live cases inside a run started by komp_run.ps1. Import it, or: komp_live.py <run folder> <probe mode>. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game.md]

Live(run) checks the process, then offers
  probe(mode, label)  one read or view change from komp_live_read.lua, added to the remote for one call
  lua(body, arg)      one temporary action, the same way as komp-scene/temp_action.py
  cmd(text)           a player console command, "player." is added
  record(label, s)    a 60 FPS recording of the game window, returns the ffmpeg process
  measure(label)      PresentMon for 10 s with the game in front, fails when the focus is lost
  no_idle_camera()    the game stops turning the camera around an idle hero until it exits, komp_enter.py calls it
Every text result is stored as <run>/<label>.txt. The remote's actions.lua is restored byte for byte after each call.
"""
import collections
import csv
import ctypes as ct
import ctypes.wintypes as wt
import hashlib
import json
import os
from pathlib import Path
import statistics
import subprocess as sp
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "testcases/tools/komp-scene"))
import scene  # noqa: E402

ACTIONS = scene.SCRIPTS / "actions.lua"
PRESENTMON = ROOT / ".work/komp112/lt202/kit/third_party/PresentMon-2.6.0-x64.exe"
user = ct.windll.user32


class Live:
    def __init__(self, run):
        self.run = Path(run).resolve()
        self.pid = int((self.run / "game.txt").read_text())
        assert scene.channel.current()[0] == self.pid, "another game process"
        self.original = ACTIONS.read_bytes()
        assert hashlib.sha256(self.original).hexdigest().startswith("5a74959b92d8"), "unknown remote"
        self.reader = (ROOT / "testcases/tools/komp_live_read.lua").read_text("utf-8")

    def say(self, *text):
        print(time.strftime("%H:%M:%S"), *text, flush=True)

    def _with(self, extra, action, arg):
        scene.channel.wait(20)  # one long frame of the game is no reason to stop, nothing has been sent yet
        text = self.original.decode("utf-8")
        at = text.rindex("return actions")
        ACTIONS.write_bytes((text[:at] + extra + "\n" + text[at:]).encode("utf-8"))
        try:
            return scene.send(action, arg)
        finally:
            ACTIONS.write_bytes(self.original)
            assert ACTIONS.read_bytes() == self.original

    def _keep(self, answer, label, name):
        if label:
            (self.run / (label + ".txt")).write_text(answer, "utf-8")
        self.say(name, answer[:150].replace("\n", " | "))
        return answer

    def probe(self, mode, label=None):
        answer = self._with(self.reader, "cameratest", mode)
        assert answer.startswith("OK"), answer
        return self._keep(answer, label, mode)

    def lua(self, body, arg="", label=None):
        return self._keep(self._with("actions.tempmenu = function(arg)\n" + body + "\nend", "tempmenu", arg), label, "lua")

    def ready(self):
        """Refuse a case while the hero is dead or a window pauses the world. Spells and time stand still then."""
        text = self.lua("""local pc=controller() local p=pc:K2_GetPawn()
 local hp=p.ActorValuesPairingComponent:GetIntModifiedActorValue(8)
 -- IsGamePaused stays false under quest windows and menus. The game freezes the world through its own subsystem.
 local held=FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()
 return "health="..hp.." paused="..tostring(held)""")
        assert "paused=false" in text and int(text.split("health=")[1].split()[0]) > 0, "the stand is not ready: " + text

    def no_idle_camera(self):
        """[OWNER] 23 December 2026 02:13 Minsk: the camera begins to turn while nobody plays, switch it off for our tests.
        The game asks CanEnterInVanityCamera before it does that, the answer is no from now on. Only for this start of the game."""
        answer = self.lua("""local pc=controller()
 if not KompNoIdleCamera then
  RegisterHook("/Script/Altar.VAltarPlayerCameraManager:CanEnterInVanityCamera",function() end,function() return false end)
  KompNoIdleCamera=true
 end
 pc:ExitVanityCamera() pc.PlayerCameraManager:StopVanityCameraTimer()
 return "idle camera off, the game may enter it: "..tostring(pc.PlayerCameraManager:CanEnterInVanityCamera())""")
        assert "enter it: false" in answer, answer

    def cmd(self, text):
        answer = scene.send("kcscmd", "player." + text)
        assert answer == "OK submitted", answer
        time.sleep(.35)

    def focused(self):
        current = ct.c_uint32()
        user.GetWindowThreadProcessId(user.GetForegroundWindow(), ct.byref(current))
        return current.value == self.pid

    def focus(self):
        @ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
        def visit(h, _):
            current = ct.c_uint32()
            user.GetWindowThreadProcessId(h, ct.byref(current))
            if current.value == self.pid and user.IsWindowVisible(h) and user.GetWindowTextLengthW(h) > 5:
                user.keybd_event(18, 56, 0, 0)
                user.SetForegroundWindow(h)
                user.keybd_event(18, 56, 2, 0)
                return False
            return True
        if not self.focused():
            user.EnumWindows(visit, 0)
            time.sleep(2)
        assert self.focused(), "the game is not in front"

    def record(self, label, seconds):
        self.focus()
        path = self.run / (label + ".mp4")
        assert not path.exists(), label
        return sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-filter_complex",
                         f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=60", "-t", str(seconds),
                         "-movflags", "+frag_keyframe+empty_moov", "-r", "60", "-fps_mode", "cfr", "-c:v", "h264_nvenc",
                         "-preset", "p4", "-tune", "ll", "-bf", "0", "-cq", "21", "-b:v", "0", str(path)],
                        creationflags=sp.CREATE_NO_WINDOW)

    def still(self, label, width=1600):
        """One frame of the game window as <label>.webp. The game must be in front. On a hidden desktop of komp_hidden.py nothing is in front."""
        path = self.run / (label + ".webp")
        if os.environ.get("KOMP_HIDDEN"):
            from komp_hidden_still import snap
            answer = snap(self.pid, path, width)
            assert answer[0] and answer[3] > .02, f"no picture of the hidden window: {answer}"
            self.say("still", path)
            return
        self.focus()
        sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-filter_complex",
                f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=60,hwdownload,format=bgra,scale={width}:-2",
                "-frames:v", "1", "-c:v", "libwebp", "-quality", "88", str(path)], check=True, creationflags=sp.CREATE_NO_WINDOW)
        self.say("still", path)

    def key(self, code, hold=.06):
        self.focus()
        scan = user.MapVirtualKeyW(code, 0)
        user.keybd_event(code, scan, 0, 0)
        time.sleep(hold)
        user.keybd_event(code, scan, 2, 0)
        time.sleep(.4)

    def hover(self, x, y):
        """Move the mouse to a point of the 3840 x 2160 screen. SetCursorPos counts in scaled points here, 1280 x 720."""
        user.mouse_event(0x8001, round(x * 65535 / 3840), round(y * 65535 / 2160), 0, 0)

    def click(self, x, y):
        """Click at a point of the 3840 x 2160 screen."""
        self.focus()
        self.hover(x, y)
        time.sleep(.2)
        user.mouse_event(2, 0, 0, 0, 0)
        time.sleep(.07)
        user.mouse_event(4, 0, 0, 0, 0)
        time.sleep(.6)

    def measure(self, label, seconds=10, at=None, do=None):
        """Sample the frames. With at and do, call do() at that second and report the 3 s after it separately."""
        target = self.run / (label + ".csv")
        ticks, rate = ct.c_int64(), ct.c_int64()
        ct.windll.kernel32.QueryPerformanceFrequency(ct.byref(rate))
        begin, moment = time.time(), None
        assert not target.exists(), label
        self.focus()
        p = sp.Popen([str(PRESENTMON), "--process_id", str(self.pid), "--output_file", str(target), "--no_console_stats",
                      "--session_name", "KOMP_LIVE_FPS", "--qpc_time_ms", "--terminate_on_proc_exit",
                      "--timed", str(seconds), "--terminate_after_timed"], creationflags=sp.CREATE_NO_WINDOW)
        front = True
        while p.poll() is None:
            front &= self.focused()
            time.sleep(.045)
            if do and moment is None and time.time() - begin >= at:
                ct.windll.kernel32.QueryPerformanceCounter(ct.byref(ticks))
                moment = ticks.value * 1000 / rate.value
                do()
        assert p.returncode == 0
        rows = list(csv.DictReader(target.open(encoding="utf-8-sig")))
        chain = collections.Counter(r["SwapChainAddress"] for r in rows).most_common(1)[0][0]
        rows = [r for r in rows if r["SwapChainAddress"] == chain][1:]
        result = dict(label=label, front=front, frames=len(rows))
        for key in ("MsBetweenPresents", "MsCPUBusy", "MsGPUBusy"):
            a = sorted(float(r[key]) for r in rows if r.get(key, "NA") != "NA")
            if a:
                result[key] = [round(v, 3) for v in (statistics.mean(a), statistics.median(a), a[int(.99 * len(a))], a[-1])]
        result["fps"] = round(1000 / result["MsBetweenPresents"][0], 2)
        if moment is not None:
            def worst(rows_, n=5):
                return sorted((round(float(r["MsCPUBusy"]), 1) for r in rows_ if r["MsCPUBusy"] != "NA"), reverse=True)[:n]
            start = [float(r["CPUStartQPCTimeInMs"]) for r in rows]
            result["worst CPU before"] = worst([r for r, t in zip(rows, start) if t < moment - 200])
            result["worst CPU 3 s after"] = worst([r for r, t in zip(rows, start) if moment <= t < moment + 3000])
        (self.run / (label + ".json")).write_text(json.dumps(result, indent=1))
        self.say("fps", json.dumps(result))
        assert front, "the focus was lost, the sample is not valid"
        return result


def overlays(answer):
    """Split a 'check' probe into the effect strength, the marked rows and the rows without our overlay."""
    lines = [s for s in answer.splitlines() if s.strip()]
    head = dict(p.split("=") for p in lines[0].split()[1:])
    bare = [s for s in lines[1:] if s.endswith(" -")]
    return int(head["strength"]), [s for s in lines[1:] if s not in bare], bare


if __name__ == "__main__":
    print(Live(sys.argv[1]).probe(sys.argv[2]))
