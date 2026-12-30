"""peek.py RUN NUMBER ...   flags and place of references in the running game, read from another process, no operation of the desk"""
import json, struct, sys
from pathlib import Path
sys.path[:0] = ['testcases/tools', 'testcases/tools/komp-scene']
from komp_forms import Forms
w = json.loads(Path(f'.work/coord33/runs/{sys.argv[1]}/world19.json').read_text('utf8'))
f = Forms(w['pid'])
for n in sys.argv[2:]:
    at = f.form(int(n, 16))
    if not at: print(n, 'no form'); continue
    raw = f.read(at, 0xA0)
    flags = struct.unpack_from('<I', raw, 12)[0]
    spots = []
    for o in range(0x20, 0x90, 4):
        x, y, z = struct.unpack_from('<3f', raw, o)
        if all(abs(v) < 4e5 for v in (x, y, z)) and abs(x) > 1 and abs(y) > 1 and abs(z) > 1: spots.append((hex(o), round(x), round(y), round(z)))
    cell = f.u64(at + 0x80)
    try: c = f'{f.u32(cell + 0x10):08X}' if cell else '-'
    except Exception: c = '?'
    print(n, 'flags', hex(flags), 'disabled' if flags & 0x800 else 'enabled', 'cell', c, spots[:3])
