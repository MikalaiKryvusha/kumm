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


def changes(path):
    """Summarize one play log. This is diagnostic evidence, never authority to send input.

    [TESTED: 2027-01-01 · 36 live journals · testcases/reports/2027-01-01_agent_tools.md]
    The final recorded step need not be the last one in the planned case.
    """
    result = {"log": path.name, "observations": {}}
    pending = False
    with path.open(encoding="utf-8-sig") as src:
        for index, line in enumerate(src, 1):
            row = json.loads(line)
            where = f"{path.name}:{index}"
            check(isinstance(row, dict) and row.get("at") and "stop" not in result, where)
            pending = True
            if "screen" in row:
                # Do not echo inventory contents, actor lists, or process identifiers.
                screen = row["screen"]
                check(isinstance(screen, dict) and "ask" in row, where)
                result["screen"] = {key: screen[key] for key in
                                    ("window", "active", "free", "dead", "hp", "focus", "why")
                                    if key in screen}
                result["screen"]["time"] = row["at"]
                continue
            if "step" not in row:
                check("key" in row or "late_read_s" in row, where)
                continue
            step = row["step"]
            check(isinstance(step, str) and step.strip() and isinstance(row.get("line"), int), where)
            pending = False
            if "stopped" in row:
                result["stop"] = {key: row[key] for key in ("line", "step", "stopped", "at")}
                continue
            check(row.get("timing") in ("ok", "SLOW") and "ops" in row and "seconds" in row, where)
            result["last_step"] = step.strip()
            fields = step.split()
            verb = fields[0]
            if verb in ("use", "put", "take", "enter", "go", "jump", "message", "cmd", "close"):
                result["last_action"] = {"step": step.strip(), "at": row["at"]}
            # play.py emits these rows only after verifying the expected value.
            if verb in ("have", "stage", "running", "cell"):
                check(len(fields) == {"have": 4, "stage": 3, "running": 3, "cell": 2}[verb], where)
                key = " ".join(fields[:-1])
                value = fields[-1] if verb == "cell" else int(fields[-1])
                series = result["observations"].setdefault(key, [])
                if not series or series[-1] != value:
                    series.append(value)
    check(not pending and ("last_step" in result or "stop" in result), f"{path.name}: incomplete play")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--changes", action="store_true", help="summarize play.py JSONL files separately")
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        reader = changes if args.changes else measure
        result = [reader(path) for path in args.runs]
    except (OSError, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"Incomplete timing evidence: {exc}")
    print(json.dumps(result, indent=None if args.changes else 2, ensure_ascii=not args.changes))
    if args.changes and any("stop" in item for item in result):
        sys.exit(1)


if __name__ == "__main__":
    main()
