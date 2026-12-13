"""Verify the separate Empire Heart trial never replaces the plan 96 catalogue."""
from pathlib import Path
import tempfile, json,subprocess as sp, runpy
module=runpy.run_path(str(Path(__file__).with_name('komp040_world96.py')),run_name='testlib')
K,O=module['K'],module['O']
trial=O/'_work/plan96_lived'/module['stem']
cat=module['load'](trial/'catalog.json')
required=['LI_EmpireHeart.esp','LI_EmpireHeart_Lumiere_Patch.esp','LI_EmpireHeart_RabbitsIC_Patch.esp']
edition=module['edition']
for lang in ('ru','en'):
    assert edition(cat,"fixed",lang)==edition(module['candidate'],"fixed",lang)
    profile,arts=edition(cat,'full',lang)
    control,base=edition(module['candidate'],'full',lang)
    assert profile['plugins']==control['plugins']+required
    f={Path(p).name:trial/'payload'/h for p,h in arts.items()}
    for name in required:
        masters=[v.rstrip(b'\0').decode() for k,v in module['records'](f[name])[0] if k==b'MAST']
        assert set(masters)<=set(profile['plugins'][:profile['plugins'].index(name)])
    key='KrinikOblivionRussianLocalisation_LI_EmpireHeart.json'
    if lang=='en':
        assert key not in f
        continue
    recipes=module['load'](f['LI_EmpireHeart.json'])
    assert len(recipes['CellMap'])==7
    translated=module['load'](f[key])['NewStrings']
    assert len(translated)==65
    read=module['strings']
    read.__globals__['all_keys']=translated
    with tempfile.TemporaryDirectory(dir=K/'.work/komp_research/plan96') as tmp:
        dst=Path(tmp)/'trial'
        sp.run([K.parent/'_tools/repak/repak.exe','unpack',f['ML_LocRes_P.pak'],'-o',dst,'-q'],check=True)
        cooked=read(next(dst.rglob('ru/Game.locres')))
        mismatch=[k for k,v in translated.items() if cooked.get(k,'').replace('\r','')!=v.replace('\r','')]
        assert not mismatch,mismatch
        print(len(cooked),'verified RU strings')
print('PASS Empire Heart 3 plugins, 7 interiors, 65 strings')
