"""Plan 87, K11 and K12. A short frame trace of the real input action, plus controls for its verdict."""
import math
import time

START = r"""
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local arm=controller():K2_GetPawn().ThirdPersonCameraSpringArmComponent
 local action
 for _,a in ipairs(FindAllOf("InputAction") or {}) do
  if valid(a) and a:GetFName():ToString()=="IA_Game_Default_MouseWheel" then action=a break end
 end
 assert(valid(input) and valid(arm) and valid(action),"missing input action or camera")
 local count,nextAt,begin,delta=0,0.08,os.clock(),tonumber(arg)
 local trace={done=false,rows={}}
 KompCameraTrace=trace
 local function frame()
  if not valid(arm) or not valid(action) or not valid(input) then trace.error="camera changed" return end
  local t=os.clock()-begin
  local send=count<3 and t>=nextAt
  trace.rows[#trace.rows+1]=("%.4f,%.2f,%d"):format(t,arm.TargetArmLength,send and 1 or 0)
  if send then
   input:InjectInputVectorForAction(action,{X=delta,Y=0,Z=0},{},{})
   count=count+1 nextAt=t+0.09
  end
  if t>=1 or #trace.rows>=512 then trace.done=true else ExecuteInGameThreadAfterFrames(1,frame) end
 end
 frame() return "started"
"""
READ = r"""
 local t=KompCameraTrace
 if not t then return "no trace" end
 if t.error then return t.error end
 if not t.done then return "busy" end
 KompCameraTrace=nil
 return table.concat(t.rows,"|")
"""


def inspect(rows, factor):
    """Return duration and the largest step. Time starts at the last input, before the next engine frame."""
    sent = [t for t, _, mark in rows if mark == 1]
    if len(sent) != 3 or not all(.089 <= b - a <= .15 for a, b in zip(sent, sent[1:])):
        raise ValueError(f"unobserved input cadence {sent}")
    if rows[-1][0] < sent[-1] + .5 or any(not 0 <= b[0] - a[0] <= .1 for a, b in zip(rows, rows[1:])):
        raise ValueError("incomplete frame trace")
    start = rows[0][1]
    end = start * factor ** 3
    sign = 1 if end > start else -1
    if not 100 < end < 1000 or any(not math.isfinite(y) for _, y, _ in rows):
        raise ValueError("outside the test range")
    if abs(rows[-1][1] - end) > 1:
        raise ValueError(f"ended at {rows[-1][1]}, wanted {end:.2f}")
    extent = abs(end - start)
    steps = [sign * (b[1] - a[1]) for a, b in zip(rows, rows[1:])]
    if min(steps) < -1 or any((y - end) * sign > 1 or (y - start) * sign < -1 for _, y, _ in rows):
        raise ValueError("overshoot or reversal")
    if max(steps) >= extent - 1:
        raise ValueError("instant jump")
    # Each input must have a partial step before the next input. Three
    # instantaneous jumps can pass a test against the whole distance.
    for index, moment in enumerate(sent):
        limit = sent[index + 1] if index < 2 else rows[-1][0]
        origin = next(y for t, y, mark in rows if mark and t == moment)
        target = start * factor ** (index + 1)
        if not any((y - origin) * sign > 1 and (target - y) * sign > 1
                   for t, y, _ in rows if moment < t <= limit):
            raise ValueError(f"no intermediate frame after step {index + 1}")
    # Report the first frame from which every later sample is within one unit.
    stop = 1 + max(i for i, (_, y, _) in enumerate(rows) if abs(y - end) > 1)
    if rows[stop][0] < sent[-1]:
        raise ValueError("distance reached before last input")
    return rows[stop][0] - sent[-1], rows[stop - 1][0] - sent[-1], max(steps)


def settled(elapsed, lower):
    return None if lower <= .3 < elapsed else elapsed <= .3


def measure(camera, step):
    before = camera.see()
    for label, direction in (("K11", -1), ("K12", 1)):
        assert "started" in camera.lua(START, str(120 * direction))
        time.sleep(1.3)
        text = camera.lua(READ, label=label + "_frames")[3:]
        try:
            rows = [tuple(map(float, s.split(","))) for s in text.split("|")]
            elapsed, lower, jump = inspect(rows, step ** -direction)
        except (ValueError, IndexError) as error:
            camera.verdict(label + " frame trace", False, str(error)[:200])
            return
        camera.verdict(label + " motion", True, f"{len(rows)} samples, last input to target ({lower:.3f}, {elapsed:.3f}] s, max frame movement {jump:.1f}")
        if settled(elapsed, lower) is None:
            camera.block(label + " the 0.3 s boundary falls between frames")
        else:
            camera.verdict(label + " 0.3 s", elapsed <= .3)
    camera.near("K12 returns to the same distance", before[1])


if __name__ == "__main__":
    assert settled(.31, .29) is None and settled(.3, .286) and not settled(.32, .31)
    for factor in [1.15, 1 / 1.15]:
        delta = 310 * (factor ** 3 - 1)
        good = [(i / 100, 310 + delta * min(1, max(0, (i - 8) / 43)), int(i in (8, 17, 26))) for i in range(101)]
        duration, _, _ = inspect(good, factor)
        assert abs(duration - .25) < 1e-6
        for fault in ("missing", "jump", "steps", "overshoot", "reversal", "truncated"):
            bad = list(good)
            if fault == "missing":
                bad[17] = (*good[17][:2], 0)
            elif fault == "jump":
                bad = [(t, 310 if t < .32 else 310 + delta, flag) for t, _, flag in bad]
            elif fault == "steps":
                bad = [(i / 100, 310 * factor ** sum(j < i for j in (8, 17, 26)), int(i in (8, 17, 26))) for i in range(101)]
            elif fault == "overshoot":
                bad[50] = (.5, 310 + delta * 1.1, 0)
            elif fault == "reversal":
                bad[39] = (.39, 310, 0)
            else:
                bad = bad[:60]
            try:
                inspect(bad, factor)
            except ValueError:
                continue
            raise AssertionError(fault)
        print("PASS", factor, "valid trace and six negative controls")
