"""Verify the documented Fire Damage XP comparison against the live stand transcript."""
from pathlib import Path
import re
import sys


def samples(log, start, end):
    rows = []
    hp = None
    cast = False
    for line in log:
        if not (start <= line[:8] <= end) or " -> OK " not in line:
            continue
        command, reply = line.split(" -> OK ", 1)
        if command.endswith("press Combat/IA_Game_Combat_Cast"):
            assert not cast, line
            cast = True
        match = re.search(r"BP_Ogre_\w+ hp=(\d+)", reply)
        if match:
            hp = int(match[1])
        match = re.search(r"\|22:(\d+\.\d+):5\|", reply)
        if match:
            assert cast or not rows, line
            rows.append((round(float(match[1]) * 10_000_000), hp))
            cast = False
    assert len(rows) == 5 and not cast, rows
    return rows


def compare(log):
    baseline = samples(log, "18:02:30", "18:02:55")
    extra = samples(log, "18:07:58", "18:08:22")
    split = samples(log, "18:25:35", "18:26:09")
    assert baseline == [(0, None), (0, None), (0, None), (0, 182), (487831, 176)]
    for case in (extra, split):
        assert [hp for _, hp in case] == [None, None, None, 176, 170]
        assert case[0][0] == 0
        assert case[1][0] > 0 and abs(2 * case[1][0] - case[2][0]) <= 1
    control = baseline[-1][0]
    for index in (3, 4):
        assert extra[index][0] - extra[index-1][0] > control
        assert abs(split[index][0] - split[index-1][0] - control) <= 1
    print("Flare at skill 5 only. Excess hit reward detected in magic115b, absent in the manual magic116a control.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    compare(Path(sys.argv[1]).read_text("utf8").splitlines())
