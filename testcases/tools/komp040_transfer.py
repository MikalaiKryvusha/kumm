"""Local-only release simulation: pause one asset midway, then repeat against the same staging folder."""
import argparse
import os,hashlib, json,subprocess as sp,threading, tempfile, shutil, runpy, time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import unquote

K=Path(__file__).resolve().parents[2]
O=K.parent/'OblivionRemastered'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--candidate',type=Path,help='directory containing 0.4.1 manifest.json')
parser.add_argument('--edition',choices=['fixed','full'],default='fixed')
parser.add_argument('--language',choices=['ru','en'],default='en')
parser.add_argument('--cycle',action='store_true',help='cold Fixed EN, voice change, offline return, remove')
parser.add_argument('--clean-voice', choices=['original','SynthVoiceRu'], help='install a specific cumulative profile and remove it')
parser.add_argument('--fault', choices=['base','damaged','largest','space'], help='one failure before retrying on the same files. space: the drive is almost full, the update has to refuse and change nothing, 6 GB stay free for the machine')
parser.add_argument('--window',choices=['ru','en'],help='update Fixed EN on a private desktop in this UI language')
parser.add_argument('--cumulative',type=Path,help='local cumulative replay directory for the candidate')
parser.add_argument('--from',dest='start',choices=['0.4.0','0.4.1','0.4.2','0.4.3'],default='0.4.0',help='installed pack before a cumulative update')
parser.add_argument('--launcher',type=Path,help='the published launcher instead of a local build')
parser.add_argument('--notes',type=Path,help='release text of the candidate')
parser.add_argument('--work',type=Path,help='scratch folder, default beside the launcher tree')
parser.add_argument('--signed',action='store_true',help='Use a disposable copy of the original Bethesda executable')
parser.add_argument('--installed-by',type=Path,help='launcher that installs the old pack, default the tested one')
parser.add_argument('--limit',type=int,default=499999999,help='largest download the update may ask for, in bytes')
args=parser.parse_args()
if args.window and (not args.cumulative or args.start!='0.4.1' or args.edition!='fixed' or args.language!='en' or args.cycle or args.clean_voice or args.fault):
    parser.error('--window requires a cumulative update of Fixed EN from 0.4.1')
if args.clean_voice or args.fault:
    if not args.cumulative or args.cycle:parser.error('use the cumulative stand without --cycle')
    if args.fault=='base' and not args.clean_voice:parser.error('base needs a clean installation')
    if args.fault=='damaged' and args.clean_voice:parser.error('damaged needs an update')
    if args.fault in ('largest','damaged') and args.edition!='full':parser.error('select Full for a payload update')
if args.signed and not args.cumulative:parser.error('--signed requires the current launcher')
if args.cumulative and not args.candidate:parser.error('cumulative replay needs the full reference')
if (args.start!='0.4.0' or args.launcher or args.notes or args.work) and not args.cumulative:parser.error('these options need --cumulative')
if args.cycle and (not args.candidate or args.edition!='fixed' or args.language!='en'):
    parser.error('--cycle needs --candidate and Fixed EN')
edition,language=args.edition,args.language
if args.candidate:
    library=K/'.work/komp041/github/KrinikOblivionLauncher'
    launcher=library/'bin/KrinikOblivionLauncher_0.4.1.exe'
    old=O/'releases/0.4.0-rc1/Krinik_Oblivion_Mod_Pack_0_4_0'
    if args.start=='0.4.1':old=K/'.work/komp041/_work/full05/Krinik_Oblivion_Mod_Pack_0_4_1'
    if args.start=='0.4.2':old=K/'.work/pack050/base042/Krinik_Oblivion_Mod_Pack_0_4_2'
    if args.start=='0.4.3':old=K/'.work/ft_build43/_work/cand11/Krinik_Oblivion_Mod_Pack_0_4_3'  # the published one, 27e3cdfa1144
    deliver=args.candidate.resolve()
else:
    library=O/'github/KrinikOblivionLauncher'
    launcher=library/'bin/KrinikOblivionLauncher_0.4.0.exe'
    old=O/'releases/0.3.0/Krinik_Oblivion_Mod_Pack_0_3_0'
    deliver=O/'_work/plan96/release_v0.4.0'
