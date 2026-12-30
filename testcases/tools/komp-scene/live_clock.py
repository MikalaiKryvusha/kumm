"""clock.py RUN   the day, hour and speed of the clock of the running game, read from another process"""
import json, struct, sys
from pathlib import Path
sys.path[:0] = ['testcases/tools', 'testcases/tools/komp-scene']
from komp_forms import Forms
f = Forms(json.loads(Path(f'.work/coord33/runs/{sys.argv[1]}/world19.json').read_text('utf8'))['pid'])
for n in (0x38, 0x39, 0x3A):
    raw = f.read(f.form(n), 0x48)
    print(hex(n), [(hex(o), round(struct.unpack_from('<f', raw, o)[0], 3)) for o in range(0x20, 0x48, 4) if 1e-3 < abs(struct.unpack_from('<f', raw, o)[0]) < 1e7])
