"""The open shortcut wheel and a kill slow the world together, KrinikOblivionSlowMotion 1.1.0. Cases W1 to W9 of testcases/TC_komp_wheel_slow.md.

  komp_trials.py open <lock name> <run>         a Full edition with the module of feature/wheel-slowmotion and without SlowMotionShortcutWheel, the game opens and stays open
  komp_wheel_slow.py step <lock name> <run>     the cases, two minutes. [TESTED: 2026-12-26, t11, testcases/reports/2026-12-26_komp050_t11.md] It ends in a loaded save, so it is the last trial of a game. Exit: 0 green, 1 a red case, 2 a case nobody could try or no RESULT
  komp_trials.py close <lock name> <run>
  komp_wheel_slow.py selftest                   no game: the checks of W1 to W5 and W9 over a model of our module and over a model of the two mods it replaces, which has to fail

The keys are the functions the game itself calls for the wheel, the kill is a command of the console with the hero as the killer. The speed of the world is read in every frame.
W2 is the control of the kill: when it does not slow the world, the command gives no credit, then the walks with a kill say BLOCKED, the result is INCOMPLETE and a kill by his own hand is needed.
"""
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

BIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
LOG, OLD = BIN / "MSPR/logs/MSPR.log", BIN / "ue4ss/Mods/SlowMotionShortcutWheel"
OURS = "KrinikOblivionSlowMotion.dll: "
WOLF = "0006E912"           # CreatureWolf, the creature of actor224, komp_camera_lock and actor272
PLAN = """
 local victim,plan=arg:match("^(%w*);(.*)$") local steps={}
 for what,at in plan:gmatch("(%a+)=([%d%.]+)") do steps[#steps+1]={what=what,at=tonumber(at)} end
 local pc=controller() local settings=pc:GetWorld().PersistentLevel.WorldSettings
 local system=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 KompSlow={} KompSlowEnds=false
 local began,was,i=os.clock(),nil,1
 local function note(word) KompSlow[#KompSlow+1]=("%.3f %s"):format(os.clock()-began,word) end
 local function frame()
  local t=os.clock()-began
  while steps[i] and t>=steps[i].at do
   local what=steps[i].what i=i+1 note(what)
   if what=="press" then pc:QuickMenuInput_Pressed() elseif what=="release" then pc:QuickMenuInput_Released()
   elseif what=="kill" then system:ExecuteConsoleCommand(pc.Player,'"'..victim..'".kill player',pc,true)
   elseif what=="stop" then KompSlowEnds=true return end
  end
  local now=settings.TimeDilation
  if was==nil or math.abs(now-was)>1e-4 then note(("speed %.3f"):format(now)) was=now end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "begun"
"""
SAID = 'return tostring(KompSlowEnds).."|"..table.concat(KompSlow or {},"|")'
# Name, plan, (from second, to second, speed of the world all that time). The seconds of the plan, a kill reaches the module up to 0.15 s later. Between two spans lies what a key
# and a frame may take. Single seconds stood here until 27 December 2026: a world that ran on for four seconds with the wheel open passed them, judge_old.md of life21 3.
WALKS = {
    "W1 the wheel, a tenth while it is open": ("press=0.2 release=5.2 stop=6", ((0, .15, 1), (.4, 5.15, .1), (5.5, 5.9, 1))),
    "W2 a kill, 0.7 s and back": ("kill=0.2 stop=2", ((0, .15, 1), (.4, .87, .1), (1.2, 1.9, 1))),
    "W3 the wheel opens inside a kill and stays": ("kill=0.2 press=0.5 release=2.2 stop=3", ((.4, 2.15, .1), (2.5, 2.9, 1))),
    "W4 the wheel closes before the kill is over": ("kill=0.2 press=0.4 release=0.5 stop=2", ((.4, .87, .1), (1.2, 1.9, 1))),
    "W5 a kill with the wheel open": ("press=0.2 kill=0.6 release=2.4 stop=3.2", ((.4, 2.35, .1), (2.7, 3.1, 1))),
    # The walk before cannot see its kill, the wheel alone would do the same. Here the wheel closes first and only the kill can hold the world.
    "W9 a kill with the wheel open, the wheel closes first": ("press=0.2 kill=0.6 release=0.8 stop=2.4", ((.4, 1.27, .1), (1.6, 2.3, 1))),
}


