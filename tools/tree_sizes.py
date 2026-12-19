"""Sizes of the direct children of each given folder, every physical file counted once.

own = bytes freed by deleting that child (all links of the file are inside it); shared = files also linked from elsewhere.
newest = the latest modification time inside the child. One-off read-only run for the disk revision.
"""
import os
import stat
import sys
from datetime import datetime

GIB = 1024 ** 3


def files(top):
    stack = [top]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_symlink() or e.is_junction():
                        continue
                    if e.is_dir(follow_symlinks=False):
                        stack.append(e.path)
                    elif e.is_file(follow_symlinks=False):
                        yield e.path
                except OSError:
                    continue


def measure(child):
    seen = {}
    newest = 0.0
    for p in files(child):
        try:
            st = os.stat(p, follow_symlinks=False)
        except OSError:
            continue
        if st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            continue
        newest = max(newest, st.st_mtime)
        k = (st.st_dev, st.st_ino)
        r = seen.get(k)
        if r is None:
            seen[k] = [st.st_size, st.st_nlink, 1]
        else:
            r[2] += 1
    own = sum(s for s, n, c in seen.values() if c >= n)
    shared = sum(s for s, n, c in seen.values() if c < n)
    return own, shared, newest


def main(roots):
    for root in roots:
        print(f"== {root}")
        rows = []
        for e in os.scandir(root):
            if e.is_dir(follow_symlinks=False):
                own, shared, newest = measure(e.path)
                rows.append((own, shared, newest, e.name))
        for own, shared, newest, name in sorted(rows, reverse=True):
            if own + shared < 0.05 * GIB:
                continue
            when = datetime.fromtimestamp(newest).strftime("%m-%d %H:%M") if newest else "-"
            print(f"{own / GIB:8.2f} {shared / GIB:8.2f}  {when}  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
