"""Measure closed protected desk runs. Read only. See AUTOMATION.md.

The reply interval includes both transports and the engine. A gap may contain
deliberate decisions, setup or a mandatory hold. Neither is a frame-time sample.
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def stamp(path):
    return path.stat().st_mtime_ns


def read(path):
    return json.loads(path.read_bytes())


def terminal(root, who, op, number, request):
    """A final request has its own recovery evidence, never a normal reply."""
    for name, value in (("exit.txt", "exit 0"), ("verified.txt", f"verified {who['files']}")):
        data = (root / name).read_bytes()
        encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        check(data.decode(encoding).strip() == value, name)
    if op == "end":
        check(not any(root.glob("menu_exit.*")), "unexpected menu evidence")
        return
    intent = read(root / "menu_exit.intent")
    result = read(root / "menu_exit.result")
    process = result["process"]
    check(intent["identity"] == who and intent["op"] == number and
          intent["review"] == number - 1 and request["arg"]["review"] == number - 1 and
          read(root / f"op{number-1:03}.json")["op"] == "menu_review" and
          request["arg"]["dialog"] == intent["dialog"] == read(root / f"op{number-1:03}.out") and
          request["arg"]["label"] == intent["label"],
          "exit identity or review")
    check(process["pid"] == who["pid"] and process["birth"] == intent["birth"] and
          process["death"] > process["birth"] and process["code"] == result["guard"] == 0 and
          result["restored"] == who["files"] and result["reply"] == "ACK", "exit result")


def measure(root):
    """Require a full contiguous history. Preserve the operation behind each gap."""
    who = read(root / "channel-identity.json")
    check(who["session"] and who["pid"] > 0 and who["files"] > 0 and
          Path(who["folder"]).name == root.name, "wrong folder or identity")
    last = stamp(root / "active")
    files = {f.name for f in root.glob("op*.*")
             if re.fullmatch(r"op\d+\.(json|intent|out|prepare)", f.name)}
    count = sum(name.endswith(".json") for name in files)
    expected = {f"op{i:03}.{ext}" for i in range(1, count + 1)
                for ext in (("json", "intent") if i == count else ("json", "intent", "out"))}
    check(count >= 2 and files == expected, "missing or extra record")
    rows = []
    for i in range(1, count + 1):
        req = root / f"op{i:03}.json"
        intent = req.with_suffix(".intent")
        raw = req.read_bytes()
        job = json.loads(raw)
        op = job["op"]
        check(raw == intent.read_bytes() and job["identity"] == who, f"op{i} crossed intent")
        start, dispatch = stamp(req), stamp(intent)
        check(last <= start <= dispatch, f"op{i} request chronology")
        check((i == count) == (op in ("menu_exit", "end")), f"op{i} terminal order")
        if i == count:
            terminal(root, who, op, i, job)
            break
        out = req.with_suffix(".out")
        end = stamp(out)
        check(dispatch <= end, f"op{i} reply chronology")
        value = read(out)
        check(value and (not isinstance(value, str) or
              not value.startswith(("HOLD", "ERROR", "REJECTED", "OK HOLD", "OK ERROR"))),
              f"op{i} unsuccessful reply")
        rows.append(dict(index=i, op=op, gap_ns=start-last, reply_ns=end-start))
        last = end
    replies = [r["reply_ns"] for r in rows]
    return dict(run=root.name, replies=len(rows), terminal=op,
                reply_s=round(sum(replies)/1e9, 3),
                median_ms=round(statistics.median(replies)/1e6, 3),
                gap_s=round(sum(r["gap_ns"] for r in rows)/1e9, 3),
                longest=[dict(before=r["index"], op=r["op"], seconds=round(r["gap_ns"]/1e9, 3))
                         for r in sorted(rows, key=lambda x: -x["gap_ns"])[:3]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        result = [measure(path) for path in args.runs]
    except (OSError, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"Incomplete timing evidence: {exc}")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
