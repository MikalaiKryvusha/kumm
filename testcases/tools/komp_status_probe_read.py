"""Compare two logs of the measuring copies of KrinikStatus.lua: komp_status_probe_read.py <old UE4SS.log> <new UE4SS.log>.

Prints for each log: the minute totals at the end, the calls above 1 ms of creatures and of the hero, and how many of those
collected garbage. The stage `reset` is the scan of materials. Lines come from komp_status_probe.py.
"""
import re
import statistics
import sys

LINE = re.compile(r"\[KrinikProbe\] (.+?) ([\d.]+) ms (.*?) memory=([+-]\d+)K \| (.*)")
COST = re.compile(r"\[KrinikStatus\] cost (.+?) calls=(\d+) total=([\d.]+) worst=([\d.]+) ms")


def read(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    calls = []
    for label, ms, who, memory, stages in LINE.findall(text):
        found = dict(re.findall(r"(\w+) ([\d.]+)x\d+", stages))
        slots = re.search(r"slots=(\d+)", who)
        calls.append(dict(label=label, ms=float(ms), hero="hero=true" in who, who=who.split(" ")[0], memory=int(memory),
                          reset=float(found.get("reset", 0)), slots=int(slots[1]) if slots else 0))
    totals = {name: (int(n), float(total), float(worst)) for name, n, total, worst in COST.findall(text)}
    return calls, totals


for path in sys.argv[1:3]:
    calls, totals = read(path)
    print("==", path)
    n, ms = sum(t[0] for t in totals.values()), sum(t[1] for t in totals.values())
    print(f"  all handlers {n} calls, {ms:.1f} ms. " + ", ".join(f"{k} {v[0]}: {v[1] / v[0]:.2f} avg {v[2]:.2f} worst" for k, v in sorted(totals.items())))
    for name, group in (("creatures", [c for c in calls if not c["hero"] and c["label"] != "load"]), ("hero", [c for c in calls if c["hero"]])):
        clean, dirty = [c for c in group if c["memory"] >= 0], [c for c in group if c["memory"] < 0]
        top = max((c["ms"] for c in clean), default=0)
        print(f"  {name}: {len(group)} calls above 1 ms, {len(dirty)} of them with garbage collection (worst {max((c['ms'] for c in dirty), default=0):.2f}), "
              f"worst without it {top:.2f}")
        for c in sorted(group, key=lambda c: -c["ms"])[:4]:
            print(f"     {c['label']} {c['ms']:.2f} ms {c['who']} memory {c['memory']:+}K scan {c['reset']:.2f}")
    scans = [c["reset"] for c in calls if c["hero"] and c["label"] in ("settle", "attachment") and c["slots"] >= 30 and c["reset"] > 0.2 and c["memory"] >= 0]
    if scans:
        print(f"  scan of the hero's 30+ slots: median {statistics.median(scans):.2f} ms, {len(scans)} samples")