def near(a, b):
    return abs(a - b) < .005


def judged(said, wants, plan):
    """Check the trace, not kill credit. [NOT-TESTED] live W9."""
    expected = [(name, float(t)) for name, t in re.findall(r"(\w+)=([\d.]+)", plan)]
    if not expected or not wants or not said:
        return False
    events, speeds = [], []
    last = -1.
    for entry in said:
        match = re.fullmatch(r"(\d+\.\d{3}) (press|release|kill|stop|speed (\d+\.\d{3}))", entry)
        if not match:
            return False
        t = float(match[1])
        if t < last:
            return False
        last = t
        if match[3] is None:
            events.append((match[2], t))
        else:
            speed = float(match[3])
            # The observer writes the action before its effect, even at equal timestamps.
            if not events and not near(speed, 1):
                return False
            speeds.append((t, speed))
    if len(events) != len(expected) or not said[-1].endswith(" stop") or last < max(z for _, z, _ in wants):
        return False
    if not speeds or not near(speeds[0][1], 1) or speeds[0][0] > events[0][1]:
        return False
    # The observer notes a key on the first frame at or after its deadline. A key
    # deferred to the next action loses the intended overlap and cannot prove it.
    for i, ((key, due), (seen, t)) in enumerate(zip(expected, events)):
        if key != seen or t + .001 < due or (i and t <= events[i-1][1]):
            return False
        if i+1 < len(expected) and t >= expected[i+1][1]:
            return False
    times = dict(events)
    if "release" in times and not any(near(v, .1) and t < times["release"] for t, v in speeds):
        return False
    if "kill" in times and "release" in times:
        desired = dict(expected)
        if desired["release"] < desired["kill"] + .7:
            # Release must precede expiry. Keep the 30 ms allowance of W4 and W9
            # relative to the actual kill marker, even when a frame arrived late.
            if times["release"] >= times["kill"] + .67:
                return False
            wants = (*wants, (times["release"], times["kill"] + .67, .1))
    if not near(speeds[-1][1], 1):
        return False
    for start, end, want in wants:
        previous = [speed for t, speed in speeds if t <= start]
        if not previous or not near(previous[-1], want):
            return False
        if any(not near(v, want) for t, v in speeds if start < t <= end):
            return False
    return True


# Walks of a broken world that the single seconds let through: name, what the frames said.
BROKEN = {
    "W1": "0.000 speed 1.000|0.200 press|0.200 speed 0.100|0.600 speed 1.000|5.000 speed 0.100|5.200 release|5.200 speed 1.000|6.000 stop",
    "W2": "0.000 speed 1.000|0.200 kill|0.690 speed 0.100|0.710 speed 1.000|2.000 stop",
    "W9": "0.000 speed 1.000|0.200 press|0.200 speed 0.100|0.800 release|0.800 speed 1.000|2.400 stop",
}
# Those of run t11, 26 December 2026, in the game.
SEEN = {
    "W1": "0.000 speed 1.000|0.213 press|0.213 speed 0.100|5.208 release|5.208 speed 1.000|6.013 stop",
    "W2": "0.000 speed 1.000|0.212 kill|0.229 speed 0.100|0.934 speed 1.000|2.005 stop",
    "W3": "0.000 speed 1.000|0.214 kill|0.232 speed 0.100|0.512 press|2.215 release|2.215 speed 1.000|3.000 stop",
    "W4": "0.000 speed 1.000|0.209 kill|0.225 speed 0.100|0.413 press|0.501 release|0.945 speed 1.000|2.015 stop",
    "W5": "0.000 speed 1.000|0.204 press|0.204 speed 0.100|0.601 kill|2.404 release|2.404 speed 1.000|3.206 stop",
}


