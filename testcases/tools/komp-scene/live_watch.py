"""watch.py RUN SECONDS   every change of place of the seven totems with the day and hour of the game, read from another process every few milliseconds"""
import json, struct, sys, time
from pathlib import Path
sys.path[:0] = ['testcases/tools', 'testcases/tools/komp-scene']
from komp_forms import Forms
f = Forms(json.loads(Path(f'.work/coord33/runs/{sys.argv[1]}/world19.json').read_text('utf8'))['pid'])
names = {0x2FEC4: 'CrackedWood', 0x2FEC3: 'Timberscar', 0x2FEAC: 'Wenderbek', 0x86E7D: 'Jim', 0x8565D: 'BarrenMine', 0x8564B: 'PlunderedMine', 0x8567F: 'DerelictMine'}
at = {n: f.form(n) for n in names}
g = {n: f.form(n) for n in (0x38, 0x39)}
fl = lambda a: struct.unpack('<f', f.read(a, 4))[0]
old, end, n = {}, time.time() + float(sys.argv[2]), 0
while time.time() < end:
    n += 1
    for k, a in at.items():
        raw = f.read(a, 0x90)
        spot = tuple(round(v) for v in struct.unpack_from('<3f', raw, 0x64))
        cell = struct.unpack_from('<Q', raw, 0x80)[0]
        now = (spot, cell and f'{f.u32(cell + 0x10):08X}')
        if old.get(k) != now:
            print(f"{time.strftime('%H:%M:%S')}.{int(time.time()*1000)%1000:03} day {fl(g[0x39]+0x44):.0f} {fl(g[0x38]+0x44):5.2f} h  {names[k]:13} {now[0]} in {now[1]}" + ('' if k in old else '   start'), flush=True)
            old[k] = now
print('passes', n)
