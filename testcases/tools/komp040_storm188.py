"""Fit the recorded gate weather weights. See testcases/reports/2026-12-15_komp040_storm188.md."""
from pathlib import Path
import json
import math
import re
import runpy
import statistics


ROOT = Path(__file__).resolve().parents[2] / ".work/komp112"
STORM = "ObliviomStormTamriel"  # Actual ATM spelling in the packaged game.


def ramp(points):
    """Return full-ramp estimates from the linear portion, excluding holds."""
    inner = [(t, h, a) for t, h, a in points if .02 < a < .98]
    if len(inner) < 8:
        raise ValueError("Too few points on ramp")
    t, h, a = zip(*inner)
    if max(a) - min(a) < .6:
        raise ValueError("Insufficient span")
    if any((y - x) * (a[-1] - a[0]) < -.002 for x, y in zip(a, a[1:])):
        raise ValueError("Ramp reversal")
    if any(not 0 < y - x < 10 for x, y in zip(t, t[1:])):
        raise ValueError("Sampling interrupted")
    if any(not 0 < y - x < .04 for x, y in zip(h, h[1:])):
        raise ValueError("Unexpected game clock step")
    slope, intercept = statistics.linear_regression(t, a)
    clock, _ = statistics.linear_regression(h, a)
    error = max(abs(x * slope + intercept - y) for x, y in zip(t, a))
    if error > .02 or not slope or not clock:
        raise ValueError("Not a linear transition")
    return dict(n=len(t), seconds=round(abs(1 / slope), 3),
                minutes=round(abs(60 / clock), 3), error=round(error, 5),
                start=round((float(slope < 0) - intercept) / slope, 2))


def archived(folder):
    verify_weather = runpy.run_path(str(Path(__file__).with_name("komp_gate120_evidence.py")))["verify_weather"]
    print(verify_weather(folder))
    lines = (folder / "weather.log").read_text("utf-8-sig").splitlines()
    points = []
    for i, line in enumerate(lines):
        if not line.startswith("sample "):
            continue
        _, _, sec = line.split()
        match = re.fullmatch(r"OK hour=([.0-9]+) wx=(.*)", lines[i - 1])
        weights = dict(s.split(":") for s in match[2].split(","))
        points.append((float(sec), float(match[1]), float(weights.get(STORM, 0))))
    peak = next(i for i, (_, _, v) in enumerate(points) if v == 1)
    print("gate rise", ramp(points[:peak+1]))
    print("gate exit", ramp(points[peak:]))


def transition(rows, source, dest):
    if not rows or rows[0][2].get(source, 0) < .95:
        raise ValueError("Wrong starting weather")
    if any(row[2].get(dest, 0) < .9999 for row in rows[-3:]):
        raise ValueError("Missing stable destination")
    for _, _, weights in rows:
        if (set(weights) - {source, dest} or
                any(not 0 <= v <= 1 for v in weights.values()) or
                not math.isclose(sum(weights.values()), 1, abs_tol=.001)):
            raise ValueError("Unexpected weather mix")
    return ramp([(t, h, a.get(dest, 0)) for t, h, a in rows])


def samples(name):
    path = ROOT / "weather188" / (name + ".jsonl")
    return [json.loads(line) for line in path.read_text().splitlines()]


