"""Every call or jmp through [reg+disp32] in the executable: komp_exe_virtual.py <exe> <disp hex> [low rva] [high rva]"""
import re
from pathlib import Path
import runpy
import struct
import sys

args = sys.argv[2:]
sys.argv = sys.argv[:2]
ns = runpy.run_path(str(Path(__file__).with_name("komp_exe_read.py")), run_name="x")
disp = struct.pack("<I", int(args[0], 16))
low, high = (int(x, 16) for x in (args[1:3] or ("0", "ffffffff")))
for name, va, vs, ro, rs in ns["secs"]:
    if not name.startswith((".text", "_TEXT")):
        continue
    blob = ns["m"][ro:ro + rs]
    for hit in re.finditer(rb"\xff[\x90-\x97\xa0-\xa7]" + re.escape(disp), blob, re.S):
        at = va + hit.start()
        if low <= at < high:
            fn = ns["func"](at)
            print(hex(at), "in", fn and tuple(map(hex, fn)))
