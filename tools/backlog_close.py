"""Close backlog documents: DONE in the name, a status section, the links in both repositories. Seat care047, 24 December 2026.

backlog_close.py <list.json> check               says what would change, touches nothing
backlog_close.py <list.json> go <message.txt>    does it and commits at once, the index of a repository is shared with other seats

list.json: [{"doc": "KUMM/bugs/172_komp_launcher_menu.md", "in": "pack 0.4.0", "did": "...", "seen": "... [report](../testcases/reports/x.md)"}]

- Nothing is staged before all files are written, then one commit. A repository with staged lines of somebody else is refused.
- Every tracked document of both repositories that names the old file gets the new name, code is only printed. A file with somebody else's uncommitted
  lines is committed with the renamed links alone, its other lines stay in the working copy.
- HOUSE_RULES.md and MASTER_PLAN.md are never written, their links are printed. A document they name gets "keep": 1, its status without a new name.
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re
import subprocess
import sys

HOME = Path("D:/work/ai_sandbox")
REPOS = {"KUMM": HOME / "KUMM", "OblivionRemastered": HOME / "OblivionRemastered"}
KEEP_OUT = {"HOUSE_RULES.md", "MASTER_PLAN.md"}
TEXT = (".md", ".html")
DECISIONS = re.compile(r"(?im)^#+ .*(decisions made without|решения без владельца)")


def git(repo, *args, data=None):
    done = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=REPOS[repo], input=data, capture_output=True)
    if done.returncode:
        raise SystemExit(f"git {' '.join(args[:3])}: {(done.stderr + done.stdout).decode('utf8', 'replace')}")
    return done.stdout


def done_name(name):
    number = re.match(r"(\d+)_(.+)", name)
    return f"{number[1]}_DONE_{number[2]}" if number else f"DONE_{name}"


def closing(text, row, stamp):
    """The document with one line under its title and the status section at its end."""
    end = "\r\n" if "\r\n" in text[:2000] else "\n"
    lines = text.replace("\r\n", "\n").rstrip("\n").split("\n")
    title = next(i for i, l in enumerate(lines) if l.lstrip("﻿").startswith("# "))
    lines[title + 1:title + 1] = ["", f"> ✅ **DONE, {row['in']}.** The section at the end says how it was verified, the status lines below are history."]
    if not DECISIONS.search(text):
        lines += ["", "## Decisions made without the owner", "", row.get("alone", "None recorded in this document.")]
    lines += ["", f"## ✅ STATUS: DONE ({stamp})", "", f"- What was done: {row['did']}", f"- Where: {row['in']}.", f"- How verified: {row['seen']}"]
    if row.get("left"):
        lines.append(f"- Not covered: {row['left']}")
    return end.join(lines) + end


def commit(repo, moved, plain, blobs, message):
    tracked = set(git(repo, "ls-files", "--", *moved).decode("utf8").splitlines()) if moved else set()
    git(repo, "add", "-A", "--", *plain, *[rel for rel in moved if (REPOS[repo] / rel).exists() or rel in tracked])
    if blobs:
        git(repo, "update-index", "--index-info", data="".join(blobs).encode("utf8"))
    print(f"{repo}: {len(git(repo, 'diff', '--cached', '--name-only').decode('utf8').splitlines())} files staged")
    print(git(repo, "commit", "-F", message).decode("utf8", "replace")[:300])


def main():
    rows, go = json.loads(Path(sys.argv[1]).read_text("utf8")), sys.argv[2] == "go"
    stamp = datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M +03:00")
    names, wrong = {}, []
    for row in rows:
        repo, _, rel = row["doc"].partition("/")
        path = REPOS[repo] / rel
        if not path.exists() or "DONE" in path.name:
            wrong.append(f"no open document: {row['doc']}")
        elif path.name in names:
            wrong.append(f"two documents share a name: {path.name}")
        else:
            names[path.name] = path.name if row.get("keep") else done_name(path.name)
        for link in re.findall(r"\]\((?!http)([^)#]+)", row["did"] + row["seen"] + row.get("left", "") + row.get("alone", "")):
            if not (path.parent / link).exists():
                wrong.append(f"a dead link for {path.name}: {link}")
    for repo in REPOS:
        if go and git(repo, "diff", "--cached", "--name-only"):
            wrong.append(f"{repo}: somebody has staged files, try again in a minute")
    if wrong:
        raise SystemExit("\n".join(wrong))
    # one name inside another, 88_epic86_trailer.md in x88_epic86_trailer.md, is no hit
    find = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, sorted(names, key=len, reverse=True))) + r")(?![\w-])")
    swap = lambda text: find.sub(lambda m: names[m[1]], text)

    moved = {repo: [] for repo in REPOS}
    for row in rows:
        repo, _, rel = row["doc"].partition("/")
        old = REPOS[repo] / rel
        new = old.with_name(names[old.name])
        print(f"{'close' if go else 'would close'}  {row['doc']}  ->  {new.name}")
        if go:
            if new != old:
                old.rename(new)
            new.write_bytes(swap(closing(new.read_bytes().decode("utf8"), row, stamp)).encode("utf8"))
            moved[repo] += sorted({rel, new.relative_to(REPOS[repo]).as_posix()})

    for repo, root in REPOS.items():
        plain, blobs = [], []
        dirty = {l[3:].strip('"') for l in git(repo, "status", "--porcelain", "-uno").decode("utf8").splitlines() if l[1] == "M"}
        for rel in git(repo, "grep", "-l", "-I", "-F", *[x for n in names for x in ("-e", n)]).decode("utf8").splitlines():
            path = root / rel
            if not path.exists() or rel in moved[repo]:
                continue
            if path.suffix.lower() not in TEXT:
                print(f"code, its bytes may be in a pack, left alone: {repo}/{rel}")
                continue
            text = path.read_bytes().decode("utf8")
            fresh = swap(text)
            if fresh == text:
                continue
            if path.name in KEEP_OUT:
                print(f"not mine, names {sorted(set(find.findall(text)))}: {repo}/{rel}")
                continue
            print(f"links {len(find.findall(text)):3}  {repo}/{rel}{'  (others have uncommitted lines there)' if rel in dirty else ''}")
            if not go:
                continue
            path.write_bytes(fresh.encode("utf8"))
            if rel in dirty:
                head = swap(git(repo, "show", "HEAD:" + rel).decode("utf8")).encode("utf8")
                blob = git(repo, "hash-object", "-w", "--stdin", data=head).decode().strip()
                blobs.append(f"{git(repo, 'ls-files', '-s', '--', rel).decode().split()[0]} {blob}\t{rel}\n")
            else:
                plain.append(rel)
        if go and (moved[repo] or plain or blobs):
            commit(repo, moved[repo], plain, blobs, str(Path(sys.argv[3]).resolve()))


if __name__ == "__main__":
    if sys.argv[2:] != ["check"] and not (len(sys.argv) == 4 and sys.argv[2] == "go"):
        raise SystemExit(__doc__)
    main()
