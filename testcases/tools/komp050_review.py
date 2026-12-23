"""Run launcher review cases in a fresh directory, without a live game."""
import os, runpy, subprocess, tempfile
from pathlib import Path

tools=Path(__file__).resolve().parent
k=tools.parents[1]
from komp_launcher_tree import SRC as src
b=runpy.run_path(str(src/'build.py'))
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    exe=Path(tmp)/'Review050.exe'
    env=dict(os.environ,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=tmp,TEMP=tmp,TMP=tmp)
    subprocess.run([b['find_csc'](),'-nologo','-langversion:latest','-main:Review050','-out:'+str(exe),
        *['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],*b['SOURCES'],
        tools/'komp040_launcher.cs',tools/'komp050_review.cs'],check=True,cwd=tmp)
    if not os.getenv('KOMP_INPUT_ONLY'): subprocess.run([exe,tmp],env=env,cwd=tmp,timeout=90,check=True)
    if os.getenv('KOMP_CORE_ONLY'): raise SystemExit(0)
    env.update(KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/',KRINIK_LAUNCHER_NOACTIVATE='1',
               KRINIK_LAUNCHER_STEAM=tmp,KRINIK_LAUNCHER_SEARCH_ROOTS=tmp,
               KRINIK_LAUNCHER_SNAPSHOT=str(Path(tmp)/'hidden.png')+';96')
    cases=('LauncherChecks','RepairWindow','InputChecks','FeedWindow')
    if os.getenv('KOMP_FEED_ONLY'): cases=('FeedWindow',)
    if os.getenv('KOMP_WINDOW_ONLY'): cases=('RepairWindow',)
    if os.getenv('KOMP_INPUT_ONLY'): cases=('InputChecks',)
    for main in cases:
        subprocess.run([b['find_csc'](),'-nologo','-langversion:latest','-define:CURRENT,UI',
            '-main:PrivateDesktop','-out:'+str(exe),*['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],
            *['-resource:'+str(f)+',res.'+f.name for f in b['RES_DIR'].glob('*') if f.is_file()],
            *b['SOURCES'],tools/'komp040_launcher.cs',tools/'komp050_review.cs'],check=True,cwd=tmp)
        if main!='LauncherChecks' and not os.getenv('KOMP_REPRO_CLOSE'):
            env.pop('KRINIK_LAUNCHER_SNAPSHOT',None)
        if main=='FeedWindow':
            import hashlib, json, threading
            from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
            requests=[]
            class Feed(BaseHTTPRequestHandler):
                def log_message(self,*args):pass
                def do_GET(self):
                    requests.append(self.path)
                    n=len(requests)
                    fp=hashlib.sha256(b'stand' if n==1 else b'stand changed').hexdigest()
                    v='0.5.0' if n<=2 else b['version']().rsplit('.',1)[0]+'.99' # newer than the build
                    asset=dict(state='uploaded',size=100,digest='sha256:'+fp,name='Krinik_Oblivion_Mod_Pack_0_4_1.zip.001',browser_download_url=address+'/part.001')
                    file=dict(asset,name='KrinikOblivionLauncher_'+v+'.exe',browser_download_url=address+'/launcher.exe')
                    body=[dict(tag_name='v0.4.1',body='krinik-game: 1.512.105.0 sha256:'+fp,assets=[asset]),
                          dict(tag_name='launcher-v'+v,assets=[] if n==4 else [file])]
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(json.dumps(body).encode())
            with ThreadingHTTPServer(('127.0.0.1',0),Feed) as http:
                address='http://127.0.0.1:'+str(http.server_port)
                threading.Thread(target=http.serve_forever,daemon=True).start()
                try:
                    subprocess.run([exe,tmp,main],env=dict(env,KRINIK_LAUNCHER_FEED=address+'/releases'),cwd=tmp,timeout=45,check=True)
                    assert requests==['/releases']*5,requests
                finally:http.shutdown()
            continue
        try:
            subprocess.run([exe,tmp,main],env=env,cwd=tmp,timeout=60,check=True)
            if main=='RepairWindow':
                log=(Path(tmp)/'KrinikOblivionLauncher.log').read_text('utf-8-sig')
                rows=[line for line in log.splitlines() if 'Update lock' in line]
                print(*rows,sep='\n')
                assert len(rows)==6 and not any('failed' in line for line in rows)
        except subprocess.SubprocessError:
            log=Path(tmp)/'KrinikOblivionLauncher.log'
            if log.exists(): print(log.read_text('utf-8-sig')[-3000:])
            raise
