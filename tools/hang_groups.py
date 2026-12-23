"""Threads of a hanging game grouped by what they do: hang_groups.py <stacks.txt of hang_stacks.py>   the rare stacks last, one thread each.

A hang has one waiting thread that matters and one that should have finished. Two hundred sleepers hide it, so equal stacks become one line:
how many, one thread number, the first place and the first three places inside the game or a mod. First used on the dumps in bugs/202_komp_load_hang.md.
"""
from collections import Counter
import re
import sys

stacks, now = {}, None
for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
    m = re.match(r"#\d+ tid=(\d+) rip=(\S+)", line)
    if m:
        now = stacks.setdefault(m[1], [m[2]])
    elif now is not None and line.strip():
        now.append(line.strip())
count, one = Counter(), {}
for thread, rows in stacks.items():
    own = [r for r in rows[1:] if not re.match(r"(ntdll|KERNELBASE|kernel32|win32u|USER32)\.", r, re.I)]
    key = (rows[0], *own[:3])
    count[key] += 1
    one[key] = thread
for key, n in count.most_common():
    print(f"{n:4} tid {one[key]:>6}  " + "  ".join(p.replace("OblivionRemastered-Win64-Shipping.exe", "exe") for p in key))
