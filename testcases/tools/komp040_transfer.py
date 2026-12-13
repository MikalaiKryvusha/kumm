"""Local-only release simulation: pause one asset midway, then repeat against the same staging folder."""
import os,hashlib, json,subprocess as sp,threading, tempfile, shutil, runpy
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import unquote

K=Path(__file__).resolve().parents[2]
O=K.parent/'OblivionRemastered'
library=O/'github/KrinikOblivionLauncher'
launcher=library/'bin/KrinikOblivionLauncher_0.4.0.exe'
old=O/'releases/0.3.0/Krinik_Oblivion_Mod_Pack_0_3_0'
deliver=O/'_work/plan96/release_v0.4.0'
game=Path('D:/Games/Oblivion/Oblivion_Remastered')
w=K/'.work/komp_research/plan96'
b=runpy.run_path(str(library/'build.py'))
manifest=json.loads((deliver/'manifest.json').read_bytes())
files={a['asset']:a['sha256'] for a in manifest['groups']}
for entry in manifest['files']:
    if 'asset' in entry:files[entry['asset']]=entry['sha256']
    for part in entry.get('parts',[]):files[part['asset']]=part['sha256']
files['manifest.json']=hashlib.sha256((deliver/'manifest.json').read_bytes()).hexdigest()
assert set(files)=={f.name for f in deliver.iterdir()}

class Local(BaseHTTPRequestHandler):
    broken=None
    resumed=None
    total=0
    def log_message(self,*args):pass
    def do_GET(self):
        key=unquote(self.path[1:])
        if key not in files:return self.send_error(404)
        path=deliver/key
        n=path.stat().st_size
        r=self.headers.get('Range','')
        start=int(r[6:-1]) if r else 0
        self.send_response(206 if r else 200)
        self.send_header("Content-Length",str(n-start))
        if r:
            self.send_header("Content-Range",f"bytes {start}-{n-1}/{n}")
            if key==Local.broken:Local.resumed=start
        self.end_headers()
        with path.open('rb') as src:
            src.seek(start)
            if n>1000000 and Local.broken is None:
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
    shutil.copyfile(old/'catalog.json',old_copy/'catalog.json')
    oldcat=json.loads((old/'catalog.json').read_bytes())
    for name in {a['source'] for a in oldcat['artifacts'].values()}:
        assert Path(name).parts[0]=='payload' and '..' not in name
        os.link(old/name,old_copy/name)
    def copy(rel,orig=False):
        dst=target/rel
        assert dst.resolve().is_relative_to(target)
        dst.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile((game/'.komp/originals' if orig else game)/rel,dst)
    for name in ['OblivionRemastered.exe','OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe',*oldcat['requiredFiles']]:
        copy(name)
    for cat in [oldcat,json.loads((deliver.parent/manifest['root']/'catalog.json').read_bytes())]:
        profile,=[p for p in cat['profiles'] if p['id']=='fixed' and p['language']=='en']
        for k in profile['artifacts']:
            a=cat['artifacts'][k]
            if a['original']:copy(a['path'],True)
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
        (root/'release.json').write_text(json.dumps([dict(tag_name='v0.4.0',assets=entries)]),'utf8')
        t=threading.Thread(target=http.serve_forever,daemon=True)
        t.start()
        try:
            env=dict(os.environ,TMP=str(root),TEMP=str(root),KRINIK_LAUNCHER_STATE_DIR=str(root/'state'),KRINIK_LAUNCHER_DRY='1', KRINIK_LAUNCHER_FEED=url)
            exe=root/'trial.exe'
            sp.run([str(b['find_csc']()),'-nologo','-langversion:latest','-out:'+str(exe),str(Path(__file__).with_suffix('.cs'))],env=env,check=True)
            test=sp.run([exe,launcher,w],cwd=root,env=env,timeout=420)
        finally:
            http.shutdown()
            t.join()
            log=root/'KrinikOblivionLauncher.log'
            if log.is_file():shutil.copyfile(log,w/'transfer-log.txt')
        assert test.returncode==0 and Local.broken and Local.resumed and 0<Local.total<500000000,(test.returncode,Local.broken,Local.resumed,Local.total)
        preserved=[p.read_text("utf8") for p in target.rglob("mine.txt")]
        print("preserved",sorted(preserved))
        assert sorted(preserved)==sorted([occupied.name,stale.name,same_version.name])
        assert (stale/'mine.txt').read_text('utf8')==stale.name
        assert (same_version/'mine.txt').read_text('utf8')==same_version.name
        for e in manifest["files"]:
            path=target/manifest['root']/e['path']
            assert path.stat().st_size==e['size']
            with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==e['sha256']
        print('PASS',len(manifest['files']),'hashes, resumed at',Local.resumed,'served',Local.total,'including manifests')
