"""Read the installed KOMP test trace, including actual target damage and character sheet."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2] / ".work/komp112"


def check(log):
    def events(name):
        return re.findall(r"^\d\d:\d\d:\d\d [\d.]+ " + name + r" OK ?(.*)$", log, re.M)

    rows = [dict((int(i), (float(value), int(level))) for i, value, level in
                 re.findall(r"(2[0-5]):([0-9.]+):(\d+)", row)) for row in events("magicskills ")]
    if not all(set(row) == set(range(20, 26)) for row in rows) or len(rows) != 16:
        raise ValueError(f"Expected 16 complete skill reads, got {len(rows)}")
    if rows[0] != rows[1] or events("eventlog ")[:2] != ["", ""]:
        raise ValueError("A failed cast changed a skill or sent a cast event")
    mana = [float(re.search(r"mana=([.0-9]+)", r)[1]) for r in events("xpstate ")]
    if not 0 <= mana[1] <= mana[2] < 13:
        raise ValueError("Expected insufficient mana for the 13 point spell")
    targets = events("training face") + events("training ")
    hp = [int(re.search(r"hp=(\d+)", text)[1]) for text in targets]
    if len(hp) != 6 or [x-y for x, y in zip(hp[:3], hp[3:])] != [6, 6, 35]:
        raise ValueError(f"Unconfirmed hits {hp}")
    for n, (level, expected) in enumerate(((5, .0487831), (105, .0000580), (105, .0005805))):
        start = 2 + 3*n
        samples = rows[start:start+3]
        if {s[22][1] for s in samples} != {level}:
            raise ValueError("Pair crossed a skill level")
        if any(len({s[k] for s in samples}) != 1 for k in (20, 21, 23, 24, 25)):
            raise ValueError("A different school also changed")
        before, miss, hit = (s[22][0] for s in samples)
        for delta in (miss-before, hit-miss):
            if abs(delta-expected) > .00000021:
                raise ValueError(f"Unexpected XP {delta} at {level}")
        print(level, round(miss-before,7), round(hit-miss,7), hp[n], hp[n+3])
    for n, skill in enumerate((20, 24, 23, 21, 25)):
        before, after = rows[10+n:12+n]
        if {k for k in before if before[k] != after[k]} != {skill} or after[skill][0] <= before[skill][0]:
            raise ValueError(f"Wrong school {skill}")
    print("All six schools, failed input and three matched pairs")


if __name__ == "__main__":
    path = ROOT / "magic190c" / "weather.log"
    log = path.read_text("utf8")
    check(log)
    for altered in (re.sub(r"training  OK hp=\d+", "training  OK hp=182", log),
                    log.replace("22:0.0487831:5", "22:0.0000000:5")):
        try:
            check(altered)
        except ValueError as exc:
            print("Control rejected", exc)
        else:
            raise ValueError("Invalid trace passed")
