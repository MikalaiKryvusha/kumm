"""What TesSyncMapInjector (Nexus 1272) really changed in a start of the game, read from kept copies of UE4SS.log. No game. KUMM bug 281, epic 180 queue 2.

komp_syncmap_log.py <UE4SS.log or folder with such logs> ...

The mod writes for every form of the SyncMap files the model the game had before and the one it puts there. For each log: forms in the files, forms the game
knew already, forms where the two differ, forms the game did not know, and how long the work took.
"""
import re
import sys
from pathlib import Path

LINE = re.compile(r"^\[(\S+ \S+)\] \[Lua\] \[BB's TesSyncMapInjector [^\]]+\] (.*)$")
FORM = re.compile(r'>> (\d+) mesh: "(.*)"$')
OVER = re.compile(r'^Override: (\d+) was "(.*)" is now "(.*)"$')


def seconds(stamp):
    h, m, s = stamp.split()[1].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def read(file):
    wanted, before, times = {}, {}, []
    for line in file.read_text("utf8", "replace").splitlines():
        hit = LINE.match(line)
        if not hit:
            continue
        stamp, text = hit.groups()
        times.append((seconds(stamp), text))
        if form := FORM.search(text):
            wanted[form[1]] = form[2]
        if over := OVER.match(text):
            before[over[1]] = over[2]
            if over[3] != wanted.get(over[1]):
                print("  a line that does not fit:", text[:160])
    if not wanted:
        return None
    changed = {k: (before[k], v) for k, v in wanted.items() if k in before and before[k] != v}
    new = {k: v for k, v in wanted.items() if k not in before}
    start = next(t for t, text in times if "Loading plugin list" in text)
    return wanted, before, changed, new, len(times), times[-1][0] - start


def main(paths):
    files = [f for p in map(Path, paths) for f in (sorted(p.rglob("UE4SS.log")) if p.is_dir() else [p])]
    for file in files:
        got = read(file)
        if not got:
            continue
        wanted, before, changed, new, lines, took = got
        print(f"{file.parent.parent.name}: forms {len(wanted)} · known to the game before {len(before)} · changed by the mod {len(changed)} · unknown to the game {len(new)}"
              f" · {lines} lines · {took * 1000:.0f} ms")
        for k, pair in list(changed.items())[:5]:
            print("  changed", hex(int(k)), pair)
        for k, v in list(new.items())[:5]:
            print("  new", hex(int(k)), v)


if __name__ == "__main__":
    if not sys.argv[1:]:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