def verify_trace(log, read=samples):
    """Bind the five selective trials to their original commands and timestamps."""
    starts = [i for i, line in enumerate(log) if " weathertrial full OK " in line]
    trials = ("dest", "source", "paired", "restored", "onfall", "fallonly")
    if len(starts) < len(trials):
        raise ValueError("Missing controlled transitions")
    base = "rain=0.25000000 storm=0.25000000"
    requested = {
        "dest": "rain OK rain=0.08333334 storm=0.25000000",
        "source": "storm OK rain=0.25000000 storm=0.08333334",
        "paired": "pair OK rain=0.08333334 storm=0.08333334",
        "fallonly": "fall OK rain=0.25000000 storm=0.08333334",
    }
    requested["restored"] = requested["source"]
    requested["onfall"] = "fall OK rain=0.08333334 storm=0.08333334"
    for label, start, end in zip(trials, starts[-6:], starts[-5:] + [len(log)]):
        part = log[start:end]
        command, = [i for i, s in enumerate(part) if " weathertrial rain OK rain " in s]
        write, = [i for i, s in enumerate(part) if s.endswith(" blend " + requested[label])]
        undo, = [i for i, s in enumerate(part) if s.endswith(" blend restore OK " + base)]
        if not (write < undo and command < undo and
                any(s.endswith(" blend read OK " + base) for s in part[undo+1:])):
            raise ValueError(f"{label}: missing restore confirmation")
        # A recorded control deliberately changed both on the falling edge.
        if label == "onfall":
            continue
        readings = []
        for i, line in enumerate(part):
            if i <= command or " cond  OK " not in line:
                continue
            match = re.fullmatch(r"\S+ (\S+) cond  OK hour=(\S+) wx=(\S+)", line)
            if not match:
                raise ValueError("Malformed weather observation")
            weights = dict(p.split("=") for p in match[3].split(","))
            readings.append((i, float(match[1]), float(match[2]),
                             {k: float(v) for k, v in weights.items()}))

        def verify_rows(rows, events):
            if not rows or len(rows) != len(events):
                raise ValueError(f"{label}: trace length")
            for (elapsed, hour, weights), (_, stamp, h, observed) in zip(rows, events):
                if (hour != h or weights != observed or set(weights) - {STORM, "Rain"}
                        or any(not 0 <= v <= 1 for v in weights.values())
                        or not math.isclose(elapsed - rows[0][0], stamp - events[0][1], abs_tol=.65)):
                    raise ValueError(f"{label}: mismatch with game trace")

        rows = read(label)
        if label == "paired":
            before = [e for e in readings if e[0] < undo]
            after = [e for e in readings if e[0] > undo]
            verify_rows(rows, before[:len(rows)])
            verify_rows(read("paired_hold"), before[len(rows):])
            if not after or not .30 < after[0][3].get("Rain", 0) < .40:
                raise ValueError("Missing post-restore rain drop")
            if read is samples:
                print("paired rain after restore", after[0][3]["Rain"])
        elif label == "source":
            verify_rows(rows, [e for e in readings if e[0] < undo])
            if [e[3] for e in readings if e[0] > undo] != [{"Rain": 1.0}]:
                raise ValueError("Missing restored source control")
        else:
            verify_rows(rows, readings)
        if label in ("restored", "fallonly"):
            n = next(i for i, (_, _, wx) in enumerate(rows) if STORM not in wx)
            if not readings[n][0] < undo < readings[n+1][0]:
                raise ValueError("Did not restore immediately after disappearance")
            if label == "fallonly" and not readings[2][0] < write < readings[3][0]:
                raise ValueError("Missing late write")
        elif undo <= readings[len(rows)-1][0]:
            raise ValueError("Restored before the trace ended")
        if label != "fallonly" and write >= command:
            raise ValueError("Late intervention in pre-set trial")


