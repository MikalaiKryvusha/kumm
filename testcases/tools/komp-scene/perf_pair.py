"""Read the two closed legs of plays/PERF.md. Never launches, writes or repairs a run.

  python -B -I -X utf8 testcases/tools/komp-scene/perf_pair.py F:/ai_sandbox/KUMM_TEMP/p60a
"""
import argparse
from contextlib import redirect_stdout
import csv
import hashlib
from io import StringIO
import json
import math
import os
from pathlib import Path
import statistics
import sys

ROOT = Path(os.environ.get("KUMM_ROOT") or Path.cwd())
sys.path.insert(0, str(ROOT/"tools"))
import komp_showcase

RECIPES = ("b27f6a4bcaabb3b549e92d6960a0ecccfa873ba3272de68b451e9b4aefe04238",
           "db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb")
SEED = "93afe9e9d08da08251a8b070c6770948baf346b220000baee7cb860f30b7e433"
NAMES = {"fps": "FPS", "low1": "1% low FPS", "avgMs": "Mean ms", "p50Ms": "Median ms",
         "p95Ms": "P95 ms", "p99Ms": "P99 ms", "worstMs": "Worst ms", "medianCPU": "Median CPU busy ms",
         "hitches": "Hitches", "over50": "Frames >50 ms", "privateGB": "Private GB at end",
         "availMinMB": "Free MB minimum", "saved": "Save bytes", "growth": "Growth vs seed, bytes"}


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(path):
    raw = path.read_bytes()
    return raw.decode("utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig").strip()


def measured(scene, csv_path):
    """Use the measurement interval only. Ignore loading, the hold and both fades."""
    need(scene["id"] == komp_showcase.ROUTE and scene["type"] == "fly", "wrong route")
    start, stop = scene["m0Ms"], scene["m1Ms"]
    need(0 <= start < stop, "invalid scene interval")
    cpu, pids = [], set()
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if start <= float(row["CPUStartQPCTimeInMs"]) <= stop and row["MsBetweenPresents"] != "NA":
                pids.add(row["ProcessID"])
                cpu.append(float(row["MsCPUBusy"]))
    need(len(pids) == 1 and len(cpu) == scene["frames"] > 0, "missing or mixed measured frames")
    need(all(math.isfinite(x) and x >= 0 for x in cpu), "bad CPU samples")
    result = {k: scene[k] for k in NAMES if k not in ("medianCPU", "saved", "growth")}
    need(all(type(x) in (float, int) and math.isfinite(x) and x >= 0 for x in result.values()), "missing metric")
    need(result["fps"] > 0 and result["privateGB"] > 0 and
         0 < result["p50Ms"] <= result["p95Ms"] <= result["p99Ms"] <= result["worstMs"], "invalid timing")
    return dict(result, medianCPU=statistics.median(cpu))


def save_result(run, seed, sent_ns):
    need(read(run/"exit.txt") == "exit 0", "save run failed")
    originals = json.loads(read(run/"hashes.json"))
    need(len(originals) == 64 and read(run/"verified.txt") == "verified 64", "originals not verified")
    files = [p for p in (run/"after/SaveGames").glob("quicksave*.sav") if p.stat().st_mtime_ns > sent_ns]
    need(len(files) == 1, "need one new gameplay save")
    data = files[0].read_bytes()
    need(data and data != seed, "empty save or unchanged overlay")
    return dict(saved=len(data), growth=len(data)-len(seed))


def leg(series, index, seed, runs):
    suffix = ("a1", "b1")[index]
    label = series.name + suffix
    plan = json.loads(read(series/label/"flights.json"))
    need((plan["recipe"], plan["edition"], plan["language"], plan["hidden"], plan["sides"]) ==
         (RECIPES[index], "full", "ru", False, ["now"]), "wrong build, profile or foreground mode")
    copies = series/("pair"+label)
    raw = (copies/"installation.json").read_bytes()
    need(raw == (copies/"installation.copy.json").read_bytes(), "receipt mismatch")
    state = json.loads(raw)
    need((state["recipeId"], state["profile"], state["language"], state["voice"]) ==
         (RECIPES[index], "full", "ru", "SynthVoiceRu"), "wrong receipt")
    need(not read(series/label/"changed.txt"), "settings or game files changed")
    kept = [x for x in plan["flights"] if x["kept"]]
    need(len(kept) == 1 and kept[0]["sound"] and kept[0]["side"] == "now", "no unique kept leg")
    chosen = kept[0]
    folder = Path(chosen["folder"]).resolve(strict=True)
    tag = label + "-now-r" + str(chosen["round"])
    need(plan["rounds_kept"] == [chosen["round"]] and chosen["label"] == tag
         and folder.name.endswith("-"+tag) and folder.parent == (series/"kit/captures/bench").resolve(),
         "foreign benchmark folder")
    with redirect_stdout(StringIO()):
        komp_showcase.check(folder/"bench.log")
    data = json.loads(read(folder/"result.json"))
    need(data["label"] == tag and data["scenario"] == komp_showcase.NAME and not data["restarts"]
         and data["profile"]["name"] == "own" and data["start"] == "fresh", "unexpected session")
    session, = data["sessions"]
    scene, = session["scenes"]
    warnings = session.get("warnings") or []
    need(session["kind"] == "perf" and session["completed"] == [komp_showcase.ROUTE]
         and all("FixedSeed" in w for w in warnings), "session incomplete or interference warning")
    need(scene["notForegroundPct"] == 0 and scene["frozen"] in (0, "0") and scene["frameGen"] is False,
         "lost focus, frozen world or generated frames")
    report = series/("save"+label+".log")
    need(read(report).startswith("OK"), "missing quicksave acknowledgment")
    result = measured(scene, folder/"perf-frames.csv")
    stamp = report.stat()
    result.update(save_result(runs/("save"+label), seed, getattr(stamp, "st_birthtime_ns", stamp.st_ctime_ns)))
    need(plan["gpu"] and plan["settings"], "missing hardware or settings evidence")
    need(float(scene["cond"]["hour"]) == 18.25 and scene["cond"]["weather"] == "Clear", "wrong flight conditions")
    return result, (plan["settings"], plan["gpu"]), warnings


def table(left, right):
    rows = ["| Metric | A1 0.5.0 | B1 d20 | B1 - A1 | Change |", "|---|---:|---:|---:|---:|"]
    for key, title in NAMES.items():
        a, b = left[key], right[key]
        pct = f"{100*(b-a)/a:+.2f}%" if a > 0 else "—"
        rows.append(f"| {title} | {a:.3f} | {b:.3f} | {b-a:+.3f} | {pct} |")
    return "\n".join(rows)


def compare(series, root=ROOT):
    seed = (root/".work/save276/overlay_clean/quicksave.sav").read_bytes()
    need(hashlib.sha256(seed).hexdigest() == SEED, "different seed")
    a, b = [leg(series, i, seed, root/".work/sliders8/runs") for i in range(2)]
    need(a[1] == b[1], "settings, GPU, weather or hour changed")
    return table(a[0], b[0]) + "\n" + "\n".join(sorted(set(a[2] + b[2])))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("series", type=Path)
    try:
        print(compare(cli.parse_args().series.resolve(strict=True)))
    except (OSError, KeyError, ValueError, TypeError, IndexError, AttributeError) as exc:
        sys.exit(f"INCOMPLETE: {exc}")