game=Path('D:/Games/Oblivion/Oblivion_Remastered')
w=K/('.work/komp041/_work/transfer-'+edition+'-'+language if args.candidate else '.work/komp_research/plan96')
if args.cycle:w=w.with_name('transfer-cycle')
if args.cumulative:
    w=(args.work.resolve() if args.work else K/'.work/komp042/_work')/(w.name+{'0.4.0':'','0.4.1':'-from041','0.4.2':'-from042','0.4.3':'-from043'}[args.start])
    from komp_launcher_tree import SRC as library

w.mkdir(parents=True,exist_ok=True)
b=runpy.run_path(str(library/'build.py'))
if args.cumulative:
    launcher=library/'bin'/f"KrinikOblivionLauncher_{b['version']()}.exe"
    if os.getenv("KOMP_MEASURE_DLL"):
        launcher=Path(os.environ["KOMP_MEASURE_DLL"])
    if args.launcher:launcher=args.launcher.resolve()
    print("Testing",launcher.name)
manifest=json.loads((deliver/'manifest.json').read_bytes())
files={a['asset']:a['sha256'] for a in manifest['groups']}
for entry in manifest['files']:
    if 'asset' in entry:files[entry['asset']]=entry['sha256']
    for part in entry.get('parts',[]):files[part['asset']]=part['sha256']
files['manifest.json']=hashlib.sha256((deliver/'manifest.json').read_bytes()).hexdigest()
assert set(files)=={f.name for f in deliver.iterdir()}
routes={name:deliver/name for name in files}
inventory='manifest.json'
if args.cumulative:
    inventory='cumulative.json'
    basis=O/'releases/0.4.0-rc1/release_v0.4.0'
    remote=args.cumulative.resolve()
    routes={p.name:p for p in remote.iterdir()}
    routes.update({'base/'+p.name:p for p in basis.iterdir()})
    patch=json.loads(routes[inventory].read_bytes())
    assert patch['files']==manifest['files'] and patch['groups']==manifest['groups']
    largest=max(remote.iterdir(),key=lambda f:f.stat().st_size).name

