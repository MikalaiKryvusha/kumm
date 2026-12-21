"""Actual launcher process on a private desktop. Local feed, disposable game and receipt."""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ctypes as c
from ctypes import wintypes as wt
import json, hashlib, os, shutil, sys, tempfile, threading, time, uuid
import komp159_instance as win
from komp247 import library, shipping, original, live, data, sha
K=win.K
user=win.user
app=win.app
if '--baseline' in sys.argv:
    assert '--published' not in sys.argv
    import runpy
    import subprocess as sp
    folder=K/'.work/launcher_release050/base'
    folder.mkdir(exist_ok=True)
    b=runpy.run_path(str(win.src/'build.py'))
    app=folder/'Baseline.exe'
    files=sp.check_output(['git','-C',win.src.parent,'ls-tree','--name-only','48fff93:KrinikOblivionLauncher'],text=True).splitlines()
    inputs=[]
    for f in files:
        if not f.endswith('.cs'):continue
        (folder/f).write_bytes(sp.check_output(['git','-C',win.src.parent,'show','48fff93:KrinikOblivionLauncher/'+f]))
        inputs.append(folder/f)
    sp.run([b['find_csc'](),'-nologo','-target:winexe','-langversion:latest','-optimize+','-out:'+str(app),
            *['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],
            *['-resource:'+str(f)+',res.'+f.name for f in b['RES_DIR'].glob('*') if f.is_file()],*inputs],check=True)
original041=K/'.work/launcher041-release/public/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.4.1.exe'
sha041='9131a6643a72d42ade821f96e24c50ea01b86b828c8eee4567dc6a04aaf2b33d'
payload=app.read_bytes()
digest=hashlib.sha256(payload).hexdigest()
requests=[]
class Server(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        requests.append(self.path)
        if self.path=='/launcher':
            body=payload
        elif self.path=='/releases':
            asset=dict(state='uploaded',size=len(payload),digest='sha256:'+digest,
                       name='KrinikOblivionLauncher_'+offer+'.exe',browser_download_url=base+'/launcher')
            body=json.dumps([dict(tag_name='launcher-v'+offer,body='',assets=[asset])]).encode()
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body[:8192] if interrupt and self.path=='/launcher' else body)

def children(parent):
    found={}
    @win.callback
    def visit(h,_):
        hwnd=wt.HWND(h)
        if user.IsWindowVisible(hwnd):
            text=c.create_unicode_buffer(240)
            user.SendMessageTimeoutW(hwnd,13,len(text),text,2,300,None)
            if text.value: found[text.value]=hwnd
        return True
    user.EnumChildWindows(parent,visit,0)
    return found

def click(h):
    user.PostMessageW(h,0x201,1,0x00080008)
    user.PostMessageW(h,0x202,0,0x00080008)

def top():
    out={}
    @win.callback
    def visit(h,_):
        hw=wt.HWND(h)
        if user.IsWindowVisible(hw):
            pid=wt.DWORD()
            user.GetWindowThreadProcessId(hw,c.byref(pid))
            out[pid.value]=hw
        return True
    user.EnumDesktopWindows(win.desktop,visit,0)
    return out

def wait(predicate,condition,timeout=20):
    until=time.monotonic()+timeout
    while time.monotonic()<until:
        result=predicate()
        if result:return result
        time.sleep(.025)
    print('controls',[(pid,list(children(h))) for pid,h in top().items()],requests)
    print(log.read_text('utf-8-sig')[-1250:] if log.exists() else 'missing log')
    raise AssertionError(condition)

def close(pid):
    user.PostMessageW(top()[pid],16,0,0)
    wait(lambda:pid not in top(),'window still present')
    if pid in win.processes: assert win.kernel.WaitForSingleObject(win.processes[pid],5000)==0

def snapshot():
    return {p.relative_to(game):sha(p) for p in game.rglob('*') if p.is_file()}

def launch():
    log.unlink(missing_ok=True)
    start=time.perf_counter()
    pid=win.start(target)
    h=wait(lambda:win.windows().get(pid),'visible launcher')
    visible=time.perf_counter()
    def ready():
        if not log.is_file():return False
        lines=log.read_text('utf-8-sig')
        return 'лента: сборок' in lines and 'экран: installed' in lines
    wait(ready,'installed state')
    print('window and ready ms',round((visible-start)*1000),round((time.perf_counter()-start)*1000),list(children(h)),flush=True)
    return pid,h

with tempfile.TemporaryDirectory(dir=K/'.work/tmp') as temp, ThreadingHTTPServer(('127.0.0.1',0),Server) as server:
    base=f'http://127.0.0.1:{server.server_port}'
    threading.Thread(target=server.serve_forever,daemon=True).start()
    root=win.root=Path(temp)
    target=root/'Launcher.exe'
    log=root/'KrinikOblivionLauncher.log'
    state=root/'state'
    state.mkdir()
    (state/'language.txt').write_text('en')
    game=library(root)
    shutil.copyfile(original,game/shipping)
    (game/'.komp').mkdir()
    (game/data/'test.esp').write_bytes(b'fixture')
    (game/'preferences.ini').write_bytes(b'[settings]\nspeed=3')
    receipt=dict(profile='fixed',language='en',version='0.4.1',voice='original',files=[
        dict(path=(data/'test.esp').as_posix(),sha256=sha(game/data/'test.esp'))])
    (game/'.komp/installation.json').write_text(json.dumps(receipt))
    win.name='LauncherCheck'+uuid.uuid4().hex
    win.desktop=wt.HANDLE(user.CreateDesktopW(win.name,None,None,0,0x1ff,None))
    if not win.desktop:raise c.WinError(c.get_last_error())
    win.env=dict(os.environ,TEMP=temp,TMP=temp,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=str(state),
        KRINIK_LAUNCHER_SEARCH_ROOTS=str(state),KRINIK_LAUNCHER_STEAM=temp,KRINIK_LAUNCHER_FEED=base+'/releases')
    for key in ('KRINIK_LAUNCHER_FRAMES','KRINIK_LAUNCHER_SNAPSHOT'):win.env.pop(key,None)
    interrupt=False
    try:
        print('candidate',digest)
        target.write_bytes(payload)
        before=snapshot()
        for case,offer in [('cold','0.5.0'),('warm','0.5.0'),('older','0.4.1'),('changed','0.5.0')]:
            if case=='changed':
                shutil.copyfile(live/shipping,game/shipping)
                before=snapshot()
            print(case,flush=True)
            pid,hw=launch()
            assert 'Update launcher' not in children(hw)
            close(pid)
            assert sha(target)==digest and snapshot()==before and '/launcher' not in requests
        if '--published' in sys.argv:
            assert sha(original041)==sha041
            target.write_bytes(original041.read_bytes())
            offer='0.5.0'
            for case in ['decline','interrupted','accept']:
                requests.clear()
                interrupt=case=='interrupted'
                pid,hw=launch()
                button=wait(lambda:children(hw).get('Update launcher'),'offer missing')
                if case=='decline':
                    close(pid)
                    assert requests==['/releases'] and sha(target)==sha041
                else:
                    click(button)
                    wait(lambda:'/launcher' in requests,'no transfer')
                    if interrupt:
                        def dialog():
                            user.GetLastActivePopup.restype=wt.HWND
                            popup=user.GetLastActivePopup(hw)
                            return wt.HWND(popup) if popup and popup!=hw.value and user.IsWindowVisible(wt.HWND(popup)) else None
                        box=wait(dialog,'no failure dialog')
                        user.PostMessageW(box,16,0,0)
                        time.sleep(.3)
                        close(pid)
                        assert sha(target)==sha041
                    else:
                        wait(lambda:pid not in top() and requests.count('/releases')==2,'new launcher not ready',45)
                        successor=wait(lambda:next((p for p,h in top().items() if 'Play' in children(h)),None),'Play after restart')
                        assert sha(target)==digest and requests==['/releases','/launcher','/releases']
                        close(successor)
                assert snapshot()==before and (state/'language.txt').read_text().lower()=='en'
                print('PASS',case,requests)
    finally:
        for hw in top().values():user.PostMessageW(hw,16,0,0)
        for h in win.processes.values():
            if win.kernel.WaitForSingleObject(h,4000)==258:win.kernel.TerminateProcess(h,19)
            win.kernel.CloseHandle(h)
        user.CloseDesktop(win.desktop)
        server.shutdown()
