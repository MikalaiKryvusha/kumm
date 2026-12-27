"""The numbers of finished flights of komp_perffix_bench.py, one line a flight, then the medians of each side: komp_perffix_table.py <kit> <label> ... Reads only, no game."""
import json
from pathlib import Path
import statistics
import sys

NAMES = (("fps", "FPS"), ("low1", "1% low"), ("worstMs", "worst ms"), ("hitches", "hitches"), ("over50", ">50 ms"), ("cpuBusyMs", "CPU ms"), ("gpuBusyMs", "GPU ms"))


def row(folder):
    result = json.loads((Path(folder) / "result.json").read_text("utf-8-sig"))
    scene = result["sessions"][0]["scenes"][0]
    values = {n: scene[n] for n, _ in NAMES}
    frames = (Path(folder) / "perf-frames.csv")
    if frames.is_file():        # the share of frames of 33 ms and more inside the measured time, as the table of issue 110 has it
        import csv
        with frames.open(encoding="utf-8-sig") as f:
            rows = [(float(r["CPUStartQPCTimeInMs"]), float(r["MsBetweenPresents"])) for r in csv.DictReader(f) if r.get("MsBetweenPresents", "NA") != "NA"]
        inside = [ms for at, ms in rows if scene["m0Ms"] <= at <= scene["m1Ms"]]
        if inside:
            values["ge33"] = round(100 * sum(ms >= 33 for ms in inside) / len(inside), 2)
    values |= {"front": scene["notForegroundPct"], "other": scene["otherCoresMax"], "ram": scene["availMinMB"], "gb": scene["privateGB"]}
    return values


if __name__ == "__main__":
    kit, *labels = sys.argv[1:]
    for label in labels:
        found = {}
        for folder in sorted((Path(kit) / "captures/bench").glob(f"*-{label}-*-r[0-9]")):
            side = folder.name.split("-")[-2]
            if (folder / "result.json").is_file():
                found.setdefault(side, []).append(row(folder))
                print(folder.name[16:], found[side][-1])
        for side, rows in found.items():
            print("MEDIAN", label, side, {k: round(statistics.median(r[k] for r in rows), 2) for k in rows[0] if rows[0][k] is not None and all(r.get(k) is not None for r in rows)})
