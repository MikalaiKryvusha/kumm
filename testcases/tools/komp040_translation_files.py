"""Verify the localised Full RU against the no-translation control, recipes and cooked result, without installing any plugin."""
from pathlib import Path
import tempfile
import runpy
import json
import subprocess as sp
import struct
from io import BytesIO

K = Path(__file__).resolve().parents[2]
O = K.parent / 'OblivionRemastered'
stem = 'Krinik_Oblivion_Mod_Pack_0_4_0'
preview = O/'releases/0.4.0'/stem
control = O/'_work/without_localisation'/stem
layer = O/'github/mods/KrinikOblivionRussianLocalisation'
compose = runpy.run_path(str(layer/'build.py'))['compose']
def load(path):
    return json.loads(path.read_text('utf-8-sig'))

def edition(bundle, mode, language):
    cat = load(bundle/'catalog.json')
    profile = next(p for p in cat['profiles'] if p['id']==mode and p['language']==language)
    return {item['path']:bundle/item['source'] for k in profile['artifacts'] for item in [cat['artifacts'][k]]}

for profile,lang in [('fixed','ru'),('fixed','en'),('full','en')]:
    a=edition(preview,profile,lang)
    b=edition(control,profile,lang)
    assert {k:v.name for k,v in a.items()}=={k:v.name for k,v in b.items()}, (profile,lang)
base = {Path(k).name:v for k,v in edition(control,'full','ru').items()}
result = {Path(k).name:v for k,v in edition(preview,'full','ru').items()}
plugins=base['Plugins.txt'].read_text('utf8').splitlines()
modules=[load(p) for p in (O/'tools/pack040/KrinikOblivionRussianLocalisation').glob('*.json')]
files={p:base[p].read_bytes for p in plugins if p in base}
src={k:load(v) for k,v in base.items() if k.endswith('.json') and k[:-5]+'.esp' in plugins}
all_keys={}
for mod in modules:
    plugin=mod['plugin']
    for args in [('en',plugins,src,files),('ru',[],src,files),('ru',plugins,src,{})]:
        assert compose(*args,[mod])==({},{}),plugin
    if mod['strings']:
        assert compose('ru',plugins,{},files,[mod])==({},{}),plugin
    recipes,changed=compose('ru',[plugin],src,files,[mod])
    assert len(recipes)==1
    name,entry=next(iter(recipes.items()))
    assert name not in base and entry==load(result[name]) and entry['RequiresActivePlugin']==[plugin]
    assert len(entry['NewStrings'])==len(mod['strings'])+len(mod['fields'])
    if mod['fields']:
        assert changed[plugin]==result[plugin].read_bytes() and base[plugin].name!=result[plugin].name
        for key in entry['NewStrings'].keys()-mod['strings'].keys():
            # The source and compiled message both carry the new key.
            if key.startswith('LOC_SC_KR'):
                assert changed[plugin].count(key.encode('ascii')) == 2,key
    assert not all_keys.keys() & entry['NewStrings'].keys()
    all_keys.update(entry['NewStrings'])
    print(plugin,len(entry['NewStrings']))
assert len(all_keys)==16355
def strings(file):
    # MagicLoader 2.9b writes the unversioned UE string table.
    data = BytesIO(file.read_bytes())
    def integer():
        return struct.unpack("<i",data.read(4))[0]
    def string():
        size = integer()
        if size < 0:
            return data.read(-size*2).decode("utf-16le").rstrip("\0")
        return data.read(size).decode("utf8").rstrip("\0")
    result = {}
    for _ in range(integer()):
        namespace = string()
        for _ in range(integer()):
            key = string()
            integer()
            value = string()
            if key in all_keys:
                assert key not in result, (namespace,key)
                result[key] = value
    assert not data.read(1)
    return result

with tempfile.TemporaryDirectory(dir=K/'.work/tmp') as folder:
    target=Path(folder)/'ru'
    sp.run([K.parent/'_tools/repak/repak.exe','unpack',result['ML_LocRes_P.pak'],'-o',target,'-q'],check=True)
    release=Path(folder)/'base'
    sp.run([K.parent/'_tools/repak/repak.exe','unpack',base['ML_LocRes_P.pak'],'-o',release,'-q'],check=True)
    release_strings=strings(next(release.rglob('ru/Game.locres')))
    assert not any(key.startswith(('LOC_LE_KR','LOC_FN_KR','LOC_SC_KR','LOC_RT_KR','LOC_BK_KR'))
                   for key in release_strings)
    assert release_strings['LOC_FN_AIRTQuestName']=='The Arena - Ceaseless Combat'
    file=next(target.rglob('ru/Game.locres'))
    values=strings(file)
    missing=[k for k in all_keys if k not in values]
    mismatch=[k for k,v in all_keys.items() if k in values and values[k].replace('\r','')!=v.replace('\r','')]
    print('Keys',len(all_keys),'missing',len(missing),missing[:4],'mismatches',len(mismatch),mismatch[:4])
    if mismatch:
        k=mismatch[0]
        print(repr(values[k][:140]),repr(all_keys[k][:140]))
    assert not missing and not mismatch
print('PASS')
