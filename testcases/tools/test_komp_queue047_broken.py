"""The test of the queue against four broken copies of the queue, each with one of its questions taken out: every one has to be found. No game is started."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_komp_queue047 as t  # noqa: E402

q = t.q
whole = {n: getattr(q.Queue, n) for n in ("alive", "answers", "closed", "ended")}
run, sleep, roster, missed = q.subprocess.run, q.time.sleep, q.ROSTER, []
for name in ("", *whole):
    for n, f in whole.items():
        setattr(q.Queue, n, f)
    if name:
        setattr(q.Queue, name, lambda *_: None)
    said = io.StringIO()
    with redirect_stdout(said):
        bad = t.main()
    q.subprocess.run, q.time.sleep, q.ROSTER = run, sleep, roster
    missed += [name or "the sound copy is red"] if bool(bad) != bool(name) else []
    print("without " + name if name else "whole", "->", re.findall(r"^FAIL (.*?) ·", said.getvalue(), re.M) or "green")
print("RESULT", f"NOT FOUND: {missed}" if missed else "ALL PASS")
raise SystemExit(len(missed))
