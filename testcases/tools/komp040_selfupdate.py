"""Exercise actual SelfUpdate.Run in disposable launcher processes. Loopback only."""
from pathlib import Path
import tempfile, os, time, subprocess as sp, hashlib, threading, json, runpy
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer

K=Path(__file__).resolve().parents[2]
src=K.parent/'OblivionRemastered/github/KrinikOblivionLauncher'
work=K/'.work/komp_research/launcher96'
candidate=os.environ.get('KOMP_TEST_TREE')
if candidate:
    # komp042 holds the public tree in a folder of its own, launcher052 is that tree itself.
    src=K/'.work'/candidate/'github/KrinikOblivionLauncher'
    if not src.is_dir():src=K/'.work'/candidate/'KrinikOblivionLauncher'
    work=K/'.work'/candidate/'_work/selfupdate'
work.mkdir(exist_ok=True,parents=True)
build=runpy.run_path(str(src/'build.py'))
version=build['version']() if candidate else '0.4.0'
name=f'KrinikOblivionLauncher_{version}.exe'
latest=(src/'bin'/name).read_bytes()
old=src/'bin'/name if candidate else src/'bin/KrinikOblivionLauncher_0.3.0.exe'
# The published launcher the players have, it has to update itself to this one.
PUBLISHED = {'0.5.1': ('.work/launcher_release050/published/KrinikOblivionLauncher_0.5.0.exe', 'e8a7801cdb6678c60011e0e167f99816baa52f0669f512ad28ef00e7494d04cb'),
             '0.5.2': ('.work/komp042/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.1.exe', 'a31d05129d64594be58eccf35d75e2848bf487171b687ecdd6cbdccc2fe1fee7')}
if candidate and version in PUBLISHED:
    old = K/PUBLISHED[version][0]
    assert hashlib.sha256(old.read_bytes()).hexdigest() == PUBLISHED[version][1]
# Only the disposable host can become the update target. Its private directory has no game data.
host=Path(__file__).with_suffix('.cs').read_text('utf8')

def digest(blob):return hashlib.sha256(blob).hexdigest()
class Local(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        blob=latest if self.path in ('/launcher','/cut') else inert if self.path=='/early-close' else b'[]'
        self.send_response(200)
        self.send_header('Content-Length',str(len(blob)))
        self.end_headers()
        self.wfile.write(blob[:8192] if self.path=='/cut' else blob)

with tempfile.TemporaryDirectory(dir=work,ignore_cleanup_errors=True) as tmp:
    root=Path(tmp)
    (root/'host.cs').write_text(host.replace("static class UpdateStand",f'[assembly: AssemblyTitle("Krinik Oblivion Launcher")] [assembly: AssemblyProduct("Krinik Oblivion Mod Pack")] [assembly: AssemblyInformationalVersion("{version}")] static class UpdateStand'),'utf8')
    sp.run([str(build['find_csc']()),'-nologo','-target:winexe','-out:'+str(root/'fixture.exe'),str(root/'host.cs')],check=True)
    inert=(root/'fixture.exe').read_bytes()
    with ThreadingHTTPServer(('127.0.0.1',0),Local) as http:
        url='http://127.0.0.1:'+str(http.server_port)
        t=threading.Thread(target=http.serve_forever,daemon=True)
        t.start()
        try:
            for test in ('digest','early-close','wrong-version','wrong-alias','modern','legacy') if candidate else ('digest','early-close','modern','legacy'):
                here=root/test
                here.mkdir()
                target=here/'test-launcher.exe'
                target.write_bytes(inert)
                (here/'fixture-only').touch()
                (here/'OblivionRemastered.exe').write_bytes(b'fixture')
                asset='KrinikOblivionLauncher.exe' if test in ('legacy','wrong-alias') else name
                offered='9.0.0' if test.startswith('wrong-') else version
                asset=asset.replace(version,offered)
                blob=inert if test=='early-close' else latest
                checksum='0'*64 if test=='digest' else digest(blob)
                link=url+('/early-close' if test=='early-close' else '/launcher')
                release=[dict(tag_name='launcher-v'+offered,assets=[dict(name=asset,state='uploaded',size=len(blob),digest='sha256:'+checksum,browser_download_url=link)])]
                (here/'release.json').write_text(json.dumps(release),'utf8')
                env=dict(os.environ,TEMP=str(here),TMP=str(here),KRINIK_LAUNCHER_FEED=url+'/releases',KRINIK_LAUNCHER_DRY='1',
                         KRINIK_LAUNCHER_STATE_DIR=str(here/'state'),KRINIK_LAUNCHER_NOACTIVATE='1',KRINIK_LAUNCHER_SNAPSHOT=str(here/'new.png')+';96')
                previous = test == 'legacy' or (candidate and version in PUBLISHED and test == 'modern')
                if previous and test == 'modern':
                    cut = json.dumps(release).replace('/launcher', '/cut')
                    (here/'release.json').write_text(cut,'utf8')
                    sp.run([target,old,'test'],check=True,cwd=here,env=env,timeout=60)
                    assert target.read_bytes() == inert and (here/'reply.txt').read_text('utf8') != 'ready'
                    assert not (here/'test-launcher.exe.new').exists() and not (here/'new.png').exists()
                    print('PASS interrupted transfer retained original')
                    (here/'release.json').write_text(json.dumps(release),'utf8')
                sp.run([target,old if previous else src/'bin'/name,'test'],check=True,cwd=here,env=env,timeout=60)
                reply=(here/'reply.txt').read_text('utf8')
                if test in ['digest','early-close','wrong-version','wrong-alias']:
                    if target.read_bytes()!=inert or (here/'test-launcher.exe.old').exists():
                        print((here/'KrinikOblivionLauncher.log').read_text('utf-8-sig')[-1400:])
                    if test.startswith('wrong-'): assert offered in reply,reply
                    assert reply!='ready' and target.read_bytes()==inert and not (here/'test-launcher.exe.old').exists(),reply
                    assert not (here/'new.png').exists()
                    if test=='digest': assert 'сумм' in reply or 'checksum' in reply
                    if test=='early-close':assert 'окно' in reply or 'window' in reply
                else:
                    assert reply=='ready' and target.read_bytes()==latest and (here/'new.png').exists(),reply
                print(test,reply[:130])
        finally:
            http.shutdown()
            t.join()
print("PASS")
