"""qvar.py RUN QUEST-OR-REFERENCE   raw look for the variables of its script: every pointer of the form that leads to a list of (number, value)"""
import json, struct, sys
from pathlib import Path
sys.path[:0] = ['testcases/tools', 'testcases/tools/komp-scene']
from komp_forms import Forms
f = Forms(json.loads(Path(f'.work/coord33/runs/{sys.argv[1]}/world19.json').read_text('utf8'))['pid'])
def rd(a, n):
    try: return f.read(a, n)
    except Exception: return None
def ptrs(a, n):
    r = rd(a, n) or b''
    return [(o, struct.unpack_from('<Q', r, o)[0]) for o in range(0, len(r)-7, 8)]
ok = lambda p: 0x10000 < p < 0x7fffffffffff and p % 8 == 0
def walk_vars(head):
    out, node, seen = [], head, set()
    while ok(node) and node not in seen and len(out) < 80:
        seen.add(node); r = rd(node, 16)
        if not r: return None
        var, nxt = struct.unpack('<QQ', r)
        if not ok(var): break
        v = rd(var, 0x20)
        if not v: return None
        out.append((struct.unpack_from('<I', v, 0)[0], [round(struct.unpack_from('<d', v, o)[0], 4) for o in (8, 16)]))
        node = nxt
    return out
at = f.form(int(sys.argv[2], 16))
for o, p in ptrs(at, 0xC0):
    if not ok(p): continue
    for o2, p2 in [(None, p)] + ptrs(p, 0x40):
        if not ok(p2): continue
        got = walk_vars(p2)
        if got and len(got) >= 3 and all(0 < n < 200 for n, _ in got): print(hex(o), o2 if o2 is None else hex(o2), got)
if len(sys.argv) > 3:
    want = int(sys.argv[3])
    seen, layer = {at}, [(at, 'ref')]
    for depth in range(5):
        nxt = []
        for a, way in layer:
            for o, p in ptrs(a, 0xA0 if depth == 0 else 0x40):
                if not ok(p) or p in seen: continue
                seen.add(p)
                got = walk_vars(p)
                if got and len(got) >= want and all(0 < n < 200 for n, _ in got):
                    print('FOUND', way, hex(o), [(n, v[0]) for n, v in got]); raise SystemExit
                nxt.append((p, way + f'>{o:x}'))
        layer = nxt[:4000]
