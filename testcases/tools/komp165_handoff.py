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
player=os.environ.get('KOMP_PLAYER_LAUNCHER')  # another published EXE that a player may have now, its digest is read from the file
published=Path(player) if player else K/'.work/launcher_release050/published/KrinikOblivionLauncher_0.5.0.exe'
published_sha=sha(published) if player else 'e8a7801cdb6678c60011e0e167f99816baa52f0669f512ad28ef00e7494d04cb'
payload=app.read_bytes()
digest=hashlib.sha256(payload).hexdigest()
requests=[]
asset_url = None
class Server(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_GET(self):
        requests.append(self.path)
        if self.path=='/launcher':
            body=payload
        elif self.path=='/releases':
            asset=dict(state='uploaded',size=len(payload),digest='sha256:'+digest,
                       name='KrinikOblivionLauncher_'+offer+'.exe',browser_download_url=asset_url or base+'/launcher')
            body=json.dumps([dict(tag_name='launcher-v'+offer,body='',assets=[asset])]).encode()
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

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

    try:
        print('candidate',digest)
        target.write_bytes(payload)
        before=snapshot()
        for case,offer in [('cold',win.version),('warm',win.version),('older','0.4.1'),('changed',win.version)]:
            if case=='changed':
                shutil.copyfile(live/shipping,game/shipping)
                before=snapshot()
            print(case,flush=True)
            pid,hw=launch()
            assert 'Update launcher' not in children(hw)
            close(pid)
            assert sha(target)==digest and snapshot()==before and '/launcher' not in requests
        if '--published' in sys.argv:
            assert sha(published)==published_sha
            # 0.5.0 refreshes the offer before transferring. Dry mode stops after that refresh. 0.4.x asks the feed once, its successor once more.
            asked=3 if tuple(map(int,published.stem.rsplit('_',1)[1].split('.')))>=(0,5,0) else 2
            # Without dry mode the launcher keeps to one window per Windows session. A launcher that runs anywhere, on another desktop too, makes
            # the new one leave at once with code 0, and the old one takes that for a failed update (23 December 2026, a leftover of this very test).
            held=win.kernel.OpenEventW(0x100000,False,'Local'+chr(92)+'KrinikOblivionLauncher.Window')
            if held:raise SystemExit('another launcher runs in this Windows session, close it first')
            assert target.parent == root and base.startswith('http://127.0.0.1:')
            win.env.pop('KRINIK_LAUNCHER_DRY')
            target.write_bytes(published.read_bytes())
            offer=win.version
            # Production delivery only accepts a GitHub asset at the exact public release path.
            asset_url = f'https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/launcher-v{offer}/KrinikOblivionLauncher_{offer}.exe'
            for case in ['decline','accept']:
                requests.clear()

                pid,hw=launch()
                button=wait(lambda:children(hw).get('Update launcher'),'offer missing')
                if case=='decline':
                    close(pid)
                    assert requests==['/releases'] and sha(target)==published_sha
                else:
                    click(button)
                    wait(lambda:pid not in top() and requests.count('/releases')==asked,'new launcher not ready',45)
                    successor=wait(lambda:next((p for p,h in top().items() if 'Play' in children(h)),None),'Play after restart')
                    assert sha(target)==digest and requests==['/releases']*asked
                    close(successor)
                assert snapshot()==before and (state/'language.txt').read_text().lower()=='en'
                print('PASS',case,requests)
    finally:
        # The successor of an update is no child of this script. It lives on our private desktop, so it is ours to end, or it stays unseen for good.
        # Do not cut this test short from outside, the leftover blocks every launcher of the session.
        for p in top():
            if p not in win.processes:
                h=win.kernel.OpenProcess(0x100001,False,p)
                if h:win.processes[p]=wt.HANDLE(h)
        for hw in top().values():user.PostMessageW(hw,16,0,0)
        for h in win.processes.values():
            if win.kernel.WaitForSingleObject(h,4000)==258:win.kernel.TerminateProcess(h,19)
            win.kernel.CloseHandle(h)
        user.CloseDesktop(win.desktop)
        server.shutdown()
