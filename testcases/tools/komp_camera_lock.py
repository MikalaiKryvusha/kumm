"""The middle mouse button locks the camera on an enemy, Enemy Threat 5805 1.1.4, no text of the pack said so before 0.4.6.
[TESTED in part: 2026-12-24 09:42, C0, C1 and C5 · C2 to C4 NOT-TESTED: in run l0934 a spare wolf was taken for the placed one, in run l0940 the wolf had walked into
the lake, 19 m away behind stones, and fought nobody]

🔴 On the hidden desktop C2 to C4 cannot pass: the loader asks GetAsyncKeyState and GetForegroundWindow for the key, so it wants the real mouse and the game in front.
`post` below reaches Unreal alone, testcases/reports/2026-12-24_komp046_camera_lock.md

  komp_camera_lock.py front <run folder>  the way that counts: a game that stands open in front, outside by day, nobody near, the screen is free. The button is the
                                          real one of the mouse. Half a minute, the wolf is taken away again, the game stays open [NOT-TESTED]

  komp_camera_lock.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: one start on the hidden
                                          desktop, a wolf comes at the hero, the button is pressed twice. Nothing of the game is changed. About four minutes

No mouse is used. The press goes to the window of the game as a message of Windows, WM_MBUTTONDOWN and WM_MBUTTONUP, from a process on the same desktop. The
library watches this key through the loader, MSPR.log says so.
How the lock is seen: the look of the hero is turned 60 degrees away from the wolf. While nothing is locked it stays there, that is the control. While the lock
holds, the camera comes back to the wolf by itself. After the second press it stays away again.
Cases: C0 the key is watched · C1 control, no lock · C2 the first press, the camera comes back · C3 by eye, a golden diamond over the wolf · C4 the second press lets go.
When C2 fails, C5 presses Escape the same way: a menu that opens says that messages reach the game and the fault lies with the lock.
"""
import ctypes as ct
import ctypes.wintypes as wt
import json
import os
from pathlib import Path
import re
import statistics
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-combat")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402

WORK, WHO = KUMM / ".work/cameralock", os.environ.get("KOMP_LOCK_WHO", "kumm-lock")
turn.WHO = WHO
WOLF = "0006E912"
# How far the camera looks past the wolf with this number, in degrees, and how far away he is in metres. A second argument turns the look that far off him first.
# He is asked for by his number: the game keeps spare creatures without a place of their own, they stand where the hero came into the world. In run l0934 one of
# them was the nearest wolf, 0.0 m away, and every angle was 0.
OFF = """
 local ref,turn=arg:match("^(%S+) ?(%S*)$") local pc=controller() local l=pc:K2_GetPawn():K2_GetActorLocation() local best
 for _,a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and valid(a.ActorValuesPairingComponent) then local o=a.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then best=a end end
 end
 if not best or best:IsDead() then return "nobody" end
 local b,c=best:K2_GetActorLocation(),pc.PlayerCameraManager:GetCameraLocation()
 local want=math.deg(math.atan(b.Y-c.Y,b.X-c.X))
 if turn~="" then pc:SetControlRotation({Pitch=-5,Yaw=want+tonumber(turn),Roll=0}) end
 return ("off=%.1f far=%.1f"):format((pc.PlayerCameraManager:GetCameraRotation().Yaw-want+180)%360-180,math.sqrt((b.X-l.X)^2+(b.Y-l.Y)^2)/100)
"""
MENU = 'for _,m in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(m) and m:IsActivated() then return "open" end end return "closed"'
DOWN, UP, KEYDOWN, KEYUP, MIDDLE, ESCAPE = 0x207, 0x208, 0x100, 0x101, 0x10, 0x1B


