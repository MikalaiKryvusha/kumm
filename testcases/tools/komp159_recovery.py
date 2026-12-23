"""Stop a disposable launcher transaction host, recover in a fresh process, compare every managed byte."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess as sp
import tempfile
import time

tools=Path(__file__).resolve().parent
k=tools.parents[1]
from komp_launcher_tree import REPO as repo
src=repo/'KrinikOblivionLauncher'
build=runpy.run_path(str(src/'build.py'))
app=src/'bin'/f"KrinikOblivionLauncher_{build['version']()}.exe"
data='OblivionRemastered/Content/Dev/ObvData/Data/'
binpath='OblivionRemastered/Binaries/Win64/'
shipping=binpath+'OblivionRemastered-Win64-Shipping.exe'
plugin=binpath+'MSPR/mods/MSPRQuickbar.dll'
settings=binpath+'MSPR/config/mspr.quickbar.ini'
receipt='.komp/installation.json'
undo='.komp/transaction/undo.json'
backup='.komp/repair-backups'
def sha(blob):
    return hashlib.sha256(blob).hexdigest()

def run(folder,action,stop=-1):
    env=dict(os.environ,TEMP=str(folder),TMP=str(folder),KRINIK_LAUNCHER_DRY='1',
             KRINIK_LAUNCHER_STATE_DIR=str(folder/'state'),KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/')
    cmd=[driver,app,root,action,str(stop)]
    flag=folder/'checkpoint'
    flag.unlink(missing_ok=True)
    with sp.Popen(cmd,cwd=folder,env=env,stdout=sp.PIPE,stderr=sp.STDOUT) as proc:
        try:
            if stop>=0:
                deadline=time.monotonic()+15
                while time.monotonic()<deadline and proc.poll() is None:
                    if flag.is_file() and flag.stat().st_size:
                        assert flag.read_text()==str(stop)
                        proc.kill()
                        proc.wait(5)
                        assert proc.returncode!=0
                        return
                    time.sleep(.015)
            output=proc.communicate(timeout=20)[0].decode('utf8','replace')
            assert stop<0 and proc.returncode==0,(action,stop,proc.returncode,output)
            return output
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait(5)

def exercise(profile,stop,conflict=False,pressure=None):
    folder=root/f'{profile}_{stop}_{conflict}'
    game=folder/'game'
    bundle=folder/'bundle'
    game.mkdir(parents=True)
    folder.joinpath('fixture-only').touch()
    folder.joinpath('profile').write_text(profile)
    def put(rel,blob):
        p=game/rel
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(blob)
    put('OblivionRemastered.exe',b'bootstrap')
    put(shipping,b'fixture')
    put(data+'personal.txt',b'unrelated')
    put('save.sav',b'keep')
    artifacts={}
    files={data+c+'.esp':('content-'+c).encode() for c in 'ABC'}
    if profile=='full':files[plugin]=b'quickbar'
    (bundle/'payload').mkdir(parents=True)
    for i,(name,content) in enumerate(files.items()):
        h=sha(content)
        (bundle/'payload'/h).write_bytes(content)
        artifacts[str(i)]=dict(source='payload/'+h,path=name,sha256=h,size=len(content))
    catalog=dict(release='0.5.0',executableSha256=sha(b'fixture'),artifacts=artifacts,
                 profiles=[dict(id=profile,language='ru',voice='original',launch='OblivionRemastered.exe',artifacts=list(artifacts))])
    if profile=='full':catalog.update(json.loads((repo/'pack/update-rules.json').read_bytes()))
    (bundle/'catalog.json').write_text(json.dumps(catalog),'utf8')
    run(folder,'install')
    first=b'my first edit' if pressure is None else b'A'*(24<<20)
    put(data+'A.esp',first)
    put(data+'B.esp',b'my second edit')
    (game/data/'C.esp').unlink()
    if profile=='full':
        obj=json.loads((game/receipt).read_bytes())
        obj.pop('appliedConfigEdits')
        put(receipt,json.dumps(obj).encode())
        put(settings,b'[values]\r\nbNumbers=0\r\n')
    def snapshot():
        return {p.relative_to(game).as_posix():p.read_bytes() for p in game.rglob('*') if p.is_file()
                and ('.komp' not in p.parts or p==game/receipt)}
    before=snapshot()
    run(folder,'repair',stop)
    pending=game/undo
    assert pending.exists()==(stop>0)
    if stop:
        plan=json.loads(pending.read_bytes())
        assert len(plan)==(5 if profile=='full' else 4),plan
        for index,row in enumerate(plan):
            current=game/row['path']
            digest=sha(current.read_bytes()) if current.is_file() else None
            assert digest==row['after' if index<stop else 'before'],(index,row,digest)
    if conflict:
        latest=snapshot()
        put(data+'A.esp',b'external change')
        blocked=snapshot()
        assert 'conflict refused' in run(folder,'conflict') and pending.is_file() and snapshot()==blocked
        put(data+'A.esp',latest[data+'A.esp'])
    if pressure is None:
        run(folder,'recover')
    else:
        with pressure():
            run(folder,'recover')
    assert not pending.exists() and snapshot()==before
    run(folder,'recover')
    assert snapshot()==before
    if conflict:
        saved,=list((game/backup).rglob('A.esp'))
        original=saved.read_bytes()
        saved.write_bytes(b'changed backup')
        assert 'backup conflict refused' in run(folder,'backup-conflict')
        assert saved.read_bytes()==b'changed backup' and snapshot()==before and not pending.exists()
        saved.write_bytes(original)
    assert 'backup budget 0\n' in run(folder,'repair').replace('\r','')
    assert all((game/path).read_bytes()==value for path,value in files.items())
    assert (game/'save.sav').read_bytes()==b'keep' and (game/data/'personal.txt').read_bytes()==b'unrelated'
    if profile=='full':
        assert b'bNumbers=0' in (game/settings).read_bytes() and b'bHideSheathed=0' in (game/settings).read_bytes()
    restored=snapshot()
    run(folder,'clean')
    assert snapshot()==restored
    backups=sorted(p.read_bytes() for p in (game/backup).rglob('*') if p.is_file())
    print('recovered',profile,'step',stop,'conflict',conflict,'backup files',len(backups),'bytes',sum(map(len,backups)),flush=True)
    assert backups==sorted([first,b'my second edit']),list(map(len,backups))
    if pressure is None and profile=='full' and stop==1:
        put(data+'A.esp',b'new first version')
        put(data+'B.esp',b'my second edit')
        output=run(folder,'repair').replace('\r','')
        assert 'backup budget 17\n' in output,output
        assert sorted(p.read_bytes() for p in (game/backup).rglob('*') if p.is_file())==sorted(backups+[b'new first version'])
        seen=snapshot()
        # A second repair writes new files. Only their two recorded timestamps can change.
        expected=json.loads(restored[receipt])
        for item in expected['files']:
            if item['path'] in (data+'A.esp',data+'B.esp'):
                item['writeTime']=(game/item['path']).stat().st_mtime_ns//100+621355968000000000
        assert json.loads(seen[receipt])==expected,(json.loads(seen[receipt]),expected)
        assert seen==dict(restored,**{receipt:seen[receipt]})
        run(folder,'clean')
        print('PASS one new edit, one reused edit, old versions intact',flush=True)

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
        root=Path(tmp)
        driver=root/'recover.exe'
        sp.run([build['find_csc'](),'-nologo','-langversion:latest','-out:'+str(driver),
                tools/'komp159_recovery.cs'],check=True,cwd=root)
        print(app.name,sha(app.read_bytes()))
        for profile,stop,conflict in [('full',1,False),('fixed',2,True),('full',0,False),('full',3,False),
                                      ('full',4,False),('full',5,False),('fixed',4,False)]:
            exercise(profile,stop,conflict)
        print('PASS process interruption, rollback, conflict protection, retry and exact backup inventory')
