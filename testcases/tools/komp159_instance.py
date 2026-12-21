"""Exercise the actual launcher on a private Windows desktop with a local feed."""
import ctypes as c
from ctypes import wintypes as w
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

K = Path(__file__).resolve().parents[2]
src = K / ".work/komp042/github/KrinikOblivionLauncher"
version = runpy.run_path(str(src/"build.py"))["version"]()
app = src/"bin"/f"KrinikOblivionLauncher_{version}.exe"
user, kernel = c.WinDLL("user32", use_last_error=True), c.WinDLL("kernel32", use_last_error=True)
user.CreateDesktopW.restype = w.HANDLE
callback = c.WINFUNCTYPE(w.BOOL,w.HWND,w.LPARAM)
class Startup(c.Structure):
    _fields_ = [("cb",w.DWORD),("reserved",w.LPWSTR),("desktop",w.LPWSTR),("title",w.LPWSTR),
                ("fields",w.DWORD*8),("show",w.WORD),("size",w.WORD),("data",w.LPVOID),("handles",w.HANDLE*3)]
class Info(c.Structure):
    _fields_=[("process",w.HANDLE),("thread",w.HANDLE),("pid",w.DWORD),("tid",w.DWORD)]
def wait_for(predicate, label, timeout=16):
    end=time.monotonic()+timeout
    while time.monotonic()<end:
        result=predicate()
        if result:return result
        time.sleep(.08)
    raise AssertionError((label,live(),hits))
hits=[]
class Feed(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        hits.append(self.path)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'[]')
processes={}
def live():
    return [pid for pid,h in processes.items() if kernel.WaitForSingleObject(h,0)==258]
def windows():
    result={}
    @callback
    def visit(hwnd,_):
        pid=w.DWORD()
        user.GetWindowThreadProcessId(w.HWND(hwnd),c.byref(pid))
        if pid.value in processes and user.IsWindowVisible(w.HWND(hwnd)):
            result[pid.value]=w.HWND(hwnd)
        return True
    user.EnumDesktopWindows(desktop,visit,0)
    return result
def start(path,*args):
    startup=Startup()
    startup.cb=c.sizeof(startup)
    startup.desktop=name
    info=Info()
    block=c.create_unicode_buffer("\0".join(k+"="+v for k,v in sorted(env.items(),key=lambda x:x[0].upper()))+"\0")
    line=c.create_unicode_buffer(subprocess.list2cmdline([str(path),*args]))
    if not kernel.CreateProcessW(str(path),line,None,None,False,1024,block,str(root),c.byref(startup),c.byref(info)):
        raise c.WinError(c.get_last_error())
    kernel.CloseHandle(w.HANDLE(info.thread))
    processes[info.pid]=w.HANDLE(info.process)
    return info.pid

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=K/'.work/tmp') as tmp, ThreadingHTTPServer(('127.0.0.1',0),Feed) as server:
        root=Path(tmp)
        first,second=root/"Launcher.exe",root/"Renamed.exe"
        for p in (first,second):shutil.copyfile(app,p)
        name="Komp159"+uuid.uuid4().hex
        desktop=w.HANDLE(user.CreateDesktopW(name,None,None,0,0x1ff,None))
        if not desktop:raise c.WinError(c.get_last_error())
        env=dict(os.environ,TEMP=tmp,TMP=tmp,KRINIK_LAUNCHER_DRY="1",KRINIK_LAUNCHER_STATE_DIR=str(root/"state"),
                 KRINIK_LAUNCHER_SEARCH_ROOTS=tmp,KRINIK_LAUNCHER_STEAM=tmp,
                 KRINIK_LAUNCHER_FEED=f"http://127.0.0.1:{server.server_port}/releases")
        for key in ("KRINIK_LAUNCHER_SNAPSHOT","KRINIK_LAUNCHER_FRAMES"):env.pop(key,None)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            start(first)
            start(second)
            start(first)
            wait_for(lambda:len(live())==1 and len(windows())==1 and hits,"simultaneous launches")
            pid=live()[0]
            hwnd=windows()[pid]
            assert hits==['/releases'],hits
            print("PASS one process, one window, one feed query",pid)
            user.ShowWindowAsync(hwnd,6)
            wait_for(lambda:user.IsIconic(hwnd),"minimize")
            duplicate=start(second,"--after-update","123456")
            wait_for(lambda:duplicate not in live() and not user.IsIconic(hwnd),"restore existing")
            assert live()==[pid] and len(hits)==1
            print("PASS restore, duplicate argument ignored")
            user.PostMessageW(hwnd,16,0,0)
            wait_for(lambda:not live(),"normal close")
            fresh=start(first)
            wait_for(lambda:fresh in windows() and len(hits)==2,"new launch")
            kernel.TerminateProcess(processes[fresh],17)
            wait_for(lambda:not live(),"simulated process loss")
            recovered=start(second)
            wait_for(lambda:recovered in windows() and len(hits)==3,"recover after exit")
            print("PASS restart after normal close and forced process loss")
            user.PostMessageW(windows()[recovered],16,0,0)
            wait_for(lambda:not live(),"close recovered copy")
            log=root/"KrinikOblivionLauncher.log"
            marker=Path(str(first)+".starting")
            marker.write_text("2","ascii")
            shutil.copyfile(first,str(first)+".old")
            env['KRINIK_LAUNCHER_SNAPSHOT']=str(root/'startup.png')+';96'
            start(first,"--after-update","999999")
            wait_for(lambda:not live() and (root/"startup.png").exists(),"rollback child")
            assert "возвращаю прежний" in log.read_text('utf-8-sig'),"stale parent bypassed startup rollback"
            wait_for(lambda:not marker.exists(),"rollback marker cleanup")
            time.sleep(.5)
            print("PASS stale argument did not suppress recovery")
        finally:
            for pid in live():kernel.TerminateProcess(processes[pid],19)
            for h in processes.values():
                kernel.WaitForSingleObject(h,5000)
                kernel.CloseHandle(h)
            user.CloseDesktop(desktop)
            server.shutdown()