def post(pid, *messages):
    from komp_hidden_still import user, window
    user.PostMessageW.argtypes = [wt.HWND, wt.UINT, wt.WPARAM, wt.LPARAM]
    h, r = window(pid), wt.RECT()
    user.GetClientRect(h, ct.byref(r))
    middle = (r.bottom // 2) << 16 | r.right // 2
    for message, wide in messages:
        assert user.PostMessageW(h, message, wide, middle if message in (DOWN, UP) else 1), "Windows has not taken the message"
        time.sleep(.08)


def real(pid):
    """The middle button itself. The loader listens only while the game is in front."""
    from komp_hidden_still import user, window
    assert user.GetForegroundWindow() == window(pid), "the game is not in front"
    user.mouse_event(0x20, 0, 0, 0, 0)
    time.sleep(.12)
    user.mouse_event(0x40, 0, 0, 0, 0)


def inside(name, front=""):
    """On the hidden desktop, or with `front` in the open game of that run folder."""
    from cases import AWAY, HOLD, NEW, Combat
    folder, language, wolf = Path(front).resolve() if front else WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], ""
    bad = []

    def check(case, ok, *facts):
        session.say("PASS" if ok else "FAIL", case, *facts)
        if not ok:
            bad.append(case)

    try:
        if not front:
            session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Combat(folder)
        game.ready()
        game.no_idle_camera()

        def away(degrees=60):
            """The look is turned off the wolf, then the middle of six samples: where does it rest?"""
            game.ask(OFF, f"{wolf} {degrees}")
            time.sleep(1.5)
            seen = []
            for _ in range(6):
                said = game.ask(OFF, wolf)
                assert said != "nobody", "the wolf is gone"
                seen.append(abs(float(said.split()[0][4:])))
                time.sleep(.2)
            return statistics.median(seen), [round(x) for x in seen]

        if not game.state.get("god"):
            game.console("tgm")
            game.keep(god=True)                           # setav health leaves a hero of this save with 52 points, run r3
        there = set(game.ask(NEW).split())
        game.console(f"player.placeatme {WOLF} 1 400 0")
        time.sleep(3)
        wolves = set(game.ask(NEW).split()) - there
        assert len(wolves) == 1, f"placed one wolf, new are {wolves}"
        wolf = wolves.pop()
        game.ask(HOLD, wolf)                              # held first: in run l0946 he was at the hero's feet, below the picture
        game.console(f'"{wolf}".startcombat player')
        time.sleep(1.5)
        said, enemies = game.ask(OFF, wolf), game.ask("return tostring(#controller().HostileAIs)")
        check("the wolf stands near the hero and fights him", said != "nobody" and .5 < float(said.split("far=")[1]) < 12 and enemies != "0", wolf, said, "enemies", enemies)
        middle, seen = away()
        check("C1 without a lock the look stays where it was turned", middle > 30, seen)
        game.ask(OFF, f"{wolf} 4")                                 # the enemy nearest the crosshair is taken
        time.sleep(.3)
        real(game.pid) if front else post(game.pid, (DOWN, MIDDLE), (UP, 0))
        time.sleep(1)
        game.still("locked", 2560)
        middle, seen = away()
        held = middle < 12
        check("C2 the first press locks the camera, it comes back to the wolf", held, seen)
        session.say("SEE", "C3 a golden diamond over the wolf:", folder / "locked.webp")
        if held:
            real(game.pid) if front else post(game.pid, (DOWN, MIDDLE), (UP, 0))
            time.sleep(1)
            middle, seen = away()
            check("C4 the second press lets go", middle > 30, seen)
        elif not front:
            post(game.pid, (KEYDOWN, ESCAPE), (KEYUP, ESCAPE))
            time.sleep(3)
            session.say("INFO", "C5 a key sent the same way has opened a menu:", game.ask(MENU))
            game.still("escape", 1280)
    finally:
        if front:
            game.ask(AWAY, wolf)
        elif folder.exists():
            session.stop(folder)
    if front:
        return session.say("RESULT", "FAILED: " + "; ".join(bad) if bad else "nothing failed")
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    check("C0 the library watches the key", "the target lock key is watched (ok)" in log)
    faults = [x[:200] for x in log.splitlines() if re.search(r"faulted|switched off|ERROR", x)]
    check("no fault of a module", not faults, *faults[:3])
    session.say("RESULT", "FAILED: " + "; ".join(bad) if bad else "nothing failed")


def guest(who):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "l" + time.strftime("%H%M")
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|INFO|RESULT) |Error|GONE", x)), "\nexit", code)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside, "front": lambda folder: inside("front", folder)}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
