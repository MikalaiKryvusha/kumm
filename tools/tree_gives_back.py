# What a folder gives back when it goes: bytes of files with no name outside of it. tree_gives_back.py <folder> ... Seat care047, read only.
import os
import sys
from collections import Counter

for top in sys.argv[1:]:
    seen, size, links = Counter(), {}, {}
    for here, dirs, files in os.walk(top):
        dirs[:] = [d for d in dirs if not os.path.islink(os.path.join(here, d)) and not os.path.isjunction(os.path.join(here, d))]
        for f in files:
            try:
                s = os.stat(os.path.join(here, f), follow_symlinks=False)
            except OSError:
                continue
            key = (s.st_dev, s.st_ino)
            seen[key] += 1
            size[key], links[key] = s.st_size, s.st_nlink
    own = sum(size[k] for k, n in seen.items() if links[k] <= n)
    print(f"{own / 2**30:7.2f} GB back of {sum(size.values()) / 2**30:7.2f}  {top}", flush=True)
