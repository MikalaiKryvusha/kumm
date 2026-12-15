"""Check the real Full weather trace against plan 86. See report storm189."""
import csv
import json
from pathlib import Path
import runpy
import statistics

tools = Path(__file__).parent
weather = runpy.run_path(str(tools / "komp040_storm188.py"))
storm = weather["STORM"]


def check_trace(samples):
    if not samples or not all(d > 5000 for t, h, wx, d in samples):
        raise ValueError("No departure")
    last = max(i for i, (_, _, wx, _) in enumerate(samples) if wx.get(storm) == 1)
    after = samples[last:]
    if after[-1][2] != {"Rain": 1.0}:
        raise ValueError("Incomplete rain")
    absent = next(i for i, (_, _, wx, _) in enumerate(after) if storm not in wx)
    if any(storm in wx for _, _, wx, _ in after[absent:]):
        raise ValueError("Storm returned")
    for effect, expected in ((storm, 5), ("Rain", 15)):
        result = weather["ramp"]([(t, h, wx.get(effect, 0)) for t, h, wx, _ in after])
        if abs(result["minutes"] - expected) > .1 or abs(result["seconds"] - expected * 6) > 1:
            raise ValueError(result)
        print(effect, result)


if __name__ == "__main__":
    root = weather["ROOT"]
    for folder, name in (("storm189", "east"), ("storm189b", "natural"), ("storm189c", "natural")):
        path = root / folder
        points = [json.loads(row) for row in (path / (name + ".jsonl")).read_text().splitlines()]
        try:
            check_trace(points)
        except (ValueError, StopIteration) as error:
            if folder == "storm189c":
                raise
            print(folder, "rejected", error)
        else:
            if folder != "storm189c":
                raise ValueError("Bad control accepted")
    log = (path / "weather.log").read_text(encoding="utf8")
    blends = [line.split("OK ")[-1] for line in log.splitlines() if " blend read OK " in line]
    normal = "rain=0.25000000 storm=0.25000000"
    fast = "rain=0.25000000 storm=0.08333334"
    if list(dict.fromkeys(blends)) != [normal, fast] or blends[-1] != normal:
        raise ValueError(blends)
    with (path / "departure.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    if {r["ProcessID"] for r in rows} != {(path / "game.txt").read_text().strip()}:
        raise ValueError("Wrong capture")
    intervals = [float(r["MsBetweenPresents"]) for r in rows]
    print("frames", len(rows), "FPS", round(1000/statistics.mean(intervals), 2),
          "median CPU", statistics.median(float(r["MsCPUBusy"]) for r in rows),
          "maximum interval", max(intervals))