def model(plan, pair):
    """What the frames would say. pair: the two mods side by side as they stood in 0.4.6, else one owner with two causes."""
    steps, said, speed, until, wheel = [(float(t), w) for w, t in re.findall(r"(\w+)=([\d.]+)", plan)], ["0.000 speed 1.000"], 1, None, False
    for n in range(int(steps[-1][0] * 100) + 1):
        now, was = n / 100, speed
        for t, what in list(steps):
            if t > now:
                break
            steps.remove((t, what))
            said.append(f"{now:.3f} {what}")
            wheel = what == "press" or wheel and what != "release"
            if what == "press" or what == "kill" and near(speed, 1):
                speed = .1
            if what == "kill" and until is None and (not pair or near(was, 1)):
                until = now + .7
            if what == "release" and (pair or until is None):
                speed = 1
        if until is not None and now >= until:
            until = None
            if pair or not wheel:
                speed = 1
        if speed != was:
            said.append(f"{now:.3f} speed {speed:.3f}")
    return said


def verdict(bad, blocked):
    """The word of the result and the exit code. What nobody could try is no green, and a red case weighs more."""
    if bad:
        return "FAILED: " + "; ".join(bad), 1
    return ("INCOMPLETE, nobody could try: " + "; ".join(blocked), 2) if blocked else ("nothing failed", 0)


def selftest():
    wrong = [f"our module fails {name}" for name, (plan, wants) in WALKS.items() if not judged(model(plan, False), wants, plan)]
    seen = {name[:2] for name, (plan, wants) in WALKS.items() if not judged(model(plan, True), wants, plan)}
    if seen != {"W3", "W4", "W9"}:
        wrong.append(f"of the two old mods W3, W4 and W9 have to fail, {sorted(seen)} do")
    for name, (plan, wants) in WALKS.items():
        if name[:2] in BROKEN and judged(BROKEN[name[:2]].split("|"), wants, plan):
            wrong.append(f"a broken world passes {name}")
        if name[:2] in SEEN and not judged(SEEN[name[:2]].split("|"), wants, plan):
            wrong.append(f"what the game said in t11 fails {name}")
    for name, (plan, wants) in WALKS.items():
        trace = model(plan, False)
        for i, row in enumerate(trace):
            if judged(trace[:i] + trace[i+1:], wants, plan):
                wrong.append(f"missing {row} accepted in {name}")
            if " speed " not in row and judged(trace[:i] + [row] + trace[i:], wants, plan):
                wrong.append(f"duplicate {row} accepted in {name}")
        if name.startswith("W9"):
            late = ["1.300 release" if row.endswith(" release") else row for row in trace]
            if judged(late, wants, plan):
                wrong.append("W9 wheel alone can cover a late release")
            for at in ("0.150", "0.200"):
                early = [trace[0], at + " speed 0.100", trace[1], *trace[3:]]
                if judged(early, wants, plan):
                    wrong.append("W9 slowdown before press accepted")
            shifted = ["0.790 kill" if row.endswith(" kill") else row for row in trace]
            if judged(shifted, wants, plan):
                wrong.append("W9 speed restored before the observed kill interval ended")
    if verdict([], []) != ("nothing failed", 0) or verdict([], ["W2"])[1] != 2 or verdict(["W1"], ["W2"])[1] != 1:
        wrong.append("a blocked case is no green one")
    print("; ".join(wrong) or "selftest: six walks right for our module, W3, W4 and W9 red for the two mods of 0.4.6, three broken worlds red, the five walks of t11 green")
    return bool(wrong)


