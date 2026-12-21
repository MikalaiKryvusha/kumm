"""Cumulative publisher and release-candidate installer over an isolated local feed."""
import hashlib
import json
import io
import zipfile
import os
from pathlib import Path
import runpy
import subprocess as sp
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

K=Path(__file__).resolve().parents[2]
work=K/'.work/komp042'
public=work/'github'
src=public/'KrinikOblivionLauncher'
build=runpy.run_path(str(src/'build.py'))
app=src/'bin'/f"KrinikOblivionLauncher_{build['version']()}.exe"
compiler=build['find_csc']()
print("Testing",app.name)
publish=runpy.run_path(str(public/'pack/cumulative.py'))
data='OblivionRemastered/Content/Dev/ObvData/Data/'
ship='OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe'
digest=lambda b:hashlib.sha256(b).hexdigest()
fp=digest(b'game')
header=f'<!-- krinik-game: 1.512.105.0 sha256:{fp} -->\n<!-- krinik-voice: independent -->'
voices=('original','SynthVoiceRu')
profiles=[(e,l,v) for e in ('fixed','full') for l in ('en','ru') for v in voices]
versions=('0.5.0','0.5.1','0.5.2','0.5.3','0.6.0','0.6.1')
requests=[]
errors={}
releases={}
catalogs={}
objects={}


def contents(version,edition,language,voice):
    files={'shared': b'stable', 'revert':b'changed' if version=='0.5.1' else b'initial',
           'language':language.encode(), 'voice':voice.encode()}
    if edition=='full':
        files['bonus']=b'full'
    if version=='0.5.1':
        files['retired']=b'retired'
    if version not in ('0.5.0','0.6.0'):
        files['since-first']=b'kept'
    if version in ('0.5.3','0.6.1'):
        files['final']=b'only final'
    return files


def generate(version):
    d=root/version
    bundle=d/('Krinik_Oblivion_Mod_Pack_'+version.replace('.','_'))
    catalogs[version]=bundle
    (bundle/'payload').mkdir(parents=True)
    rows=[]
    entries={}
    for e,l,v in profiles:
        keys=[]
        for name,value in contents(version,e,l,v).items():
            sha=digest(value)
            key=name+'-'+sha
            keys.append(key)
            (bundle/'payload'/sha).write_bytes(value)
            entries[key]=dict(path=data+name+'.txt',size=len(value),sha256=sha,source='payload/'+sha)
        rows.append(dict(id=e,language=l,voice=v,launch='OblivionRemastered.exe',artifacts=keys))
    primary=[p for p in rows if (p['language']=='ru')==(p['voice']==voices[1])]
    catalog=dict(release=version,gameVersion='1.512.105.0',executableSha256=fp,
                 artifacts=entries,profiles=primary,voiceVariants=[p for p in rows if p not in primary])
    (bundle/'catalog.json').write_text(json.dumps(catalog),'utf8')
    base=None if version.endswith('.0') else root/(version[:-1]+'0')/'remote'
    cmd=[sys.executable,'-B','-I',public/'pack/make_manifest.py',bundle,'--version',version,'--tag','v'+version,'--out',d/'full']
    if base:cmd.extend(['--previous',base/'manifest.json'])
    sp.run(cmd,check=True,stdout=sp.DEVNULL)
    notes=d/'source.md'
    notes.write_text(header,'utf8')
    if version in ('0.5.0','0.5.3'):
        source=d/'full/manifest.json'
        good=source.read_bytes()
        inventory=json.loads(good)
        victim=next(x for x in inventory['files'] if x['path'].startswith('payload/'))
        inventory['files'].remove(victim)
        source.write_text(json.dumps(inventory),'utf8')
        try:publish['stage'](d/'full',base,d/'rejected',notes)
        except ValueError as ex:assert 'catalog' in str(ex).lower(),ex
        else:raise AssertionError('published without '+victim['path'])
        assert not (d/'rejected').exists() and not (d/'rejected.notes.md').exists()
        source.write_bytes(good)
        def rejected(reason):
            try:publish['stage'](d/'full',base,d/'rejected',notes)
            except ValueError as ex:assert reason in str(ex).lower(),ex
            else:raise AssertionError(reason)
            assert not (d/'rejected').exists() and not (d/'rejected.notes.md').exists()
        notes.write_text(header.replace(fp,'a'*64),'utf8')
        rejected('release notes')
        notes.write_text(header,'utf8')
        inventory=json.loads(good)
        member=next(x for x in inventory['files'] if 'group' in x and x['path'].startswith('payload/'))
        member['group']=next(x['group'] for x in inventory['files'] if x['path']=='catalog.json')
        source.write_text(json.dumps(inventory),'utf8')
        rejected('member')
        source.write_text(json.dumps(dict(json.loads(good),requiredOperations=['futureAction'])),'utf8')
        rejected('operations')
        source.write_bytes(good)
        raw=(bundle/'catalog.json').read_bytes()
        duplicate=dict(catalog,voiceVariants=[catalog['voiceVariants'][0]]*4)
        (bundle/'catalog.json').write_text(json.dumps(duplicate),'utf8')
        alternate=[str(d/'alternate') if str(arg)==str(d/'full') else arg for arg in cmd]
        sp.run(alternate,check=True,stdout=sp.DEVNULL)
        try:publish['stage'](d/'alternate',base,d/'rejected',notes)
        except ValueError as ex:assert 'profile matrix' in str(ex),ex
        else:raise AssertionError('duplicate profile accepted')
        for key,edits in [('empty-map',{}),('missing-quickbar',json.loads((public/'pack/update-rules.json').read_bytes())['configEdits'])]:
            (bundle/'catalog.json').write_text(json.dumps(dict(catalog,configEdits=edits)),'utf8')
            rejectcmd=[str(d/key) if str(arg)==str(d/'full') else arg for arg in cmd]
            sp.run(rejectcmd,check=True,stdout=sp.DEVNULL)
            try:publish['stage'](d/key,base,d/'rejected',notes)
            except ValueError as ex:assert 'catalog' in str(ex).lower(),ex
            else:raise AssertionError(key)
            assert not (d/'rejected').exists() and not (d/'rejected.notes.md').exists()
        (bundle/'catalog.json').write_bytes(raw)
    m=publish['stage'](d/'full',base,d/'remote',notes)
    body=(d/'remote.notes.md').read_text('utf8')
    if base:
        assert m['base']['assets'] and 'krinik-game:' not in body
    try:publish['release_notes'](header+'\n'+header,m)
    except ValueError:pass
    else:raise AssertionError('unsafe marker')
    assets=[]
    for f in (d/'remote').iterdir():
        route='/'+version+'/'+f.name
        obj=objects[route]=f.read_bytes()
        assets.append(dict(name=f.name,size=len(obj),digest='sha256:'+digest(obj),browser_download_url=url+route))
    releases[version]=dict(body=body,tag_name='v'+version,assets=assets)


