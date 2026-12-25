"""The eight places of KrinikOblivionFourRings against the game file: komp_rings_places.py <exe> <four_rings.cpp>. Reads files only.

For every row of places[] in the source: the bytes it expects stand at the address, and its lengths are those of whole instructions. A FAIL names the place, the
module would then leave the game its two rings. Trigger: by hand, after a change of a place or of the game.
"""
from pathlib import Path
import re
import runpy
import sys

exe, source = sys.argv[1:3]
sys.argv = ["x", exe]
G = runpy.run_path(str(Path(__file__).with_name("komp_exe_full.py")), run_name="x")
bad = 0
rows = re.findall(r'\{"([^"]+)", 0x([0-9a-f]+), &\w+, &\w+,\s*\{([^}]+)\}, \{([^}]+)\}\}', Path(source).read_text("utf8"))
for name, address, wanted, lengths in rows:
    at = int(address, 16)
    wanted, lengths = bytes(int(x, 16) for x in wanted.split(",")), [int(x) for x in lengths.split(",")]
    real = [i.size for i in G["MD"].disasm(bytes(G["rd"](at, 48)), at)][:len(lengths)]
    fine = bytes(G["rd"](at, len(wanted))) == wanted and real == lengths and sum(lengths) == len(wanted) >= 5
    bad += not fine
    print("PASS" if fine else "FAIL", address, name)
print(len(rows), "places,", bad, "wrong")
sys.exit(1 if bad or len(rows) != 8 else 0)
