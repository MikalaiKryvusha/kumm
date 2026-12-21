"""Publish disposable split-file fixtures, including a base and an inherited part."""
from pathlib import Path
import hashlib, json, runpy, tempfile
k=Path(__file__).resolve().parents[2]
stage=runpy.run_path(str(k/'.work/komp042/github/pack/cumulative.py'))['stage']
def sha(data):return hashlib.sha256(data).hexdigest()
def make(folder,version,case):
    folder.mkdir(exist_ok=True)
    def emit(name,data):
        (folder/name).write_bytes(data)
        return dict(asset=name,sha256=sha(data),size=len(data))
    parts=[emit('p1',b'A'),emit('p2',b'B' if case!='swap' else b'C')]
    if case=='reverse':parts.reverse()
    row=dict(path='payload/'+sha(b'AB'),sha256=sha(b'AB'),size=2,parts=parts)
    def profiles(first):
        return [dict(id=e,language=l,voice=('original' if (l=='en')==first else 'SynthVoiceRu'),artifacts=['one'])
                for e in ('full','fixed') for l in ('ru','en')]
    dest={'outside':'Other/x.txt','traversal':'MagicLoader/../x','reserved':'MagicLoader/NUL.ini',
          'shipping':'OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe'}.get(case,'MagicLoader/x.txt')
    item=dict(source=row['path'],sha256=row['sha256'],size=2,path=dest)
    cat=dict(release=version,gameVersion='1.512.105.0',executableSha256='b'*64,profiles=profiles(True),
             voiceVariants=profiles(False),artifacts=dict(one=item))
    desc=dict(path='catalog.json',**emit('cat',json.dumps(cat).encode()))
    m=dict(version=version,tag='v'+version,root='Krinik_Oblivion_Mod_Pack_'+version.replace('.','_'),
           format=1,files=[desc,row],groups=[])
    (folder/'manifest.json').write_text(json.dumps(m))
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    root=Path(tmp)
    base=root/'base'
    make(base,'0.5.0','swap')
    stage_dir=root/'source'
    missed=[]
    for origin,v in [(None,'0.5.0'),(base,'0.5.1')]:
        for case in ('reverse','swap','outside','traversal','reserved','shipping','retry'):
            out=root/(v+'_'+case)
            make(stage_dir,v,case)
            try:result=stage(stage_dir,origin,out)
            except ValueError as exc:
                assert case!='retry' and not out.exists(),case
                print('PASS refused',v,case,str(exc))
            else:
                if case!='retry':missed.append((v,case))
                if case=='retry' and origin:assert result['base']['assets']==['p1']
    assert not missed,missed
    print('PASS standalone, mixed-source, refusal before publication and retry')