class Local(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        requests.append(self.path)
        if self.path in errors:
            self.send_error(errors.pop(self.path))
            return
        if self.path not in objects:
            self.send_error(404)
            return
        value=objects[self.path]
        self.send_response(200)
        self.send_header('Content-Length',str(len(value)))
        self.end_headers()
        self.wfile.write(value)


def fixture(name):
    here=root/name
    for rel in (ship,'OblivionRemastered.exe'):
        path=here/'game'/rel
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(b'game')
    (here/'fixture-only').touch()
    (here/'game'/data).mkdir(parents=True)
    (here/'game/personal.sav').write_bytes(b'keep')
    return here


def run(here,version,profile,action='cold',failure=False):
    base=version[:-1]+'0'
    feed=[releases[version]]
    if base!=version:feed.append(releases[base])
    (here/'release.json').write_text(json.dumps(feed),'utf8')
    env=dict(os.environ,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=str(here/'state'),
             KRINIK_LAUNCHER_FEED=url,TMP=str(here),TEMP=str(here))
    e,l,v=profile
    game=here/'game'
    receipt=game/'.komp/installation.json'
    requests.clear()
    args=[driver,app,root,e,l,'0.5.1',version,catalogs[version].name]
    args+=['profile',action,v] if action not in ('remove','upgrade','interrupted') else [action]
    result=sp.run(args,cwd=here,env=env,capture_output=True,timeout=40)
    assert (game/'personal.sav').read_bytes()==b'keep'
    assert all(path.split('/')[1] in (version,base) for path in requests),requests
    if failure:
        assert result.returncode!=0 and not receipt.exists(),(result.stdout,result.stderr)
        return
    if result.returncode:
        print(result.stdout.decode('utf8','replace'),result.stderr.decode('utf8','replace'),requests)
        raise AssertionError((version,profile,action))
    if action=='remove':
        assert not receipt.exists() and not list((game/data).glob('*.txt'))
        return
    if action=='unsupported':
        assert not receipt.exists() and not (game/'.komp/undo.json').exists()
        assert requests==['/'+version+'/manifest.json'],requests
        return
    state=json.loads(receipt.read_text('utf-8-sig'))
    assert (state['version'],state['profile'],state['language'],state['voice'])==(version,e,l,v)
    got={p.stem:p.read_bytes() for p in (game/data).glob('*.txt')}
    assert contents(version,*profile)==got,got
    assert len(set(requests))==len(requests),requests
    if action=='offline':assert not requests
    return sum(len(objects[n]) for n in requests)


with tempfile.TemporaryDirectory(dir=work/'_work') as tmp, ThreadingHTTPServer(('127.0.0.1',0), Local) as http:
    root=Path(tmp)
    url='http://127.0.0.1:'+str(http.server_port)
    driver=root/'trial.exe'
    sp.run([compiler,'-nologo','-langversion:latest','-out:'+str(driver),Path(__file__).with_name('komp040_transfer.cs')],check=True)
    for version in versions:generate(version)
    thread=threading.Thread(target=http.serve_forever,daemon=True)
    thread.start()
    try:
        version='0.6.0'
        target=catalogs[version]
        meta='/'+version+'/manifest.json'
        original=objects[meta]
        initial=releases[version]
        with io.BytesIO() as data_stream:
            with zipfile.ZipFile(data_stream,'w') as archive:
                for file in target.rglob('*'):
                    if file.is_file():archive.write(file,file.relative_to(target.parent).as_posix())
            zipped=data_stream.getvalue()
        zipname=target.name+'.zip.001'
        route='/'+version+'/'+zipname
        objects[route]=zipped
        bad_inventory=json.dumps(dict(json.loads(original),requiredOperations=['futureAction'])).encode()
        objects[meta]=bad_inventory
        def asset(name,uri,blob):
            return dict(name=name,size=len(blob),digest='sha256:'+digest(blob),browser_download_url=url+uri,state='uploaded')
        releases[version]=dict(tag_name='v'+version,body=header.splitlines()[0],
                assets=[asset(zipname,route,zipped),asset('manifest.json',meta,bad_inventory)])
        for partial in (False,True):
            here=fixture('mixed-'+str(partial))
            cached=here/'game/.komp/downloads'/(target.name+'_parts')/zipname
            if partial:
                cached.parent.mkdir(parents=True)
                cached.write_bytes(zipped[:100])
            run(here,version,profiles[0],'unsupported')
            if partial:assert cached.read_bytes()==zipped[:100]
            print('PASS unsupported, ZIP cache',partial,requests)
        objects[meta]=original
        releases[version]=initial
        run(here,version,profiles[0])
        print('PASS corrected standalone retry')
        for i,profile in enumerate(profiles):
            here=fixture('clean'+str(i))
            cold=run(here,'0.5.3',profile)
            assert {r.split('/')[1] for r in requests}=={'0.5.0','0.5.3'}
            if i==0:bad=next(r for r in requests if r.startswith('/0.5.0/'))
            if i in (0,7):
                assert run(here,'0.5.3',profile,'verify')==0
                # Lose exactly one managed object and its immutable cache. No intermediate release may be fetched.
                victim=here/'game'/data/'final.txt'
                sha=digest(victim.read_bytes())
                (here/'game'/catalogs['0.5.3'].name/'payload'/sha).unlink()
                victim.unlink()
                run(here,'0.5.3',profile,'verify')
                assert len([r for r in requests if not r.endswith('.json')])==1,requests
                print('PASS targeted repair requests',requests)
                assert run(here,'0.5.3',profile,'verify')==0
            assert run(here,'0.5.3',profile,'offline')==0
            run(here,'0.5.3',profile,'remove')
            here=fixture('skip'+str(i))
            run(here,'0.5.1',profile)
            warm=run(here,'0.5.3',profile,'upgrade')
            print('PASS',profile,'clean',cold,'upgrade',warm)
        for version in ('0.5.0','0.5.2'):
            here=fixture('from'+version)
            run(here,version,profiles[0])
            run(here,'0.5.3',profiles[0],'upgrade')
        run(here,'0.6.0',profiles[0],'upgrade')
        run(here,'0.6.1',profiles[0],'upgrade')
        here=fixture('retry')
        errors[bad]=404
        run(here,'0.5.3',profiles[0],failure=True)
        assert not errors
        run(here,'0.5.3',profiles[0])
        run(here,'0.5.3',profiles[-1],'switch')
        run(here,'0.5.3',profiles[0],'offline')
        print('PASS base + patch only, old series, missing unit, retry, switch and offline reuse')
    finally:
        http.shutdown()
        thread.join()
