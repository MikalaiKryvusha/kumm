"""A lap through the streets of Bruma that measures the frames: what does a new thing in the town cost.

  bruma_lap.py route                       the way and its length
  SEAT=seat bruma_lap.py run RUN N LABEL [HOLD s]    one lap in the open game of a protected run, its frames go to .work/bench/bruma/RUN_LABEL.csv
  bruma_lap.py table RUN_A.csv RUN_B.csv ...         a table of the laps, one row for each stretch

[OWNER] 1 January 2027, 15:19 Minsk: a small round of the streets, from the main gate to the right to the smith, there to the upper tier and from it down to
the monument and the main gate, kept in the project for later. His words stand in PROJECT_HISTORY.md, tree-gift. <!-- attribution-ok: verbatim there -->

The way goes over the path grid of the game, grid.py, so people can walk it too. lap.lua lets the hero run it, stand still first, rule 7 of HOUSE_RULES.md.
Use the settings of KRINIK, the game in front, nothing beside it. Compare laps in turns, with, without, with, without: people and weather differ from lap to lap.
"""
import heapq
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path("D:/work/ai_sandbox/KUMM")
HERE = Path(__file__).resolve().parent
BENCH = ROOT/".work/bench/bruma"
# A stretch begins at its point. The smith is Hammer and Axe, the upper tier Nord Winds and the Jerall View Inn, the doors of the game.
STOPS = [("ulica", (39560, -209620)), ("kuznec", (37799, -215650)), ("verh", (34850, -211780)), ("gostinica", (34480, -208779)), ("pamyatnik", (36250, -208900)), ("vorota", (39560, -209620))]
SAID = {"ulica": "от ворот к кузнецу", "kuznec": "от кузнеца на верхний ярус", "verh": "верхний ярус", "gostinica": "вниз к памятнику", "pamyatnik": "площадь и ворота"}


def way():
    """Every point of the lap, a name where a stretch begins."""
    import grid
    points, ways = grid.town()

    def near(p):
        return min(points, key=lambda k: math.hypot(points[k][0]-p[0], points[k][1]-p[1]))

    def between(a, b):
        far, back, heap = {a: 0.}, {}, [(0., a)]
        while heap:
            d, k = heapq.heappop(heap)
            if k == b:
                break
            for n, cm in ways[k].items():
                if d+cm < far.get(n, math.inf):
                    far[n], back[n] = d+cm, k
                    heapq.heappush(heap, (d+cm, n))
        line = [b]
        while line[-1] != a:
            line.append(back[line[-1]])
        return line[::-1]
    begin = points[near(STOPS[0][1])]
    out = [(*map(round, begin), STOPS[0][0])]
    for (_, a), (name, b) in zip(STOPS, STOPS[1:]):
        line = [points[k] for k in between(near(a), near(b))]
        out += [(*map(round, p), "") for p in line[1:-1]] + [(*map(round, line[-1]), name)]
    return out


def ask(run, n, script, arg):
    done = subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT/"testcases/tools/komp-scene/trial/lua_once.py"), run, str(n), str(script), arg],
                          capture_output=True, text=True, encoding="utf8", cwd=ROOT, env={**os.environ, "TEMP": str(ROOT/".work/tmp"), "TMP": str(ROOT/".work/tmp")})
    if done.returncode or "FAULT" in done.stdout:
        sys.exit(done.stdout[-700:]+done.stderr[-700:])
    return done.stdout.splitlines()[0][9:], int(re.findall(r"next (\d+)", done.stdout)[-1])


def lap(run, n, label, hold):
    BENCH.mkdir(parents=True, exist_ok=True)
    file, line = BENCH/f"{run}_{label}.csv", way()
    x, y, z, _ = line[0]
    print(*ask(run, n, HERE/"lap_start.lua", f"{x} {y} {z} {line[1][0]} {line[1][1]}"))
    n += 1
    print(*ask(run, n, HERE/"lap.lua", f"{hold} {file.as_posix()} " + " ".join(f"{a},{b},{c}" + (f":{name}" if name else "") for a, b, c, name in line)))
    n += 1
    length = sum(math.dist(a[:2], b[:2]) for a, b in zip(line, line[1:]))
    time.sleep(hold+length/620)      # nobody runs faster, the questions come late so that they do not fall into the lap
    for _ in range(12):
        said, n = ask(run, n, HERE/"lap.lua", "state")
        if not said.startswith(("standing", "running")):
            break
        time.sleep(9)
    print(label, said, file.name)
    print("next", n)


def read(file):
    rows = [row.split(",") for row in Path(file).read_text("utf8").splitlines()[1:]]
    return [(float(ms), part) for _, ms, part in rows]


def one(ms):
    """Frames a second over the whole time, the frames a second of the slowest hundredth, frames over 50 ms, the longest."""
    slow = sorted(ms)[-max(1, len(ms)//100):]
    return 1000*len(ms)/sum(ms), 1000*len(slow)/sum(slow), sum(m > 50 for m in ms), max(ms)


def table(files):
    laps = {Path(f).stem: read(f) for f in files}
    width = max(map(len, laps))
    for part in ["", *SAID]:
        print(SAID.get(part, "весь круг"))
        for name, rows in laps.items():
            ms = [m for m, p in rows if not part or p == part]
            if ms:
                fps, low, long, worst = one(ms)
                print(f"  {name:{width}}  {fps:5.1f} FPS   1 % худших {low:5.1f}   кадров дольше 50 мс {long:3}   самый долгий {worst:4.0f} мс   {sum(ms)/1000:5.1f} с")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    if sys.argv[1] == "route":
        line = way()
        print(len(line), "points,", round(sum(math.dist(a[:2], b[:2]) for a, b in zip(line, line[1:]))/100), "metres", *(f"{a},{b},{c}{':'+d if d else ''}" for a, b, c, d in line))
    elif sys.argv[1] == "run":
        lap(sys.argv[2], int(sys.argv[3]), sys.argv[4], float(sys.argv[5]) if len(sys.argv) > 5 else 30)
    else:
        table(sys.argv[2:])
