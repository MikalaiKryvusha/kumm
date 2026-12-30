"""settings_same.py KEEP   the owner's settings now against both retained copies, everything except the number of the installed build. When that number is the
one difference, both copies are kept under KEEP, byte for byte, before a new capture may turn them over. Code 0 only then."""
import filecmp
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path("testcases/tools").resolve()))
import komp_settings_backup as b

meta, files = b.snapshot(b.SAVED, b.GAME)
bad = 0
for name in b.SLOTS:
    old, kept = b.values(b.STORE/name)
    recipes = old.pop("recipe"), meta["recipe"]
    now = {k: v for k, v in meta.items() if k != "recipe"}
    keys = sorted(k for k in files.keys() | kept.keys() if files.get(k) != kept.get(k))
    other = sorted(k for k in now if now[k] != old.get(k))
    bad += len(keys) + len(other)
    print(name, f"build {recipes[0][:12]} -> {recipes[1][:12]},", "files that differ:", keys or "none,", "other marks that differ:", other or "none", f"({len(files)} files)")
if bad:
    raise SystemExit("REFUSED, the settings themselves differ, nothing was kept or changed")
keep = Path(sys.argv[1])
keep.mkdir(parents=True)
for name in b.SLOTS:
    shutil.copy2(b.STORE/name, keep/name)
    if not filecmp.cmp(b.STORE/name, keep/name, shallow=False):
        raise SystemExit("REFUSED, the kept copy differs")
print("both copies kept in", keep)
