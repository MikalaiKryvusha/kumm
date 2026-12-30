"""tribe.py RUN   every goblin placed in the seven tribes' caves: where the files put it and where it is now"""
import json, struct, sys, zlib
from pathlib import Path
sys.path[:0] = ['testcases/tools', 'testcases/tools/komp-scene']
from komp_forms import Forms
D = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
H = struct.Struct("<4sIIII")
caves = {0x2FE35: 'Timberscar', 0x5F489: 'Plundered02', 0x15C37: 'Plundered', 0x15C2C: 'Barren', 0x2FEA9: 'Wenderbek', 0x579E4: 'Derelict03', 0x579E5: 'Derelict02', 0x2FE34: 'CrackedWood', 0x5E1DF: 'Jim03', 0x5E1E4: 'Jim02'}
raw = (D/'Oblivion.esm').read_bytes()
names, placed = {}, []
def walk(at, end, cell=None):
    while at < end:
        t, n, fl, key, _ = H.unpack_from(raw, at)
        if t == b'GRUP':
            if key == 0 or not (key in (0,) and False): walk(at+20, at+n, fl if key in (6, 8, 9, 10) else cell)
            at += n; continue
        if t in (b'CREA', b'LVLC') or t == b'ACRE' and cell in caves:
            b = raw[at+20:at+20+n]; b = zlib.decompress(b[4:]) if fl & 0x40000 else b
            p = 0; d = {}
            while p + 6 <= len(b):
                k, m = struct.unpack_from('<4sH', b, p); d.setdefault(k, b[p+6:p+6+m]); p += 6+m
            if t == b'ACRE': placed.append((key, cell, struct.unpack('<I', d[b'NAME'])[0], struct.unpack_from('<3f', d[b'DATA'])))
            else: names[key] = d.get(b'EDID', b'')[:-1].decode()
        at += 20 + n
walk(0, len(raw))
f = Forms(json.loads(Path(f'.work/coord33/runs/{sys.argv[1]}/world19.json').read_text('utf8'))['pid'])
for key, cell, base, home in placed:
    a = f.form(key)
    if not a: continue
    r = f.read(a, 0x90); spot = struct.unpack_from('<3f', r, 0x64); c = struct.unpack_from('<Q', r, 0x80)[0]
    now = f'{f.u32(c+0x10):08X}' if c else '-'
    far = max(abs(x-y) for x, y in zip(spot, home))
    if c and int(now, 16) != cell or 'Leader' in names.get(base, '') or 'Shaman' in names.get(base, ''):
        print(f'{key:08X}', caves[cell], names.get(base), 'now in', now, tuple(round(v) for v in spot), 'moved', round(far))
print('placed', len(placed))
