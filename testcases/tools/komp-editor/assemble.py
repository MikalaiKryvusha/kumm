"""Bug 199: build the remote's actions.lua for one run = the original installed file + every probes*.lua before its final return.
Usage: assemble.py <original actions.lua> <probe dir> <target actions.lua>. The original stays untouched; restore = copy it back."""
import re
import sys
from pathlib import Path

orig, probes, target = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
body = orig.read_bytes()
tail = b"return actions"
assert body.rstrip().endswith(tail), "original does not end with return actions"
head = body.rstrip()[: -len(tail)]
files = sorted(probes.glob("probes*.lua"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 1))
parts = [head]
for f in files:
    parts.append(b"\n-- ==== " + f.name.encode() + b"\n" + f.read_bytes().rstrip() + b"\n")
parts.append(b"\n" + tail + b"\n")
target.write_bytes(b"".join(parts))
print("assembled", len(files), "probe files:", " ".join(f.name for f in files))