class Local(BaseHTTPRequestHandler):
    injected=None
    broken=None
    resumed=None
    total=0
    requests=[]
    def log_message(self,*args):pass
    def do_GET(self):
        key=unquote(self.path[1:])
        if args.window and key.split('?')[0]=='releases':
            data=(root/'release.json').read_bytes()
            self.send_response(200)
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if key not in routes:
            Local.requests.append(('404 '+key,0,0))
            return self.send_error(404)
        if args.fault=='base' and key.startswith('base/') and not Local.injected:
            Local.injected=key
            return self.send_error(404)
        path=routes[key]
        if args.cumulative:key=path.name
        n=path.stat().st_size
        r=self.headers.get('Range','')
        start=int(r[6:-1]) if r else 0
        Local.requests.append((key,start,n))
        self.send_response(206 if r else 200)
        self.send_header("Content-Length",str(n-start))
        if r:
            self.send_header("Content-Range",f"bytes {start}-{n-1}/{n}")
            if key==Local.broken:Local.resumed=start
        self.end_headers()
        with path.open('rb') as src:
            src.seek(start)
            if args.fault=='damaged' and key==largest and not Local.injected:
                Local.injected=key
                self.wfile.write(bytes([src.read(1)[0]^1]))
            interrupt=(key==largest if args.cumulative else n>1000000) and not (args.cycle or args.clean_voice or args.fault)
            if args.fault=='largest':interrupt=key==largest
            if interrupt and Local.broken is None:
                Local.broken=key
                chunk=src.read(n//2)
                self.wfile.write(chunk)
                Local.total+=len(chunk)
                self.wfile.flush()
                self.close_connection=True
                return
            shutil.copyfileobj(src,self.wfile,1024*1024)
            Local.total+=n-start

with tempfile.TemporaryDirectory(dir=w,prefix='loopback-') as tmp:
    root=Path(tmp)
    assert root.resolve().parent==w.resolve()
    (root/'fixture-only').touch()
    target=root/'game'
    old_copy=root/'old'
    (old_copy/'payload').mkdir(parents=True)
    if not args.clean_voice:shutil.copyfile(old/'catalog.json',old_copy/'catalog.json')
    oldcat=json.loads((old/'catalog.json').read_bytes())
    for name in {a['source'] for a in oldcat['artifacts'].values()}:
        assert Path(name).parts[0]=='payload' and '..' not in name
        if not args.clean_voice:os.link(old/name,old_copy/name)
    if args.cumulative and not (args.clean_voice or args.cycle) and edition=='full':
        # An update can reuse the largest ZIP and request less than 1 MB in total.
        oldfiles={a['sha256'] for a in oldcat['artifacts'].values()}
        full=json.loads((deliver.parent/manifest['root']/'catalog.json').read_bytes())
        chosen,=[p for p in full['profiles'] if p['id']==edition and p['language']==language]
        needed={full['artifacts'][key]['source'] for key in chosen['artifacts']}
        names=set()
        for item in manifest['files']:
            if item['path'] not in needed or item['sha256'] in oldfiles:continue
            if 'parts' in item:names.update(part['asset'] for part in item['parts'])
            else:names.add(item.get('asset') or item['group'])
        largest=max(sorted(names),key=lambda name:(deliver/name).stat().st_size)
    def copy(rel,orig=False):
        dst=target/rel
        assert dst.resolve().is_relative_to(target)
        dst.parent.mkdir(exist_ok=True,parents=True)
        # A stock file that the installed pack leaves alone has no backup, the game still holds it. The launcher checks its hash.
        saved=game/'.komp/originals'/rel
        shutil.copyfile(saved if orig and saved.is_file() else game/rel,dst)
    for name in ['OblivionRemastered.exe','OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe',*oldcat['requiredFiles']]:
        copy(name)
    if args.signed:
        shipping=Path('OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe')
        shutil.copyfile(game/'_original files'/shipping,target/shipping)
        assert hashlib.sha256((target/shipping).read_bytes()).hexdigest()!=oldcat['executableSha256']
    for cat in [oldcat,json.loads((deliver.parent/manifest['root']/'catalog.json').read_bytes())]:
        profile,=[p for p in cat['profiles'] if p['id']==edition and p['language']==language]
        for k in profile['artifacts']:
            a=cat['artifacts'][k]
            if a['original']:copy(a['path'],True)
    if args.cycle or args.clean_voice:
        originals={a['path']:a['original'] for a in cat['artifacts'].values() if a['original']}
        for name in originals:copy(name,True)
    personal=target/'personal.sav'
    personal.write_bytes(b'untouched')
    settings=target/'OblivionRemastered/Binaries/Win64/MSPR/config/mspr.quickbar.ini'
    original_settings=b'[msprsdk]\r\nSchema=1\r\n[values]\r\nbNumbers=1\r\nbHideSheathed=1\r\n'
    settings.parent.mkdir(exist_ok=True,parents=True)
    settings.write_bytes(original_settings)
    # Unrelated work with a similar suffix, and an existing target holding user notes.
    stale=target/'Krinik_Notes.staging'
    occupied=target/manifest['root']
    same_version=target/(manifest['root']+'.staging')
    for place in [stale,occupied,same_version]:
        place.mkdir()
        (place/'mine.txt').write_text(place.name,'utf8')
    with ThreadingHTTPServer(('127.0.0.1',0),Local) as http:
        url='http://127.0.0.1:'+str(http.server_port)
        entries=[dict(name=key,browser_download_url=url+'/'+key,digest='sha256:'+sha,size=(deliver/key).stat().st_size) for key,sha in files.items()]
        body=''
        if args.candidate:
            body=(args.notes.read_text('utf8') if args.notes else
                  runpy.run_path(str(K/'.work/komp041/tools/pack041/release_body.py'))['body'](deliver.parent/manifest['root']))
        releases=[dict(tag_name=manifest['tag'],assets=entries,body=body)]
        if args.cumulative:
            api=runpy.run_path(str(library.parent/'pack/cumulative.py'))
            def assets(doc,folder,meta,prefix):
                units=api['units'](doc)
                for name in doc.get('base',{}).get('assets',[]): del units[name]
                raw=(folder/meta).read_bytes()
                units[meta]=(len(raw),hashlib.sha256(raw).hexdigest())
                return [dict(name=k,size=s,digest='sha256:'+h,browser_download_url=url+'/'+prefix+k) for k,(s,h) in units.items()]
            releases[0].update(body=api['release_notes'](body,patch),assets=assets(patch,remote,inventory,''))
            releases.append(dict(tag_name=patch['base']['tag'],body=body.splitlines()[0],
                assets=assets(json.loads((basis/'manifest.json').read_bytes()),basis,'manifest.json','base/')))
            if manifest['version']!='0.4.1':
                # The public feed also holds 0.4.1. Any request for it is recorded as a 404 and fails the run.
                between=K/'.work/komp041/_work/full05/delivery'
                releases.insert(1,dict(tag_name='v0.4.1',body=body.splitlines()[0],
                    assets=assets(json.loads((between/'manifest.json').read_bytes()),between,'manifest.json','v041/')))
        if args.window:
            # Delivery.Decide also requires the independent launcher release in the feed.
            releases.append(dict(tag_name='launcher-v0.5.1',body='',assets=[]))
        (root/'release.json').write_text(json.dumps(releases),'utf8')
        t=threading.Thread(target=http.serve_forever,daemon=True)
        t.start()
        try:
            env=dict(os.environ,TMP=str(root),TEMP=str(root),KRINIK_LAUNCHER_STATE_DIR=str(root/'state'),KRINIK_LAUNCHER_DRY='1', KRINIK_LAUNCHER_FEED=url,KOMP_TRANSFER_LIMIT=str(args.limit))
            exe=root/'trial.exe'
            sp.run([str(b['find_csc']()),'-nologo','-langversion:latest','-out:'+str(exe),str(Path(__file__).with_suffix('.cs'))],env=env,check=True)
            def trial(app,*mode):
                return sp.run([exe,app,w,edition,language,oldcat['release'],manifest['version'],manifest['root'],*mode],cwd=root,env=env,timeout=420 if args.limit<10**9 else 1700)
            # Plan 172 D3/D6/D8. Verify the selected files on disk independently of the receipt.
            if args.clean_voice:
                voice=args.clean_voice
                choice,=[p for p in cat['profiles']+cat['voiceVariants']
                         if (p['id'],p['language'],p['voice'])==(edition,language,voice)]
                receipt=target/'.komp/installation.json'
                sources={cat['artifacts'][k]['source'] for k in choice['artifacts']}
                assets=set()
                for item in manifest['files']:
                    if item['path'] in sources:
                        if 'parts' in item:assets.update(part['asset'] for part in item['parts'])
                        else:assets.add(item.get('asset') or item['group'])
                ceiling=str(sum((deliver/name).stat().st_size for name in assets))
                def verify_files():
                    state=json.loads(receipt.read_text('utf-8-sig'))
                    assert (state['version'],state['profile'],state['language'],state['voice'])==(manifest['version'],edition,language,voice)
                    for key in choice['artifacts']:
                        a=cat['artifacts'][key]
                        with (target/a['path']).open('rb') as f:
                            assert hashlib.file_digest(f,'sha256').hexdigest()==a['sha256'],a['path']
                if args.fault:
                    assert trial(launcher,'profile','cold',voice,ceiling).returncode and (Local.injected or Local.broken)
                    assert not receipt.exists() and settings.read_bytes()==original_settings
                    for name,sha in originals.items():
                        with (target/name).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sha
                    print('refused',args.fault,Local.injected or Local.broken,'originals intact')
                trial(launcher,'profile','cold',voice,ceiling).check_returncode()
                if args.fault=='largest':
                    assert Local.resumed==routes[largest].stat().st_size//2
                    assert [offset for name,offset,_ in Local.requests if name==largest]==[0,Local.resumed]
                    print('resumed largest at',Local.resumed)
                verify_files()
                assert {f.relative_to(occupied).as_posix() for f in (occupied/'payload').iterdir()}==sources
                assert {k for k,_,_ in Local.requests if k in assets}==assets
                assert not any(k.startswith('404 ') for k,_,_ in Local.requests)
                assert any(k in patch['base']['assets'] for k,_,_ in Local.requests)
                after=list(Local.requests)
                trial(launcher,'profile','offline',voice,'0').check_returncode()
                trial(launcher,'remove').check_returncode()
                assert not receipt.exists() and Local.requests==after
                for name,sha in originals.items():
                    with (target/name).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sha
                assert personal.read_bytes()==b'untouched'
                assert b'bNumbers=1' in settings.read_bytes()
                assert sorted(p.read_text('utf8') for p in target.rglob('mine.txt'))==sorted(p.name for p in (occupied,stale,same_version))
                (w/('requests_'+voice+'.json')).write_text(json.dumps(after,indent=2))
                print('PASS clean',edition,language,voice,len(choice['artifacts']),'hashes, bytes',Local.total,'offline and removal, originals',len(originals))
                raise SystemExit(0)
            if args.cycle:
                def wanted(voice):
                    row,=[p for p in cat['profiles']+cat['voiceVariants']
                          if (p['id'],p['language'],p['voice'])==('fixed','en',voice)]
                    return {cat['artifacts'][key]['source'] for key in row['artifacts']}
                def units(paths):
                    names=set()
                    for item in manifest['files']:
                        if item['path'] in paths:
                            if 'parts' in item:names.update(p['asset'] for p in item['parts'])
                            else:names.add(item.get('asset') or item['group'])
                    return names
                first=wanted('original')
                trial(launcher,'cold').check_returncode()
                cold=units(first|{'catalog.json'})|{inventory}
                assert sorted(key for key,_,_ in Local.requests)==sorted(cold),Local.requests
                assert {f.relative_to(occupied).as_posix() for f in (occupied/'payload').iterdir()}==first
                before=Local.total
                # A previously downloaded pack supplies the large voice archives.
                old_copy.rename(target/'Krinik_previous')
                cached={a['source'] for a in oldcat['artifacts'].values()}
                extra=units(wanted('SynthVoiceRu')-first-cached)
                trial(launcher,'voice').check_returncode()
                assert sorted(key for key,_,_ in Local.requests)==sorted([*cold,*extra]),Local.requests
                price=sum((deliver/name).stat().st_size for name in extra)
                assert price==Local.total-before and price>0
                assert (root/'offers.txt').read_text().splitlines()[-2:]==[str(price)]*2
                assert {f.relative_to(occupied).as_posix() for f in (occupied/'payload').iterdir()}==first|wanted('SynthVoiceRu')
                after=list(Local.requests)
                http.shutdown()
                trial(launcher,'offline').check_returncode()
                trial(launcher,'remove').check_returncode()
                assert after==Local.requests
                for name,sha in originals.items():
                    with (target/name).open('rb') as src:assert hashlib.file_digest(src,'sha256').hexdigest()==sha
                (w/'requests.json').write_text(json.dumps(Local.requests,indent=2))
                print('PASS cold',before,'voice',price,'offline and removal 0, originals',len(originals))
                raise SystemExit(0)
            if args.candidate:
                trial((args.installed_by.resolve() if args.installed_by else launcher) if args.cumulative else old.parent/'KrinikOblivionLauncher_0.4.0.exe','old').check_returncode()
                if args.window:
                    import sys
                    sys.path.insert(0,str(Path(__file__).parent))
                    from komp042_window import walk
                    walk(root,launcher,env,args.window,w,manifest['version'])
                    receipt=json.loads((target/'.komp/installation.json').read_text('utf-8-sig'))
                    assert receipt['version']==manifest['version'] and receipt['profile']==edition
                    assert receipt['language']==language and receipt['voice']=='original'
                    assert settings.read_bytes()==original_settings and personal.read_bytes()==b'untouched'
                    assert not any(key.startswith('404 ') for key,_,_ in Local.requests)
                    print('PASS window',args.window,receipt['version'],Local.total)
                    raise SystemExit(0)
                if not args.cumulative:
                    assert 'voice' not in json.loads((target/'.komp/installation.json').read_text('utf-8-sig'))
                empty=lambda:{p.relative_to(target).as_posix() for p in target.rglob('*') if p.is_dir() and not any(p.iterdir())}
                before=empty()
                if os.getenv("KOMP_HASH_LOG"):
                    with Path(os.environ["KOMP_HASH_LOG"]).open("a") as out:out.write("START\n")
                if args.fault=='space':
                    listing=lambda:{p.relative_to(target).as_posix():(p.stat().st_size,p.stat().st_mtime_ns) for p in target.rglob('*') if p.is_file()}
                    snapshot,filler=listing(),root/'filler.bin'
                    try:
                        # truncate() of Python writes every zero: 80 GB and four minutes a run. fsutil only takes the room.
                        sp.run(['fsutil','file','createnew',str(filler),str(shutil.disk_usage(target).free-6*10**9)],check=True,capture_output=True)
                        print(f'free now {shutil.disk_usage(target).free/1e9:.2f} GB',flush=True)
                        assert shutil.disk_usage(target).free<10**10  # other programs of the machine write and delete meanwhile
                        trial(launcher,'refuse-space').check_returncode()
                    finally:
                        filler.unlink(missing_ok=True)
                    after=listing()
                    changed={k for k in snapshot.keys()|after.keys() if snapshot.get(k)!=after.get(k)}
                    # The launcher counts the room from the new catalogue, so it has to fetch that one first. It keeps it in its own
                    # download folder for the next try. Everything else has to wait for the room, and nothing outside may change.
                    catalogue,=[f['group'] for f in manifest['files'] if f['path']=='catalog.json']
                    payload=[k for k,_,_ in Local.requests if k not in (inventory,catalogue)]
                    kept={k for k in changed if k.startswith('.komp/downloads/') and k not in snapshot}
                    print('requests',Local.requests,'kept for the next try',sorted(kept),sum(after[k][0] for k in kept),'bytes')
                    assert not payload and changed==kept,(payload,sorted(changed-kept)[:20])
                    for key in next(p for p in oldcat['profiles'] if p['id']==edition and p['language']==language)['artifacts']:
                        a=oldcat['artifacts'][key]
                        with (target/a['path']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==a['sha256'],a['path']
                    print('PASS space: refused, only the catalogue fetched, every installed file as before by hash')
                    raise SystemExit(0)
                if args.fault=='damaged':
                    journal=target/'.komp/installation.json'
                    snapshot=journal.read_bytes()
                    trial(launcher,'refuse-extra').check_returncode()
                    assert Local.injected==largest and journal.read_bytes()==snapshot
                    for key in next(p for p in oldcat['profiles'] if p['id']==edition and p['language']==language)['artifacts']:
                        a=oldcat['artifacts'][key]
                        with (target/a['path']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==a['sha256'],a['path']
                    print('refused damaged',largest,'previous installation intact')
                    test=trial(launcher,'upgrade')
                else:
                    # The room the update really takes: free bytes of the drive before it, at the lowest moment and after it.
                    free=lambda:shutil.disk_usage(target).free
                    start,low,ready=free(),[free()],threading.Event()
                    def watch():
                        while not ready.wait(.25):low[0]=min(low[0],free())
                    watcher=threading.Thread(target=watch,daemon=True)
                    watcher.start()
                    clock=time.monotonic()
                    # The largest file is dropped at its half when this update asks for it. Then the driver has to expect one failure, in Fixed too.
                    new=json.loads((deliver.parent/manifest['root']/'catalog.json').read_bytes())
                    owner,=[p for p in new['profiles'] if p['id']==edition and p['language']==language]
                    sources={new['artifacts'][k]['source'] for k in owner['artifacts']}
                    known={a['sha256'] for a in oldcat['artifacts'].values()}
                    asked={x for f in manifest['files'] if f['path'] in sources and f['sha256'] not in known
                           for x in ([part['asset'] for part in f['parts']] if 'parts' in f else [f.get('asset') or f['group']])}
                    test=trial(launcher,'dropped' if edition=='full' or largest in asked else edition)
                    ready.set();watcher.join()
                    print(f'room taken at most {(start-low[0])/1e9:.2f} GB, at the end {(start-free())/1e9:.2f} GB, {time.monotonic()-clock:.0f} s',flush=True)
            else:
                test=trial(launcher)
        finally:
            http.shutdown()
            t.join()
            log=root/'KrinikOblivionLauncher.log'
            if log.is_file():shutil.copyfile(log,w/'transfer-log.txt')
        assert test.returncode==0 and 0<Local.total<max(500000000,args.limit*1.05),(test.returncode,Local.requests)
        if (not args.candidate or edition=='full') and args.fault!='damaged':
            assert Local.broken and Local.resumed,Local.requests
        selected=manifest['files']
        if args.candidate:
            # Charge each new transfer unit once. A dropped response must resume exactly at half.
            oldfiles={item['sha256'] for item in oldcat['artifacts'].values()}
            current=json.loads((deliver.parent/manifest['root']/'catalog.json').read_bytes())
            profile,=[p for p in current['profiles'] if p['id']==edition and p['language']==language]
            sources={current['artifacts'][key]['source'] for key in profile['artifacts']} | {'catalog.json'}
            selected=[item for item in manifest['files'] if item['path'] in sources]
            assert len(selected)==len(sources)
            actual={f.relative_to(occupied).as_posix() for f in (occupied/'payload').iterdir()}
            assert actual==sources-{'catalog.json'},actual ^ sources
            expected=set()
            for item in selected:
                if item['sha256'] in oldfiles:continue
                if 'group' in item:expected.add(item['group'])
                elif 'asset' in item:expected.add(item['asset'])
                else:expected.update(part['asset'] for part in item['parts'])
            requests=[key for key,_,_ in Local.requests if key!=inventory]
            (w/'requests.json').write_text(json.dumps(Local.requests,indent=2))
            assert set(requests)==expected and len(requests)==len(expected)+int(Local.broken is not None),Local.requests  # the dropped transfer asks twice
            expected_size=sum((deliver/name).stat().st_size for name in expected)
            metadata=(deliver/next(x['group'] for x in selected if x['path']=='catalog.json')).stat().st_size
            wasted=routes[largest].stat().st_size if args.fault=='damaged' else 0
            assert Local.total==expected_size+routes[inventory].stat().st_size+wasted,Local.requests
            if args.fault=='damaged':
                assert requests.count(largest)==2
            elif Local.broken:
                assert Local.resumed==(deliver/Local.broken).stat().st_size//2
                # Completed units before the interrupted one cost nothing on the retry.
                prior=sum((deliver/name).stat().st_size for name in requests[1:requests.index(Local.broken)])
                assert (root/'offers.txt').read_text().splitlines()==list(map(str,[expected_size-metadata,expected_size-metadata-prior-Local.resumed]))
            else:
                assert (root/'offers.txt').read_text().splitlines()==[str(expected_size-metadata)]
            if edition=='fixed':
                # House rule 46i: whatever is new in Fixed is the file of Full. Until 0.4.3 this line demanded an unchanged Fixed, bug 279.
                rows={i:{(current['artifacts'][k]['path'],current['artifacts'][k]['sha256']) for k in next(p for p in current['profiles'] if p['id']==i and p['language']==language)['artifacts']} for i in ('fixed','full')}
                fresh={row for row in rows['fixed'] if row[1] not in oldfiles}
                assert fresh<=rows['full'],fresh-rows['full']
                print('new in Fixed',len(fresh),'files, all of them the files of Full')
            print('payload',expected_size-metadata,'bytes',len(expected)-1,'units plus catalogue and manifest')
            def paths(c):
                owner,=[p for p in c['profiles'] if p['id']==edition and p['language']==language]
                return {c['artifacts'][k]['path'] for k in owner['artifacts']}
            missing=paths(oldcat)-paths(current)
            assert all(not (target/rel).exists() for rel in missing),missing
            print('obsolete paths removed',len(missing),'· folders left empty by the update',sorted(empty()-before))
            edits=current.get('configEdits',[])
            wanted=original_settings.replace(b'bHideSheathed=1',b'bHideSheathed=0') if edits and edition=='full' else original_settings
            assert settings.read_bytes()==wanted
            receipt=json.loads((target/'.komp/installation.json').read_text('utf-8-sig'))
            if edits:
                assert receipt.get('appliedConfigEdits',[])==([edits[0]['id']] if edition=='full' else [])
                assert receipt['voice']==('SynthVoiceRu' if language=='ru' else 'original')
                print('settings and receipt match',edition,receipt['voice'])
        preserved=[p.read_text("utf8") for p in target.rglob("mine.txt")]
        print("preserved",sorted(preserved))
        assert sorted(preserved)==sorted([occupied.name,stale.name,same_version.name])
        assert (stale/'mine.txt').read_text('utf8')==stale.name
        assert (same_version/'mine.txt').read_text('utf8')==same_version.name
        for e in selected:
            path=target/manifest['root']/e['path']
            assert path.stat().st_size==e['size']
            with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==e['sha256']
        print('PASS',len(selected),'hashes, resumed at',Local.resumed,'served',Local.total,'including manifests')
