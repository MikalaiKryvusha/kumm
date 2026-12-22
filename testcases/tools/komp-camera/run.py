"""Game run of the camera distance on the wheel as one command, cases of plans/NEW_camera_wheel.md.

  run.py go <run> <Scripts of KrinikOblivionTweaks>     lock kumm-camera, files in, Play, cases, quit, files out, lock back
  run.py case <run> <first|arm|states|log>              a look into the open game
  run.py stop <run>                                     the same end by hand after a failed case

Input is real: the wheel, the middle button and keys. When a case fails the game stays open and the lock stays taken.
The distance of the player lies in camera_distance.txt beside Scripts and goes to the run folder at the end. [NOT-TESTED]
"""
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import komp_dev_files as files  # noqa: E402
import komp_session as session  # noqa: E402
from komp_camera_probe import STATES, VIEW  # noqa: E402
from komp_live import Live, scene, user  # noqa: E402

WHO = "kumm-camera"
RUNS = HERE.parents[2] / ".work/camera_recon/runs"
NEW, LINE, LAST = "KrinikCameraDistance.lua", b'require("KrinikCameraDistance")\n', b'require("KrinikStatus")'
STORED = files.TWEAKS.parent / "camera_distance.txt"
CTRL, F, TAB_I = 0xA2, 0x46, 0x49


def install(scripts):
    # The installed main.lua carries the build stamp of the release, so it gets the one line and stays otherwise as it is.
    main = (files.TWEAKS / "main.lua").read_bytes()
    assert main.count(LAST) == 1 and LINE not in main and not STORED.exists()
    files.install("camera", {files.TWEAKS / "main.lua": main.replace(LAST, LINE + LAST)}, {files.TWEAKS / NEW: (Path(scripts) / NEW).read_bytes()})


def remove(folder):
    files.remove("camera")
    if STORED.exists():
        STORED.replace(Path(folder) / STORED.name)


class Camera(Live):
    def __init__(self, run):
        super().__init__(run)
        self.failed = []

    def verdict(self, name, good, text=""):
        self.say("PASS" if good else "FAIL", name, text)
        if not good:
            self.failed.append(name)

    def see(self):
        text = self.lua(VIEW + " return view()")[3:]
        got = dict(p.split("=", 1) for p in text.split())
        return int(got["POV"]), float(got["arm"]), got["state"]

    def wheel(self, notches, wait=.7):
        self.focus()
        for _ in range(abs(notches)):
            user.mouse_event(0x800, 0, 0, (120 if notches > 0 else -120) & 0xFFFFFFFF, 0)
            time.sleep(.12)
        time.sleep(wait)

    def middle(self):
        self.focus()
        user.mouse_event(0x20, 0, 0, 0, 0)
        time.sleep(.08)
        user.mouse_event(0x40, 0, 0, 0, 0)
        time.sleep(1.2)

    def states(self):
        """Lengths of every state that has one of its own, as {name: (near, far)}."""
        out = {}
        for line in self.lua(STATES, label=f"states_{time.strftime('%H%M%S')}").splitlines():
            if " | close " in line:
                name, near, far, *_ = line.split(" | ")
                out[name] = float(near.split()[1]), float(far.split()[1])
        return out

    def log(self):
        return [s for s in scene.channel.log.read_text("utf-8", "replace").splitlines() if "[KrinikCameraDistance]" in s]

    def near(self, name, arm, want):
        pov, got, state = self.see()
        self.verdict(name, pov != 0 and abs(got - arm) <= 1 if want else pov == 0, f"arm {got:.0f}, wanted {arm:.0f}, view {pov}, {state}")

    def first(self):
        self.ready()
        lines = self.log()
        self.verdict("K1 the module starts", any("build 2, distance 310" in s for s in lines), lines[-1][-60:] if lines else "no line")
        if self.see()[0] == 0:
            self.wheel(-1)
        self.near("K1 the first distance is the game's", 310, True)
        self.wheel(-3)
        far = 310 * 1.15 ** 3
        self.near("K2 three notches back", far, True)
        for name, press, back in (("sneaking", CTRL, CTRL), ("weapon drawn", F, F)):
            self.key(press)
            time.sleep(1.5)
            self.near(f"K3 {name} keeps the distance", far, True)
            self.key(back)
            time.sleep(1.5)
        lengths = self.states()
        wrong = {n: v for n, v in lengths.items() if max(v) > 0 and any(abs(x - far) > 1 for x in v if x)}
        self.verdict("K3 every state holds it", bool(lengths) and not wrong, str(wrong)[:200])
        self.key(TAB_I)
        time.sleep(1.8)
        self.wheel(-2)
        self.key(0x1B)
        time.sleep(1.8)
        self.near("K4 the wheel in the inventory leaves the camera alone", far, True)
        for i in range(4):
            self.middle()
            self.near(f"K5 press {i + 1} of the button", far, i % 2 == 1)
        self.wheel(12, 1.5)
        self.near("K6 far enough forward is the first person", 0, False)
        self.wheel(-1)
        self.near("K6 one notch back returns to the nearest distance", 100, True)
        self.wheel(-25, 1.5)
        self.near("K7 the far end", 1000, True)
        self.still("far_end", 3840)
        self.wheel(8, 3)
        self.still("back", 3840)
        for s in self.log():
            self.say("log", s[-140:])
        self.verdict("no error in the log", not any(" error " in s for s in self.log()))
        self.verdict("K8 the distance is stored", STORED.exists(), STORED.read_text() if STORED.exists() else "")
        self.say("FAILED " + " | ".join(self.failed) if self.failed else "ALL PASS")
        return not self.failed


def finish(run):
    session.stop(RUNS / run)
    remove(RUNS / run)


def go(run, scripts):
    with session.with_lock(WHO, "camera distance on the wheel: first run", 20):
        install(scripts)
        try:
            session.start(RUNS / run, WHO)
        except BaseException:
            if not session.running():
                remove(RUNS)
            raise
        if not Camera(RUNS / run).first():
            raise SystemExit("cases failed, the game stays open: run.py case, then run.py stop " + run)
        finish(run)
    session.say("DONE")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "go":
        go(*a[1:])
    elif len(a) == 3 and a[0] == "case":
        g = Camera(RUNS / a[1])
        print(g.see() if a[2] == "arm" else getattr(g, a[2])())
    elif len(a) == 2 and a[0] == "stop":
        finish(a[1])
        subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)
    else:
        raise SystemExit(__doc__)