def game():
    """The stand needs the machine of the game, the selftest does not."""
    import komp_trials as trials

    class Wheel(trials.Trials):
        blocked = ()

        def block(self, name, *facts):
            self.blocked = (*self.blocked, name)
            self.say("SEE", name, "BLOCKED: the command gives the hero no credit for the kill", *facts)

        def walk(self, plan, victim=""):
            self.g.ask(PLAN, f"{victim};{plan}")
            deadline = time.time() + float(plan.rsplit("=", 1)[1]) + 15
            while True:
                time.sleep(.5)
                ended, *said = self.g.ask(SAID).split("|")
                if ended == "true":
                    return said
                assert time.time() < deadline, ("the plan did not end", said)

        def six(self):
            *six, speed = (float(x) for x in self.g.ask(trials.WHEEL).split())
            return six, speed

        def told(self, since=0):
            return [x.split(OURS)[1] for x in LOG.read_text("utf8", "replace")[since:].splitlines() if OURS in x]

        def own_wheel(self):
            self.check("the mod of Xorberax is not installed beside ours", not OLD.exists(), OLD)
            told = self.told()
            self.check("the module is loaded and hears the wheel", any("SlowMotion 1.1.0 build" in x for x in told) and "the shortcut wheel is heard" in told, told[:4])
            own, speed = self.six()
            self.check("before, the world goes at its own speed", speed == 1, speed)
            since, credit = len(LOG.read_text("utf8", "replace")), True
            for name, (plan, wants) in WALKS.items():
                if "kill" in plan and not credit:
                    self.block(name)
                    continue
                said = self.walk(plan, self.person(WOLF) if "kill" in plan else "")
                passed = judged(said, wants, plan)
                if name.startswith("W2") and not passed:
                    credit = False
                    if not any(" speed 0.1" in x for x in said):
                        self.block(name, said)
                        continue
                self.check(name, passed, " | ".join(said))
                if name.startswith("W1"):
                    counted = re.search(r"wheel open ([\d.]+) s, health of the hero counted ([\d.]+) s", "\n".join(self.told(since)))
                    self.check("W6 the game counts the regeneration by its own clock, the tenth is ours", bool(counted) and float(counted[2]) > .6 * float(counted[1]), self.told(since))

            self.g.ask('controller():QuickMenuInput_Pressed() return "pressed"')
            time.sleep(1.5)
            held, slow = self.six()
            self.g.still("wheel_open", 1920)
            self.check("W7 no number of the game is written while the wheel is open", held == own and near(slow, .1), held, slow)
            self.god(False)
            self.g.console("player.kill")
            for _ in range(120):            # the fall of the hero takes ten times as long, too
                time.sleep(1)
                if self.g.ask(trials.LOAD_OPEN) == "true":
                    break
            else:
                raise RuntimeError("no menu of saves after the death")
            time.sleep(2)
            self.say("NOTE", "dead with the wheel open:", self.g.ask((HERE / "komp-scene/load_menu_row.lua").read_text("utf8"), "quicksave"))
            time.sleep(2)
            self.scene.send("message", trials.SURE[trials.json.loads(trials.turn.RECEIPT.read_text("utf-8-sig"))["language"]])
            time.sleep(25)
            self.g.ready()
            # The load screen cannot count towards the stationary in-world hold.
            time.sleep(32)
            self.g.ready()
            after, speed = self.six()
            self.check("W7 he died with the wheel open, after the load the world goes at its own speed", after == own and speed == 1, after, speed)
            plan = "press=0.2 release=1.2 stop=2"
            said = self.walk(plan)
            self.check("W7 the wheel works after that load", judged(said, ((.4, 1.15, .1), (1.5, 1.9, 1)), plan), " | ".join(said))
            self.say("SEE", "W8 what it costs:", " ; ".join(x for x in self.told(since) if "count=" in x) or "no minute has passed yet, read the log after the close")
    return trials, Wheel


def main(step="", *rest):
    if step == "selftest":
        return selftest()
    trials, Wheel = game()
    if step == "inside":
        run = Wheel(trials.WORK / "runs" / rest[0])
        run.case("own_wheel", run.own_wheel)
        words, code = verdict(run.bad, run.blocked)
        trials.session.say("RESULT", rest[0], words)
        return code
    elif step == "step":
        who, name = rest
        trials.os.environ["KOMP_TRIALS_WHO"] = trials.turn.WHO = who
        trials.turn.mine()
        output = trials.WORK / f"{Path(name).name}_own_wheel.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", who, str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
        text = output.read_text("utf8", "replace")
        code = code if " RESULT " in text else 2
        print("\n".join(x[:600] for x in text.splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Traceback|Error:|GONE", x)), "\nexit", code, flush=True)
        return code
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
