"""Commit your own lines of a file that also holds uncommitted lines of another session, and leave theirs alone.

    python -B -X utf8 tools/commit_lines.py <message file> <file> ... [--lines <shared file> <old text file> <new text file>] ...

Plain files go in whole. For `--lines` the change is made twice: in the version of HEAD, which is committed, and in the working file, where
the lines of the others stay as they are. The old text has to stand exactly once in both. The commit is made with an index of its own, so what
another session has staged is neither taken nor lost. No branch is changed, nothing is reset. The push stays yours.
Trigger: by hand, in the shared KUMM folder. Why: TEAM_CONSTITUTION.md, section 5, and EXP-0753.
"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent


def git(*args, index=None, data=None):
    env = dict(os.environ, **({"GIT_INDEX_FILE": index} if index else {}))
    r = subprocess.run(["git", "-C", str(ROOT), *args], input=data, capture_output=True, env=env)
    if r.returncode:
        sys.exit(f"git {args[0]}: " + (r.stderr + r.stdout).decode("utf8", "replace")[-1500:])
    return r.stdout


def swap(body, old, new, where):
    text = body.decode("utf8")
    crlf = "\r\n" in text
    text = text.replace("\r\n", "\n")
    if text.count(old) != 1:
        sys.exit(f"The old text stands {text.count(old)} times in {where}")
    text = text.replace(old, new)
    return (text.replace("\n", "\r\n") if crlf else text).encode("utf8")


args, plain, lines = sys.argv[1:], [], []
message = args.pop(0)
while args:
    if args[0] == "--lines":
        name, old, new = args[1:4]
        lines.append((name, *(Path(p).read_text("utf8") for p in (old, new))))
        args = args[4:]
    else:
        plain.append(args.pop(0))
with tempfile.TemporaryDirectory(dir=ROOT/".work") as d:
    index = str(Path(d)/"index")
    git("read-tree", "HEAD", index=index)
    if plain:
        git("add", "--", *plain, index=index)
    entries = []
    for name, old, new in lines:
        ours = swap(git("show", "HEAD:" + name), old, new, "HEAD:" + name)
        working = swap((ROOT/name).read_bytes(), old, new, name)
        blob = git("hash-object", "-w", "--stdin", data=ours).decode().strip()
        entries.append((name, blob, working))
        git("update-index", "--cacheinfo", f"100644,{blob},{name}", index=index)
    print(git("diff", "--cached", "--stat", "HEAD", index=index).decode("utf8"))
    git("commit", "-q", "-F", str(Path(message).resolve()), index=index)
    for name, blob, working in entries:
        (ROOT/name).write_bytes(working)
        git("update-index", "--cacheinfo", f"100644,{blob},{name}")
    if plain:
        git("add", "--", *plain)
print(git("log", "--oneline", "-1").decode("utf8").strip())
