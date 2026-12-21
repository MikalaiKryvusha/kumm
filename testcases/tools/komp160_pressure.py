"""Exercise space refusal, late exhaustion and actual rollback on a bounded disposable VHDX."""
import contextlib
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import threading

tools=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('recovery',tools/'komp159_recovery.py')
recovery=importlib.util.module_from_spec(spec)
spec.loader.exec_module(recovery)
base=Path(sys.argv[1]).resolve()
token=sys.argv[2]
limit=192<<20

def checked():
    if (not re.fullmatch('[0-9a-f]{32}',token) or base.parent!=Path(base.anchor)
        or base.name!='fixture_'+token or (base/'volume-owner').read_text()!=token
        or shutil.disk_usage(base).total>limit):
        raise RuntimeError('Expected a new bounded test volume')

@contextlib.contextmanager
def pressure():
    checked()
    path=base/'reserved.bin'
    size=shutil.disk_usage(base).free-(6<<20)
    assert 0<size<limit
    with path.open('xb') as f:f.truncate(size)
    try:
        free=shutil.disk_usage(base).free
        assert 0<free<8<<20,free
        print('remaining', free)
        yield
    finally:
        path.unlink()

checked()
recovery.root=base
recovery.driver=base/'recover.exe'
compiler=recovery.build['find_csc']()
sp.run([compiler,'-nologo','-langversion:latest','-out:'+str(recovery.driver),tools/'komp159_recovery.cs'],check=True)
recovery.exercise('full',1,pressure=pressure)
print('PASS 24 MiB rollback with less than 8 MiB available, exact retry')

folder=base/'update'
folder.mkdir()
app=folder/'stand.exe'
sp.run([compiler,'-nologo','-langversion:latest','-target:winexe','-out:'+str(app),tools/'komp040_selfupdate.cs'],check=True)
original=app.read_bytes()
(folder/'fixture-only').touch()
(folder/'OblivionRemastered.exe').write_bytes(b'fixture')
(folder/'receipt.keep').write_bytes(b'unrelated')
payload=recovery.app.read_bytes()
version=recovery.build['version']()
requests=[]
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        requests.append(self.path)
        response=payload if self.path=='/file' else b'[]'
        self.send_response(200)
        self.send_header('Content-Length',str(len(response)))
        self.end_headers()
        try:
            if late and self.path=='/file':
                with pressure():
                    self.wfile.write(response)
                    self.wfile.flush()
                    finished.wait(8)
            else:self.wfile.write(response)
        except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):pass
        finally:
            if self.path=='/file':released.set()

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url='http://127.0.0.1:'+str(server.server_port)
    output=tools.parents[1]/'.work/komp042/_work'/('reply_'+token+'.txt')
    env=dict(os.environ,KOMP_FIXTURE_REPLY=str(output),KRINIK_LAUNCHER_STATE_DIR=str(folder/'state'),
        KRINIK_LAUNCHER_FEED=url+'/releases',KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_NOACTIVATE='1',
        KRINIK_LAUNCHER_SNAPSHOT=str(folder/'new.png')+';96')
    asset=dict(name=recovery.app.name,state='uploaded',size=len(payload),
               digest='sha256:'+hashlib.sha256(payload).hexdigest(),browser_download_url=url+'/file')
    (folder/'release.json').write_text(json.dumps([dict(tag_name='launcher-v'+version,assets=[asset])]),'utf8')
    def run():
        requests.clear()
        try:sp.run([app,recovery.app,'test'],env=env,cwd=folder,timeout=60,check=True)
        finally:finished.set()
        if requests:assert released.wait(10)
        assert (folder/'receipt.keep').read_bytes()==b'unrelated'
        message=output.read_text('utf8')
        output.unlink()
        return message
    try:
        for late in (False,True):
            finished=threading.Event()
            released=threading.Event()
            with contextlib.nullcontext() if late else pressure():
                message=run()
            print('late' if late else 'preflight',requests,message[:160])
            assert message!='ready' and app.read_bytes()==original
            assert requests==(['/file'] if late else [])
            assert not (folder/'stand.exe.new').exists()
        late=False
        assert run()=='ready' and app.read_bytes()==payload and (folder/'new.png').is_file()
        print('PASS launcher retry, original path and unrelated data')
    finally:server.shutdown()
