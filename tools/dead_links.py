# Links of tracked documents that lead to no file: dead_links.py <repo> [only links with this text ...]. Seat care047, read only.
import re
import subprocess
import sys
from pathlib import Path

root, only = Path(sys.argv[1]), sys.argv[2:]
listed = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "*.md"], cwd=root, capture_output=True).stdout.decode("utf8")
bad = 0
for rel in listed.splitlines():
    path = root / rel
    if not path.exists():
        continue
    for number, line in enumerate(path.read_text("utf8", "replace").splitlines(), 1):
        for link in re.findall(r"\]\((?!http|#|mailto|<)([^)#\s]+)", line):
            if (not only or any(o in link for o in only)) and not (path.parent / link).exists():
                bad += 1
                print(f"{rel}:{number}: {link}")
print(bad, "dead links")
