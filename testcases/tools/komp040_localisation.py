"""Run from KUMM after a local 0.4.0 Full RU cook. Mutates only a private scratch tree."""
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[2]
project = root.parent / 'OblivionRemastered'
select = runpy.run_path(str(project/'github/mods/KrinikOblivionRussianLocalisation/build.py'))['select']
cache = project/'_work/pack040-cook/cook-full-ru'
base = next(p for p in sorted(cache.glob("run-*"), reverse=True)
            if any(p.rglob("ArenaInfinitum.json")) and not any(p.rglob("KrinikOblivionRussianLocalisation_*.json")))
data = Path('OblivionRemastered/Content/Dev/ObvData/Data')
pak = Path('OblivionRemastered/Content/Paks')
case = {'ArenaInfinitum.esp': {'LOC_FN_AIRTQuestName': {'en': 'The Arena - Ceaseless Combat', 'ru':'Проверка арены 70943'}},
        'FightersGuildInfinitum.esp': {'LOC_FN_FGRadiantQuestName': {'en': "Fighter's Guild - Notorious Monsters", 'ru':'Проверка бойцов 66724'}}}
with tempfile.TemporaryDirectory(dir=root/'.work/tmp') as tmp:
    work = Path(tmp)
    shutil.copytree(base/'MagicLoader', work/'MagicLoader')
    shutil.copyfile(base/'OblivionRemastered.exe',work/'OblivionRemastered.exe')
    shutil.copytree(base/data, work/data)
    (work/pak/'~mods').mkdir(parents=True)
    (work/pak/'OblivionRemastered-Windows.pak').hardlink_to(base/pak/'OblivionRemastered-Windows.pak')
    shutil.copyfile(base/pak/'~mods/SFRusTranslation_P.pak',work/pak/'~mods/SFRusTranslation_P.pak')
    order = work/data/'Plugins.txt'
    plugins = order.read_text('utf8').splitlines()
    ml = work/data/'MagicLoader'
    src = {p.name:json.loads(p.read_text('utf-8-sig')) for p in ml.glob('*Infinitum.json')}
    assert not select('en',plugins,src,case)
    assert not select('ru',[],src,case)
    assert not select('ru',plugins,{},case)
    assert not select('ru',plugins,src,{})
    assert len(select('ru',['arenainfinitum.esp'],src,case)) == 1
    for name, recipe in select('ru',plugins,src,case).items():
        (ml/name).write_text(json.dumps(recipe,ensure_ascii=False),'utf8')
    for enabled in (list(case),['ArenaInfinitum.esp'],[],['FightersGuildInfinitum.esp']):
        order.write_text(''.join(n+'\n' for n in plugins if n not in case or n in enabled),'utf8')
        r=subprocess.run([work/'MagicLoader/MagicLoader.exe','--cook','--force'],cwd=work/'MagicLoader',
                         creationflags=subprocess.CREATE_NO_WINDOW,capture_output=True,timeout=140)
        if r.returncode:raise RuntimeError(r.stdout[-600:])
        blob=next((work/pak/'~mods').rglob('ML_LocRes_P.pak')).read_bytes()
        found=[n for n,vals in case.items() if next(iter(vals.values()))['ru'].encode('utf-16le') in blob]
        print('expected',enabled,'found',found,flush=True)
        if enabled!=found:
            print('\n'.join(l for l in r.stdout.decode('utf8','replace').splitlines() if 'Krinik' in l or 'WARN' in l)[-1450:])
            raise AssertionError('unexpected conditional output')
