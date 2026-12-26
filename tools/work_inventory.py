"""What fills KUMM/.work: own bytes by folder of the second level, hard links counted once, and the kinds of the big files. work_inventory.py [root]. Reads only."""
import collections
import os
from pathlib import Path
import sys
import time

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "D:/work/ai_sandbox/KUMM/.work")
seen, own, count, newest = {}, collections.Counter(), collections.Counter(), {}
kinds, big = collections.defaultdict(collections.Counter), []
stack = [ROOT]
while stack:
    try:
        entries = list(os.scandir(stack.pop()))
    except OSError:
        continue
    for e in entries:
        try:
            if e.is_symlink() or e.is_junction():
                continue
            if e.is_dir(follow_symlinks=False):
                stack.append(e.path)
                continue
            s = os.stat(e.path, follow_symlinks=False)
        except OSError:
            continue
        parts = Path(e.path).relative_to(ROOT).parts
        key = "/".join(parts[:2]) if len(parts) > 2 else parts[0]
        count[key] += 1
        newest[key] = max(newest.get(key, 0), s.st_mtime)
        if s.st_nlink > 1:                          # a file of several names belongs to those folders together
            seen.setdefault((s.st_dev, s.st_ino), [s.st_size, s.st_nlink, collections.Counter()])[2][key] += 1
            continue
        own[key] += s.st_size
        if s.st_size > 5e6:
            kinds[key][Path(e.path).suffix.lower()] += s.st_size
        if s.st_size > 2e8:
            big.append((s.st_size, e.path))
inside = outside = 0
for size, links, where in seen.values():
    if sum(where.values()) < links:
        outside += size                             # linked from beyond the root too
    else:
        inside += size
    if len(where) == 1 and sum(where.values()) == links:
        own[next(iter(where))] += size
print("own bytes, links of one folder included: %.1f GB, shared between folders here %.1f GB, linked from outside %.1f GB" % (sum(own.values()) / 1e9, inside / 1e9, outside / 1e9))
for key, size in own.most_common(110):
    print("%7.2f GB %6d files %s  %s  %s" % (size / 1e9, count[key], time.strftime("%m-%d %H:%M", time.localtime(newest[key])), key, " ".join("%s:%.1f" % (k, v / 1e9) for k, v in kinds[key].most_common(3))))
print("--- single files over 200 MB")
for size, path in sorted(big, reverse=True)[:70]:
    print("%6.2f %s" % (size / 1e9, path))
print("--- the biggest shared files and who names them")
for size, links, where in sorted(seen.values(), key=lambda x: -x[0])[:12]:
    print("%6.2f %d links: %s" % (size / 1e9, links, ", ".join(where)))
