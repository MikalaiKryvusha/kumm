"""The verdicts of the audit against the list of mods, epic 180: which of them has no verdict, which has never been seen in the game.

komp_verdicts.py <mods.json>           reads ideas/oblivion/VERDICTS.md, exit 1 while a row is missing or open
komp_verdicts.py <mods.json> brief     the counts and the ids of the open ones only

A row: | id | name | verdict | judged by | seen in the game | why, or what is left |
verdict: keep · repair · write anew · take out · open. «keep» wants all three: the code, the records or the files were read, and somebody has seen the effect.
A link has to lead to a file, a verdict without «judged by» is refused, «keep» without «seen» is refused.
"""
import json
from pathlib import Path
import re
import sys

TABLE = Path(__file__).resolve().parents[2] / "ideas/oblivion/VERDICTS.md"
WORDS = {"keep", "repair", "write anew", "take out", "open"}


def read(text):
    rows = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 6 and cells[2].strip("*") in WORDS:
            assert cells[0] not in rows, "twice: " + cells[0]
            rows[cells[0]] = dict(name=cells[1], verdict=cells[2].strip("*"), by=cells[3], seen=cells[4], why=cells[5])
    return rows


def check(rows, mods, base):
    wrong = [f"no row: {m['id']} {m['name']}" for m in mods if m["id"] not in rows]
    known = {m["id"] for m in mods}
    for i, r in rows.items():
        if i not in known:
            wrong.append("not in the pack any more: " + i)
        if r["verdict"] != "open" and r["by"] == "—":
            wrong.append(f"a verdict nobody has judged: {i}")
        if r["verdict"] == "keep" and r["seen"] == "—":
            wrong.append(f"kept and never seen: {i}")
        for link in re.findall(r"\]\(([^)#]+)", " ".join((r["by"], r["seen"], r["why"]))):
            if not link.startswith("http") and not (base / link).exists():
                wrong.append(f"a dead link in {i}: {link}")
    return wrong


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    mods, rows = json.loads(Path(sys.argv[1]).read_text("utf8")), read(TABLE.read_text("utf8"))
    wrong, left = check(rows, mods, TABLE.parent), [i for i, r in rows.items() if r["verdict"] == "open"]
    count = {w: sum(r["verdict"] == w for r in rows.values()) for w in sorted(WORDS)}
    print(len(mods), "mods,", ", ".join(f"{n} {w}" for w, n in count.items()))
    print("open:", " ".join(left))
    if len(sys.argv) == 2:
        print("\n".join(wrong) or "the table is sound")
    raise SystemExit(bool(wrong or left))
