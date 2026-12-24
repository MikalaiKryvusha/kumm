"""The camera distance on the wheel in the game, one command, on a hidden desktop. Cases of plans/NEW_camera_wheel.md, OblivionRemastered. [NOT-TESTED]

  run.py guest <lock name> <Scripts of KrinikOblivionTweaks>    inside the turn of the seat that holds that lock, Full is installed, the game is closed: the module goes into main.lua,
                                                                one start, K0 to K10, quit, main.lua is back to the byte. About five minutes. The screen of the owner stays his
  run.py inside <run>                                           the same half behind komp_hidden.py, called by guest

The wheel, the middle button and the keys go to the window of the game as messages of Windows. Unreal reads those itself, Escape has shown it on 24 December 2026,
testcases/reports/2026-12-24_komp046_camera_lock.md. So no real mouse is moved. K0 is the control: when no notch arrives as a message, the same run goes on with the action of the game put in by the remote, and K4 is
blocked then, because an action put in by hand asks no menu. When that does not arrive either, the run ends, everything after it would mean nothing.
What this way cannot show: the lock of Enemy Threat 5805 on the same button, it asks Windows for the key and wants the game in front. The price of the far end, no video card counts here.
main.lua of the installation keeps its own text. The module stands in front of it as package.preload, so one file is changed, komp_swap.py brings it back.
"""
import ctypes as ct
import ctypes.wintypes as wt
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TOOLS, KUMM = HERE.parent, HERE.parents[2]
sys.path[:0] = [str(TOOLS), str(TOOLS / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_camera_probe import STATES, VIEW  # noqa: E402
from komp_live import Live, scene, user  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK = KUMM / ".work/camera_recon"
RUNS, KEPT = WORK / "runs", WORK / "kept_main"
SCRIPTS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionTweaks/Scripts")
NAME, STORED = "KrinikCameraDistance", SCRIPTS.parent / "camera_distance.txt"
LAST = 'require("KrinikStatus")'
WHEEL, MIDDLE_DOWN, MIDDLE_UP, KEY_DOWN, KEY_UP = 0x20A, 0x207, 0x208, 0x100, 0x101
CTRL, F, ESCAPE = 0x11, 0x46, 0x1B
FIRST_LENGTH, FACTOR, NEAR, FAR = 310, 1.15, 100, 1000
INVENTORY = """ local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local action=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenInventoryMenu.IA_Game_Default_OpenInventoryMenu")
 assert(valid(input) and valid(action),"no action of the inventory") input:InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{}) return "asked" """
# An action of the game for one frame, by its name. The value is what a real notch brings, 120, read in run cam1 of 22 December.
ACTION = """ local name,value=arg:match("^(%S+) (%S+)$") local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem") assert(valid(input),"no input")
 for _,a in ipairs(FindAllOf("InputAction") or {}) do
  if valid(a) and a:GetFName():ToString()==name then input:InjectInputVectorForAction(a,{X=tonumber(value),Y=0,Z=0},{},{}) return "asked" end
 end
 return "no action "..name """
# The key of the shortcut wheel held for so many seconds.
QUICK = """ local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local till=os.clock()+tonumber(arg)
 local action=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/QuickKeys/IA_Game_QuickKeys_OpenMenu.IA_Game_QuickKeys_OpenMenu")
 assert(valid(input) and valid(action),"no action of the shortcut wheel") local h
 h=LoopInGameThreadAfterFrames(1,function() input:InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{}) if os.clock()>=till then CancelDelayedAction(h) end end)
 return "held" """
HELD = 'return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())'
user.PostMessageW.argtypes = [wt.HWND, wt.UINT, wt.WPARAM, wt.LPARAM]


def with_module(main, module):
    """The installed main.lua with the module in front of it and one line that loads it."""
    text, body = main.decode("utf8"), module.decode("utf8")
    assert text.count(LAST) == 1 and NAME not in text, "main.lua is another one than expected, or the module is in it already"
    level = "="
    while f"]{level}]" in body:
        level += "="
    head = f'package.preload["{NAME}"]=assert(load([{level}[\n{body}]{level}],"@{NAME}.lua"))\n'
    return (head + text.replace(LAST, f'require("{NAME}")\n{LAST}')).encode("utf8")


class Camera(Live):
    def __init__(self, run):
        super().__init__(run)
        self.failed, self.by_hand = [], False

    def action(self, name, value):
        answer = self.lua(ACTION, f"{name} {value}")
        assert "asked" in answer, answer

    def verdict(self, name, good, text=""):
        self.say("PASS" if good else "FAIL", name, text)
        if not good:
            self.failed.append(name)
        return good

    def post(self, message, wide, low):
        from komp_hidden_still import window
        assert user.PostMessageW(window(self.pid), message, wide, low), "Windows has not taken the message"

    def middle_of_window(self):
        from komp_hidden_still import window
        r = wt.RECT()
        user.GetClientRect(window(self.pid), ct.byref(r))
        return (r.bottom // 2) << 16 | r.right // 2

    def key(self, code, hold=.06):
        scan = user.MapVirtualKeyW(code, 0) << 16
        self.post(KEY_DOWN, code, 1 | scan)
        time.sleep(hold)
        self.post(KEY_UP, code, 0xC0000001 | scan)
        time.sleep(.4)

    def wheel(self, notches, wait=.8):
        """Forward is positive. The delta stands in the upper half of the first number, the place of the pointer in the second."""
        at, delta = self.middle_of_window(), 120 if notches > 0 else -120
        for _ in range(abs(notches)):
            if self.by_hand:
                self.action("IA_Game_Default_MouseWheel", delta)
            else:
                self.post(WHEEL, (delta & 0xFFFF) << 16, at)
            time.sleep(.12)
        time.sleep(wait)

    def middle(self):
        at = self.middle_of_window()
        if self.by_hand:
            self.action("IA_Game_Actions_TogglePOV", 1)
        else:
            self.post(MIDDLE_DOWN, 0x10, at)
            time.sleep(.08)
            self.post(MIDDLE_UP, 0, at)
        time.sleep(1.2)

    def quick(self, held):
        """The shortcut wheel is open for four seconds of the clock, the world is slow meanwhile."""
        if held:
            self.lua(QUICK, "4")
            time.sleep(1.5)
        else:
            time.sleep(4)

    def see(self):
        text = self.lua(VIEW + " return view()")[3:]
        got = dict(p.split("=", 1) for p in text.split())
        return int(got["POV"]), float(got["arm"]), got["state"]

    def states(self):
        """Lengths of every state that has one of its own, as {name: (near, far)}."""
        out = {}
        for line in self.lua(STATES, label=f"states_{time.strftime('%H%M%S')}").splitlines():
            if " | close " in line:
                name, near, far, *_ = line.split(" | ")
                out[name] = float(near.split()[1]), float(far.split()[1])
        return out

    def log(self):
        return [s for s in scene.channel.log.read_text("utf-8", "replace").splitlines() if f"[{NAME}]" in s]

    def near(self, name, arm, behind=True):
        pov, got, state = self.see()
        return self.verdict(name, pov != 0 and abs(got - arm) <= 1 if behind else pov == 0, f"arm {got:.0f}, wanted {arm:.0f}, view {pov}, {state}")

    def cases(self):
        self.ready()
        self.no_idle_camera()
        lines = self.log()
        self.verdict("K1 the module starts", any(re.search(rf"build \d+, distance {FIRST_LENGTH}", s) for s in lines), lines[-1][-60:] if lines else "no line of the module")
        # The save may stand in the first person, then the first notch only leads behind the hero. Two notches show it in both cases.
        first, before = self.see()[0] == 0, self.see()
        self.wheel(-1)
        if self.see()[:2] == before[:2]:
            self.say("INFO", "a notch as a message of Windows changes nothing, from here on the action of the game is put in by the remote")
            self.by_hand = True
            self.wheel(-1)
        after = self.see()
        if not self.verdict("K0 one notch back arrives", after[0] != 0 and (first or abs(after[1] - FIRST_LENGTH * FACTOR) <= 1), f"{before} -> {after}, by hand {self.by_hand}"):
            return
        if first:
            self.near("K1 the first distance is the game's", FIRST_LENGTH)
        else:
            self.verdict("K1 the first distance is the game's", abs(before[1] - FIRST_LENGTH) <= 1, f"{before[1]:.0f}")
        self.wheel(-3 if first else -2)
        far = FIRST_LENGTH * FACTOR ** 3
        self.near("K2 three notches back", far)
        for name, press in (("sneaking", CTRL), ("weapon drawn", F)):
            before = self.see()[2]
            self.key(press)
            time.sleep(1.8)
            state = self.see()[2]
            self.verdict(f"K3 the key has worked, {name}", state != before, f"{before} -> {state}")
            self.near(f"K3 {name} keeps the distance", far)
            self.key(press)
            time.sleep(1.8)
        lengths = self.states()
        riding = {n: v for n, v in lengths.items() if "OnHorse" in n}
        wrong = {n: v for n, v in lengths.items() if max(v) > 0 and any(abs(x - far) > 1 for x in v if x)}
        self.verdict("K3 every state holds it", len(lengths) > 10 and not wrong, f"{len(lengths)} states, {len(riding)} of a horse, wrong {str(wrong)[:160]}")
        if self.by_hand:
            self.say("BLOCKED", "K4 the wheel in the inventory, an action put in by hand asks no menu")
        else:
            self.lua(INVENTORY)
            time.sleep(2.5)
            opened = "true" in self.lua(HELD)
            self.wheel(-2)
            self.key(ESCAPE)
            time.sleep(2.5)
            self.verdict("K4 the inventory was open, and is closed again", opened and "false" in self.lua(HELD))
            self.near("K4 the wheel in the inventory leaves the camera alone", far)
            self.quick(True)
            self.still("shortcut_wheel", 1600)                # by eye: is the shortcut wheel open?
            self.wheel(-2)
            self.quick(False)
            self.near("K10 the wheel leaves the camera alone while the shortcut wheel is open", far)
            self.wheel(round(math.log(self.see()[1] / far, FACTOR)))           # a red K10 does not spoil the cases behind it
        for i in range(4):
            self.middle()
            self.near(f"K5 press {i + 1} of the button", far, i % 2 == 1)
        self.wheel(15, 1.5)                                   # 471 needs twelve to the nearest distance and one more
        self.near("K6 far enough forward is the first person", 0, False)
        self.wheel(-1)
        self.near("K6 one notch back returns to the nearest distance", NEAR)
        self.still("near_end", 2560)
        self.wheel(-9)
        self.still("middle", 2560)
        self.wheel(-16, 1.5)
        self.near("K7 the far end", FAR)
        self.still("far_end", 2560)
        self.wheel(8, 3)
        self.verdict("K8 the distance is stored", STORED.exists() and abs(float(STORED.read_text()) - FAR / FACTOR ** 8) <= 1, STORED.read_text() if STORED.exists() else "no file")
        self.no_idle_camera()
        for s in self.log():
            self.say("log", s[-140:])
        worst = [int(m.group(1)) for s in self.log() if (m := re.search(r"worst (\d+) ms", s))]
        self.verdict("K9 a notch costs 1 ms at the most, clock of whole milliseconds", bool(worst) and max(worst) <= 1, f"worst {worst}")
        self.verdict("no error in the log", not any(" error " in s for s in self.log()))


def inside(name):
    folder, language = RUNS / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    game = None
    try:
        session.start(folder, os.environ["KOMP_LOCK_WHO"], turn.SAVES["full", language], language)
        game = Camera(folder)
        game.cases()
    finally:
        if folder.exists():
            session.stop(folder)
            if STORED.exists():
                STORED.replace(folder / STORED.name)
    session.say("RESULT", "FAILED: " + "; ".join(game.failed) if game.failed else "ALL PASS")


def guest(who, scripts):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    assert receipt["profile"] == "full", "a Full edition has to be installed"
    assert not STORED.exists(), f"{STORED} is there already"
    RUNS.mkdir(parents=True, exist_ok=True)
    name = "w" + time.strftime("%H%M")
    output, main = WORK / f"{name}.out", SCRIPTS / "main.lua"
    body = with_module(main.read_bytes(), (Path(scripts) / f"{NAME}.lua").read_bytes())
    session.say("run", name, "over", receipt["version"], receipt["recipeId"][:12])
    with swapped({main: body}, KEPT):
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(TOOLS / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|RESULT|INFO|BLOCKED|still|log) |Error|GONE", x)), "\nexit", code, "·", output)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