def compare():
    # The source and destination weights need not be complementary if only
    # one preset is edited. Fit each independently and reject that as a pair.
    for trial in ("dest", "source", "paired", "restored"):
        rows = samples(trial)
        if rows[0][2].get(STORM, 0) < .95:
            raise ValueError(f"{trial}: not a complete initial storm")
        for key in (STORM, "Rain"):
            if trial == "dest" and key == STORM:
                # This recording stopped at full rain before the storm ended.
                # Its remaining weight is evidence, not a full-duration fit.
                remaining = rows[-1][2].get(STORM, 0)
                if remaining < .5:
                    raise ValueError("Missing simultaneous storm and rain")
                print("full rain with storm still present", remaining)
                continue
            result = ramp([(t, h, wx.get(key, 0)) for t, h, wx in rows])
            print(trial, key, result)
            accelerated = trial == "paired" or (trial in ("source", "restored")) == (key == STORM)
            if (abs(result["minutes"] - (5 if accelerated else 15)) > .1
                    or abs(result["seconds"] - (30 if accelerated else 90)) > 1):
                raise ValueError(f"{trial}: unexpected duration of {key}")
        # early.py stops at first full rain. The other recorder requires three.
        tail = 1 if trial == "restored" else 3
        if any(wx.get("Rain", 0) < .9999 for _, _, wx in rows[-tail:]):
            raise ValueError(f"{trial}: rain did not reach full weight")
        if trial == "paired":
            transition(rows, STORM, "Rain")
            hold = samples("paired_hold")
            if (not hold or hold[0][0] > 2 or hold[-1][0] < 60 or
                    any(not 0 < b[0]-a[0] < 5 for a, b in zip(hold, hold[1:])) or
                    any(wx != {"Rain": 1.0} for _, _, wx in hold)):
                raise ValueError("The completed rain did not hold")
            print("stable rain", len(hold), "samples", round(hold[-1][0], 2), "seconds")
        elif trial == "restored":
            first = next(i for i, (_, _, wx) in enumerate(rows) if STORM not in wx)
            if (not 28 < rows[first][0] < 33 or any(STORM in wx for _, _, wx in rows[first:])
                    or rows[-1][2].get("Rain", 0) < .9999):
                raise ValueError("Storm returned or rain incomplete")
            print("source absent from", round(rows[first][0], 2), "to", round(rows[-1][0], 2))
        elif max(abs(sum(wx.values()) - 1) for _, _, wx in rows) < .5:
            raise ValueError("One-sided control did not expose a mismatch")


def late_trigger():
    rows = samples("fallonly")
    # The first three points precede the remote's conditional write. The
    # subsequent slope measures rate. Wall time to disappearance includes
    # detection and dispatch. Keep the two numbers separate.
    first = next(i for i, (_, _, wx) in enumerate(rows) if .90 < wx.get(STORM, 0) < .985)
    last = next(i for i, (_, _, wx) in enumerate(rows) if STORM not in wx)
    if first < 1 or last <= first or not 30 < rows[last][0] < 36:
        raise ValueError("Missing or late fall trigger")
    if any(STORM in wx for _, _, wx in rows[last:]) or rows[-1][2].get("Rain", 0) < .9999:
        raise ValueError("Storm returned or rain incomplete")
    fall = ramp([(t, h, wx.get(STORM, 0)) for t, h, wx in rows[first+1:]])
    rise = ramp([(t, h, wx.get("Rain", 0)) for t, h, wx in rows])
    if (abs(fall["minutes"]-5) > .1 or abs(rise["minutes"]-15) > .1
            or abs(fall["seconds"]-30) > 1 or abs(rise["seconds"]-90) > 1):
        raise ValueError("Bad selective rate")
    print("detected", round(rows[first][0], 2), "absent", round(rows[last][0], 2), fall, rise)


def guard_controls(log):
    """Replay the four false positives found in the initial evidence review."""
    for label in ("restored", "dest", "paired", "fallonly"):
        def altered(name):
            rows = samples(name)
            if name == label:
                if name == "restored":
                    return samples("source")
                for row in rows:
                    if name == "paired":
                        row[0] *= 2
                    elif name == "fallonly":
                        row[2]["Snow"] = .8
                    elif name == "dest" and "Rain" in row[2]:
                        row[2]["Rain"] = min(.99, row[2]["Rain"])
            return rows
        try:
            verify_trace(log, altered)
        except ValueError as exc:
            if not str(exc).startswith(label + ":"):
                raise
        else:
            raise ValueError(f"{label}: bad evidence passed")
    print("four negative controls rejected")


if __name__ == "__main__":
    archived(ROOT / "gate120r1")
    log = (ROOT / "weather188/weather.log").read_text().splitlines()
    verify_trace(log)
    guard_controls(log)
    print("entry", transition(samples("entry"), "Clear", STORM))
    for trial in ("rain", "brain", "arain"):
        print(trial, transition(samples(trial), STORM, "Rain"))
    compare()
    late_trigger()
    # A rejected request in this run never changed the rain. It is not a
    # completed transition, even though its elapsed interval is long enough.
    try:
        transition(samples("second"), "Rain", STORM)
    except ValueError as exc:
        if str(exc) != "Missing stable destination":
            raise
        print("unchanged rain rejected")
    else:
        raise ValueError("Counted unchanged rain as a storm")
