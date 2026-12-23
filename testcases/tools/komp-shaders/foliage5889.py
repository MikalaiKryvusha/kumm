"""Nexus mod 5889, Foliage Motion Fix, against the game and the pack. Reads only, the game is never started.

    python -I -X utf8 foliage5889.py match <foliage.bin of the mod's public source> <folder for notes>
    python -I -X utf8 foliage5889.py who    <folder for notes> <pack folder with catalog.json>
    python -I -X utf8 foliage5889.py defect <folder for notes>

match   which of the shaders in the mod's table lie in the installed game, byte for byte
who     which materials draw with them, and which archives of Full replace these materials or bring shaders of their own
defect  how the game's own shaders compute the wind for this frame and for the previous one

Nothing of the mod is executed and its repair is not applied. Its table is read for the keys and hashes alone.
Read on 23 December 2026 against 1.512.105.0 and pack 0.4.4, results in ideas/oblivion/nexus-5889.md.
"""
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import shaderlib as S  # noqa: E402

GAME = 'D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks/OblivionRemastered-Windows.utoc'
DXC = 'C:/Program Files (x86)/Windows Kits/10/bin/10.0.26100.0/x64/dxc.exe'
RECORD = struct.Struct('<QIIII32s32s')


def shaders(c, l, g):
    """Every shader container of one group: (index, start of the container, its bytes, bytes of the slot)."""
    _, num, un, co = l.groups[g]
    so = l.groups[g][0]
    raw = c.read(c.index[l.groupids[g]])
    d = raw if co == un else S.oodle(raw[:co], un)
    offs = sorted((l.entries[x][2], x) for x in l.indices[so:so + num])
    for k, (o, x) in enumerate(offs):
        e = offs[k + 1][0] if k + 1 < len(offs) else un
        q = d.find(b'DXBC', o, min(e, o + 4096))
        if q >= 0:
            yield x, d[q:q + struct.unpack_from('<I', d, q + 24)[0]]


def match(table, notes):
    b = Path(table).read_bytes()
    magic, n, size, _ = struct.unpack_from('<4sIII', b)
    assert magic == b'FLD2' and size == RECORD.size
    want = {}
    for i in range(n):
        r = RECORD.unpack_from(b, 16 + i * size)
        want[struct.pack('<Q', r[0])] = r
    c = S.Container(GAME)
    l = S.Library(c.read(c.of_type(8)[0]))

    def one(g):
        got, hits = 0, []
        for x, code in shaders(c, l, g):
            got += 1
            r = want.get(code[4:12])
            if r:
                hits.append(dict(group=g, shader=x, key=code[4:12].hex(), frequency=l.entries[x][0],
                                 exact=len(code) == r[1] and hashlib.sha256(code).digest() == r[5]))
        return got, hits
    with ThreadPoolExecutor(6) as pool:
        res = list(pool.map(one, range(len(l.groups)), chunksize=16))
    hits = [h for r in res for h in r[1]]
    (Path(notes) / 'match5889.json').write_text(json.dumps(hits, indent=1), encoding='utf-8')
    print('groups read', len(res), '| shaders read', sum(r[0] for r in res), '| wanted', n,
          '| found', len({h['key'] for h in hits}), '| exact', len({h['key'] for h in hits if h['exact']}),
          '| groups that hold them', len({h['group'] for h in hits}))


def maps_of(c):
    """package id -> shader maps, from the container header of this game (16 bytes for a package)."""
    i = c.of_type(6)
    if not i:
        return {}
    b = c.read(i[0])
    n, = struct.unpack_from('<I', b, 16)
    ids = [b[20 + 8 * k:28 + 8 * k] for k in range(n)]
    p = 24 + 8 * n
    out = {}
    for k in range(n):
        q = p + 16 * k + 8
        num, off = struct.unpack_from('<2I', b, q)
        out[ids[k]] = [b[q + off + 20 * j:q + off + 20 * j + 20] for j in range(num)]
    return out


