"""Read the actual private bundle, including all generated roll outcomes."""
import hashlib
import argparse
import json
import runpy
import struct
from pathlib import Path
from collections import Counter

root=Path(__file__).resolve().parents[3]/"OblivionRemastered"
parser = argparse.ArgumentParser()
parser.add_argument("--trial", choices=("review106", "inventory116"), default="review106")
label = parser.parse_args().trial if __name__ == "__main__" else "review106"
if not __debug__: raise SystemExit("Assertions required")
trial=next((root/"_work"/label).glob("*/catalog.json")).parent
catalog=json.loads((trial/"catalog.json").read_bytes())
original=json.loads(next((root/"_work/npc_shrine_lived").glob("*/catalog.json")).read_bytes())
w=runpy.run_path(str(root/"tools/pack040/world96.py"))
for f in (trial/'payload').iterdir():
    with f.open('rb') as h:
        assert hashlib.file_digest(h,'sha256').hexdigest()==f.name
for profile in catalog['profiles']:
    assets=[catalog['artifacts'][key] for key in profile['artifacts']]
    assert len(set(a['path'].lower() for a in assets))==len(assets)
    for a in assets:
        if a.get('source'):
            assert a['source']=='payload/'+a['sha256']
            assert (trial/a['source']).stat().st_size==a['size']
    print(profile['language'],profile['id'],len(assets))
    if profile['id']=='fixed':
        prev=next(p for p in original['profiles'] if p['id']=='fixed' and p['language']==profile['language'])
        assert profile==prev
        for k in prev['artifacts']:
            assert catalog['artifacts'][k]==original['artifacts'][k]
        continue
    def read(name):
        a,=[e for e in assets if e['path'].endswith('/'+name)]
        return (trial/a['source']).read_bytes()
    plugins=read('Plugins.txt').decode('utf-8-sig').splitlines()
    assert plugins==profile['plugins'] and len(plugins)==len(set(plugins))
    for j,name in enumerate(plugins[13:],13):
        b=read(name)
        deps=[v[:-1].decode() for k,v in w['fields'](b[20:20+w['u32'](b,4)]) if k==b'MAST']
        assert set(deps)<=set(plugins[:j]),(name,deps)
    assert b'KrinikOblivionCharacterSaver : 1' in read('mods.txt') and b'RaceMenuUtilities' not in read('mods.txt')
    assert b'KrinikOblivionRussianNames : 1' in read('mods.txt')
    assert read('KrinikOblivionCharacterSaver/Scripts/main.lua') and read('KrinikOblivionCharacterSaver/Scripts/appearance.lua')
    for mod in ("KrinikOblivionCharacterSaver","KrinikOblivionRussianNames"):
        for script in (root/"github/mods"/mod).glob("*.lua"):
            assert read(f"{mod}/Scripts/{script.name}")==script.read_bytes(),script.name
    assert read("KrinikOblivionCharacterSaver/Scripts/viewport.dll")[:2]==b"MZ"
    assert b'basis="eyes"' in read("KrinikOblivionCharacterSaver/Scripts/portrait.lua")
    assert b'SetMaxDesiredWidth(662)' in read("KrinikOblivionCharacterSaver/Scripts/main.lua")
    assert not any('/LogicMods/RaceMenuUtilities.' in a['path'] for a in assets)
    assert b'playerController, true)' in read('GameSettingsLoader/Scripts/OBRConsole.lua')
    styles=read('Responsive Combat AI.esp')
    assert len(w['index'](styles,b'CSTY'))==86 and not w['index'](styles,b'GMST')
    assert w['u32'](dict(w['index'](read('Actor limit and corpse fix.esp'),b'GMST')[0xaa07])[b'DATA'])==80
    markers=w['index'](read('No Starting Map Markers.esp'),b'REFR')
    assert len(markers)==44 and all(dict(r)[b'FNAM']==b'\1' for r in markers.values())
    books=w['index'](read('KrinikLootCompatibility.esp'),b'BOOK')
    assert len(books)==132 and all(dict(r)[b'DATA'][1]==255 for r in books.values())
    gob=read('EnhancedGoblinWarFreq.esp')
    assert not w['index'](gob,b'WEAP')
    sc=dict(w['index'](gob,b'SCPT')[0x2d59b])
    assert sc[b'SCTX'].count(b'SetPos X kHomeX')==7
    assert len(sc[b'SCDA'])==w['u32'](sc[b'SCHR'],8)
    f=read('KrinikOblivionLevelingSystem.esp')
    assert hashlib.sha256(f).digest()==globals().setdefault("digest",hashlib.sha256(f).digest())
    print('order, styles, markers, prices, goblin returns, preset editor present')
actors=w['index'](f,b'NPC_',b'CREA')
owned=sum(t==b'MAST' for t,v in w['fields'](f[20:20+w['u32'](f,4)]))
tables=w['index'](f,b'LVLC')
items=w['index'](f,b'LVLI')
mapping=read('KrinikOblivionLevelingSystem.ini').decode().splitlines()[1:]
assert {int(r[:6],16) for r in mapping}=={i&0xffffff for i in actors}
def entries(row):
    return [struct.unpack_from('<H2xI',v) for t,v in row if t==b'LVLO']
roots=[i for i in tables if i>>24!=owned]
selectors={j for i in roots for h,j in entries(tables[i]) if j>>24==owned}
assert len(roots)>=70 and len(selectors)>=110
assert len(actors)==len(selectors)*124
ids=[dict(tables[i])[b'EDID'].decode().rstrip('\0') for i in roots]
for name in ['LL1BanditMelee100','LL1Daedra100','LL0Dremora6Valkynaz100','KrinikNPCwolves_0821','KrinikNPCboars_081C']:
    assert name in ids
assert not any(k.startswith('KrinikNPCChoice') for k in ids)
levels={}
for i,row in actors.items():
    flags=dict(row)[b'ACBS']
    assert not flags[0]&128
    levels[i]=struct.unpack_from('<h',flags,10)[0]
    for k,v in row:
        if k in [b'CNTO',b'INAM'] and w['u32'](v)>>24==owned:
            assert w['u32'](v) in items
for row in items.values():
    assert entries(row)
    for h,j in entries(row):
        assert h==1 and (j>>24!=owned or j in items)
checks=0
for selector in selectors:
    tiers=entries(tables[selector])
    assert [h for h,_ in tiers]==list(range(1,101))
    for h,sub in tiers:
        dist=Counter(levels[j] for gate,j in entries(tables[sub]) if gate==1)
        assert sum(dist.values())==100
        for l in range(1,125):
            lo=-1 if l==1 else min(99,(l-1)*80//h)
            assert dist[l]==min(99,l*80//h)-lo
        checks+=100
print('PASS',checks,'rolls',len(actors),'actors',len(items),'gear lists')
