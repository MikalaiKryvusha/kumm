"""What has been proven stays proven while its files are the same. House rule 63, KRINIK 30 December 2026 17:49.

  komp_evidence.py status PACK                       every case: holds, open again (which files changed) or never passed
  komp_evidence.py ask CASE PACK                     exit 0 when a run is needed, exit 3 when it is proven on the same files
  komp_evidence.py pass CASE PACK REPORT NAME...     store a pass, NAME is a part of the path of the files the case depends on
  komp_evidence.py seen CASE WORDS                   somebody has looked at the pictures of the case, WORDS say what is on them

A play that made pictures stores them with its pass, and the case stays open under «look» until the line seen. The model of the game
proves that a thing is there, only an eye proves how it looks. Coordinator 49, 30 December 2026 18:20, a crab that no picture showed.

PACK is a build folder with catalog.json, .work/komp051/d20. The ledger is testcases/komp_evidence.json, one row a case.
A build with other files opens only the cases of those files. A run of a proven case needs a new reason, not a new build.
[TESTED: 2026-12-30 · test_komp_evidence.py, five cases, a changed file and a foreign name go red · testcases/reports/2026-12-30_coord060.md]
"""
import hashlib
import json
from pathlib import Path
import sys
import time

LEDGER = Path(__file__).resolve().parents[1]/"komp_evidence.json"


def files(pack, names):
    """{path: digest} of every file of the pack whose path carries one of the names, all variants together."""
    catalog = json.loads((Path(pack)/"catalog.json").read_bytes())
    found = {}
    for name in names:
        hits = {a["path"] + "|" + a["sha256"][:16]: a["sha256"] for a in catalog["artifacts"].values() if name.lower() in a["path"].lower()}
        if not hits:
            raise ValueError(f"no file of {pack} carries «{name}»")
        found |= hits
    return found


def digest(found):
    return hashlib.sha256("\n".join(sorted(found)).encode()).hexdigest()


def load(ledger=LEDGER):
    return json.loads(ledger.read_text("utf8")) if ledger.exists() else {}


def state(case, pack, ledger=LEDGER):
    """("open"|"look"|"holds"|"changed", words)"""
    row = load(ledger).get(case)
    if not row:
        return "open", "never passed"
    now = files(pack, row["names"])
    if digest(now) == row["digest"] and row.get("look") and not row.get("seen"):
        return "look", "nobody has looked at " + ", ".join(row["look"])
    if digest(now) == row["digest"]:
        return "holds", f"{row['report']}, {row['at']}, build {row['build']}"
    old = set(row["files"])
    return "changed", ", ".join(sorted({k.split("|")[0].rsplit("/", 1)[-1] for k in old ^ set(now)}))


def store(case, pack, report, names, ledger=LEDGER, look=()):
    found, rows = files(pack, names), load(ledger)
    rows[case] = dict(names=list(names), digest=digest(found), files=sorted(found), report=report, build=Path(pack).name,
                      at=time.strftime("%Y-%m-%d %H:%M"))
    if look:
        rows[case]["look"] = list(look)
    ledger.write_text(json.dumps(dict(sorted(rows.items())), ensure_ascii=False, indent=1) + "\n", "utf8")
    return rows[case]


def seen(case, words, ledger=LEDGER):
    rows = load(ledger)
    if len(words.split()) < 3:
        raise ValueError("say what is on the picture")
    rows[case]["seen"] = f"{time.strftime('%Y-%m-%d %H:%M')} {words}"
    ledger.write_text(json.dumps(dict(sorted(rows.items())), ensure_ascii=False, indent=1) + "\n", "utf8")


def main(what, *rest):
    if what == "status":
        for case in load():
            print(f"{case:12} {state(case, rest[0])[0]:8} {state(case, rest[0])[1]}")
    elif what == "ask":
        how, words = state(rest[0], rest[1])
        print(rest[0], how, words)
        raise SystemExit(3 if how == "holds" else 0)
    elif what == "seen":
        seen(rest[0], " ".join(rest[1:]))
        print(rest[0], "looked at")
    elif what == "pass":
        case, pack, report, *names = rest
        print(case, "stored,", len(store(case, pack, report, names)["files"]), "files")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("status", "ask", "pass", "seen"):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