def who(notes, pack):
    notes, pack = Path(notes), Path(pack)
    target = {h['shader'] for h in json.loads((notes / 'match5889.json').read_text()) if h['exact']}
    c = S.Container(GAME)
    l = S.Library(c.read(c.of_type(8)[0]))
    maps = {l.maps[m] for m, (o, n) in enumerate(l.mapentries) if target.intersection(l.indices[o:o + n])}
    used = {p for p, hs in maps_of(c).items() if maps.intersection(hs)}
    print('shader maps', len(maps), '| materials of the game that draw with them', len(used))
    cat = json.loads((pack / 'catalog.json').read_text(encoding='utf-8'))
    stems = defaultdict(dict)
    for p in cat['profiles']:
        if p['id'] == 'full':
            for k in p['artifacts']:
                a = cat['artifacts'][k]
                q = Path(a['path'])
                if q.suffix in ('.utoc', '.ucas'):
                    stems[a['path'][:-5]][q.suffix] = pack / a['source']
    view = notes / 'view'
    view.mkdir(exist_ok=True)
    clash = own = control = 0
    stock = {i[:8] for i in c.ids if i[11] == 1}
    for stem, v in sorted(stems.items()):
        base = view / hashlib.sha256(stem.encode()).hexdigest()[:16]
        for ext, src in v.items():
            if not base.with_suffix(ext).exists():
                os.link(src, base.with_suffix(ext))  # a second name of the same bytes, the pack is not changed
        a = S.Container(base.with_suffix('.utoc'))
        both = used.intersection(i[:8] for i in a.ids if i[11] == 1)
        code = len(a.of_type(9)) + len(a.of_type(8))
        control += any(i[:8] in stock for i in a.ids if i[11] == 1)
        clash += bool(both)
        own += bool(code)
        if both or code:
            print(' ', stem, 'replaces', len(both), 'of the materials, own shader chunks', code)
    print('archives of Full read', len(stems), '| replace some package of the game', control, '| replace such a material', clash, '| bring shaders', own)


def defect(notes):
    notes = Path(notes)
    hits = {h['key']: h for h in json.loads((notes / 'match5889.json').read_text()) if h['exact']}
    c = S.Container(GAME)
    l = S.Library(c.read(c.of_type(8)[0]))
    out = notes / 'dx'
    out.mkdir(exist_ok=True)

    def one(h):
        code = next(b for x, b in shaders(c, l, h['group']) if x == h['shader'])
        p = out / (h['key'] + '.dxbc')
        p.write_bytes(code)
        t = subprocess.check_output([DXC, '-dumpbin', str(p)]).decode(errors='replace')
        a = {int(i): v.partition(';')[0].strip() for i, v in re.findall(r'^  %(\d+) = (.*)', t, re.M)}

        def refs(i):
            return [int(k) for k in re.findall(r'%(\d+)', a.get(i, ''))]
        found = Counter()
        for i, e in a.items():
            r = refs(i)
            if 'sampleLevel.f32' not in e or len(r) != 4:
                continue
            chain = range(r[2] - 3, r[2] + 1)
            if '1.000000e+00' not in a.get(chain[0], '') or any(refs(j)[:1] != [j - 1] for j in chain[1:]):
                continue
            near = {y for j in chain for x in refs(j)[-1:] for z in [x, *refs(x)] for y in [z, *refs(z)]}
            clock = {'136': 'previous frame', '139': 'this frame'}
            for row in {m[1] for y in near for m in [re.search(r'cbufferLoadLegacy.*i32 (136|139)\)$', a.get(y, ''))] if m}:
                found[clock[row], ' '.join(a[j].split()[0][1:] for j in chain)] += 1
        return tuple(sorted(found.items()))
    with ThreadPoolExecutor(6) as pool:
        res = Counter(pool.map(one, hits.values()))
    print('shaders disassembled', sum(res.values()))
    for r, n in res.most_common():
        print(n, 'shaders:', *(f'{who}: {ops}, {k} times;' for (who, ops), k in r))


if __name__ == '__main__':
    dict(match=match, who=who, defect=defect)[sys.argv[1]](*sys.argv[2:])
