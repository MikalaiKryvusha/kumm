"""accept.py SOURCE dNN SHA256   a build of the composer becomes komp051/dNN for the stand: the catalogue is copied, the payload is linked file by file, the digest
the composer has named is written beside it. Every file is compared with the catalogue first. Reads the source, writes only the new folder."""
import concurrent.futures
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

source, name, sha = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3].lower()
target = Path("D:/work/ai_sandbox/KUMM/.work/komp051")/name
raw = (source/"catalog.json").read_bytes()
if hashlib.sha256(raw).hexdigest() != sha:
    raise SystemExit("REFUSED another catalogue")
if target.exists():
    raise SystemExit("REFUSED the folder exists")
rows = {a["source"]: a for a in json.loads(raw)["artifacts"].values()}


def wrong(item):
    path, row = source/item[0], item[1]
    if not path.is_file() or path.stat().st_size != row["size"]:
        return item[0]
    with path.open("rb") as f:
        return None if hashlib.file_digest(f, "sha256").hexdigest() == row["sha256"] else item[0]


with concurrent.futures.ThreadPoolExecutor(6) as pool:
    bad = [b for b in pool.map(wrong, rows.items()) if b]
if bad:
    raise SystemExit(f"REFUSED {len(bad)} payload files, {bad[:3]}")
(target/"payload").mkdir(parents=True)
for name_ in rows:
    os.link(source/name_, target/name_)
shutil.copyfile(source/"catalog.json", target/"catalog.json")
(target/"accepted.sha256").write_text(sha + "\n", "ascii")
print("accepted", target, len(rows), "payload files, all digests right")
