"""Names that the code reaches through a pointer in the data, companion of komp_exe_cvar.py: komp_exe_pointers.py <exe> <part of a name> ... Prints the text, the pointers to it and who uses each pointer."""
import runpy

import sys

import numpy as np

T = "D:/work/ai_sandbox/KUMM/testcases/tools/"
parts, sys.argv = sys.argv[2:], sys.argv[:2]
refs = runpy.run_path(T + "komp_exe_refs.py", run_name="refs")
read = runpy.run_path(T + "komp_exe_read.py", run_name="read")
exe, base, func = refs["Exe"](sys.argv[1]), read["base"], read["func"]
found = {rva: name for part in parts for rva, name in refs["texts"](exe, part)}
want = {base + rva: rva for rva in found}
where = {}
for va, size, raw in exe.sections:
    if (va, size, raw) in exe.code:
        continue
    words = np.frombuffer(exe.data, np.uint64, min(size, len(exe.data) - raw) // 8, raw)
    for i in np.nonzero(np.isin(words, np.array(sorted(want), np.uint64)))[0]:
        where[va + int(i) * 8] = want[int(words[i])]
users = {}
for t, place, tail in exe.refs([*where, *found]):
    fn = func(place)
    users.setdefault(t, set()).add(f"{fn[0]:x}" if fn else f"?{place:x}")
for rva, name in sorted(found.items(), key=lambda x: x[1]):
    print(f"{rva:x} {name[:110]} · code {sorted(users.get(rva, ()))[:8]} · pointers",
          {f"{p:x}": sorted(users.get(p, ()))[:8] for p, r in where.items() if r == rva})
