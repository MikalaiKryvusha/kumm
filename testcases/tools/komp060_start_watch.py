"""Observe KOMP startup on a private Windows desktop. No foreground or input APIs.

komp060_start_watch.py observe OUT GAME  (create OUT/stop to finish)
komp060_start_watch.py report OUT       (time relative to Play)
The guard and game driver run separately. Only game-directory processes are logged.
"""
import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import json
import os
import struct
import sys
import threading
import time

from komp_hidden_still import Header, gdi, user
from PIL import Image

kernel = c.WinDLL("kernel32", use_last_error=True)
dwm = c.WinDLL("dwmapi")
nt = c.WinDLL("ntdll")
enum_cb = c.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)


def api(fn, result, *arguments):
    fn.restype, fn.argtypes = result, arguments
    return fn


query = api(nt.NtQuerySystemInformation, w.LONG, w.ULONG, c.c_void_p, w.ULONG, c.POINTER(w.ULONG))
open_proc = api(kernel.OpenProcess, w.HANDLE, w.DWORD, w.BOOL, w.DWORD)
image_name = api(kernel.QueryFullProcessImageNameW, w.BOOL, w.HANDLE, w.DWORD, w.LPWSTR, c.POINTER(w.DWORD))
exit_code = api(kernel.GetExitCodeProcess, w.BOOL, w.HANDLE, c.POINTER(w.DWORD))
close = api(kernel.CloseHandle, w.BOOL, w.HANDLE)
windows = api(user.EnumWindows, w.BOOL, enum_cb, w.LPARAM)
pid_of = api(user.GetWindowThreadProcessId, w.DWORD, w.HWND, c.POINTER(w.DWORD))
foreground = api(user.GetForegroundWindow, w.HWND)
owner = api(user.GetWindow, w.HWND, w.HWND, w.UINT)
cloaked = api(dwm.DwmGetWindowAttribute, w.LONG, w.HWND, w.DWORD, c.c_void_p, w.DWORD)
rectangle = api(user.GetWindowRect, w.BOOL, w.HWND, c.POINTER(w.RECT))
for fn in [user.IsWindowVisible, user.IsIconic, user.IsHungAppWindow]:
    api(fn, w.BOOL, w.HWND)
for fn in [user.GetClassNameW, user.GetWindowTextW]:
    api(fn, c.c_int, w.HWND, w.LPWSTR, c.c_int)


def process_path(pid):
    h = open_proc(0x1000, False, pid)
    if not h:
        return None, None
    size = w.DWORD(32768)
    name = c.create_unicode_buffer(size.value)
    if image_name(h, 0, name, c.byref(size)):
        return h, name.value
    close(h)
    return None, None


def processes(game):
    """Use the Windows x64 process snapshot for PID, parent, birth and initial thread."""
    if c.sizeof(c.c_void_p) != 8:
        raise RuntimeError("Requires 64-bit Windows")
    buf = c.create_string_buffer(8 << 20)
    length = w.ULONG()
    excluded, handles = set(), {}
    try:
        while True:
            while True:
                result = query(5, buf, len(buf), c.byref(length))
                if result == 0:
                    break
                if result & 0xFFFFFFFF != 0xC0000004:
                    raise OSError(result)
                buf = c.create_string_buffer(length.value + (1 << 20))
            offset = 0
            found = {}
            while True:
                jump, count = struct.unpack_from("<II", buf, offset)
                birth, pid, parent = struct.unpack_from("<Q40xQQ", buf, offset + 32)
                key = (pid, birth)
                if pid > 4 and key not in excluded:
                    if key not in handles:
                        h, path = process_path(pid)
                        if path and path.casefold().startswith(game):
                            handles[key] = h, path
                        elif path:
                            close(h)
                            excluded.add(key)
                        else:
                            excluded.add(key)
                    if key in handles:
                        h, path = handles[key]
                        row = dict(pid=pid, parent=parent, path=path, birth=birth)
                        # SYSTEM_PROCESS_INFORMATION.Threads starts at 256 on Windows x64.
                        if count and (jump or length.value-offset) >= 256+80*count:
                            main = min((struct.unpack_from("<Q24xQ12xII",buf,offset+256+80*i+16)
                                        for i in range(count)),key=lambda t:(t[0],t[1]))
                            row.update(tid=main[1], suspended=main[2] == 5 and main[3] in (5,12))
                        found[key] = row
                if not jump:
                    break
                offset += jump
            ended = []
            for key in handles.keys()-found.keys():
                h, path = handles.pop(key)
                code = w.DWORD()
                ended.append(dict(pid=key[0], path=path, exit=code.value if exit_code(h,c.byref(code)) else None))
                close(h)
            yield {r["pid"]:r for r in found.values()}, ended
    finally:
        for h, _ in handles.values():
            close(h)


def window_table(active):
    rows = {}
    @enum_cb
    def visit(hwnd, _):
        pid = w.DWORD()
        pid_of(hwnd, c.byref(pid))
        if pid.value not in active:
            return True
        title, cls = c.create_unicode_buffer(1024), c.create_unicode_buffer(256)
        user.GetClassNameW(hwnd, cls, len(cls))
        user.GetWindowTextW(hwnd, title, len(title))
        rect, flag = w.RECT(), w.DWORD()
        rectangle(hwnd, c.byref(rect))
        ok = cloaked(hwnd, 14, c.byref(flag), c.sizeof(flag)) == 0
        rows[hwnd] = dict(pid=pid.value, hwnd=hwnd, cls=cls.value, title=title.value,
                          visible=bool(user.IsWindowVisible(hwnd)), minimized=bool(user.IsIconic(hwnd)),
                          owner=owner(hwnd,4), rect=[rect.left,rect.top,rect.right,rect.bottom],
                          cloak=flag.value if ok else None, hung=bool(user.IsHungAppWindow(hwnd)))
        return True
    windows(visit, 0)
    return rows


def sample_frame(hwnd):
    """PrintWindow can wait for the renderer. Never block process/window sampling on it."""
    r = w.RECT()
    if not user.GetClientRect(hwnd,c.byref(r)) or min(r.right,r.bottom)<100:
        return None
    width, height = r.right, r.bottom
    dc = user.GetWindowDC(hwnd)
    mem = gdi.CreateCompatibleDC(dc)
    bitmap = gdi.CreateCompatibleBitmap(dc,width,height)
    old = gdi.SelectObject(mem,bitmap)
    try:
        started = time.time()
        ok = user.PrintWindow(hwnd,mem,3)
        finished = time.time()
        gdi.SelectObject(mem,old)
        if not ok:
            return None
        header = Header(40,width,-height,1,32)
        data = c.create_string_buffer(width*height*4)
        if gdi.GetDIBits(mem,bitmap,0,height,data,c.byref(header),0)!=height:
            return None
        # Sample only the client interior, ignoring borders and the alpha channel.
        xs = range(width//10,width*9//10,max(1,width//80))
        ys = range(height//10,height*9//10,max(1,height//45))
        values = memoryview(data).cast('B')
        share = sum(values[4*(y*width+x)+1]>12 for y in ys for x in xs)/(len(xs)*len(ys))
        return started, finished, share, width, height, data
    finally:
        gdi.SelectObject(mem,old)
        gdi.DeleteObject(bitmap)
        gdi.DeleteDC(mem)
        user.ReleaseDC(hwnd,dc)


def observe(out,game):
    if os.environ.get("KOMP_HIDDEN")!="1":
        raise RuntimeError("Run from komp_hidden.py")
    user.SetProcessDpiAwarenessContext(c.c_void_p(-4))
    stream = processes(str(game.resolve()).rstrip("\\").casefold()+"\\")
    previous, seen, gaps, readers = {}, {}, [], {}
    stop = threading.Event()
    lock = threading.Lock()
    with (out/"events.jsonl").open("x",encoding="utf8") as file:
        def log(kind, **row):
            with lock:
                file.write(json.dumps(dict(time=time.time(),kind=kind,foreground=foreground(),**row),ensure_ascii=False)+"\n")
                file.flush()

        def frames(hwnd,pid):
            last = None
            try:
                while not stop.is_set() and user.IsWindowVisible(hwnd):
                    actual = w.DWORD()
                    pid_of(hwnd,c.byref(actual))
                    if actual.value!=pid:
                        return
                    frame=sample_frame(hwnd)
                    if frame is not None:
                        begin,end,share,x,y,data=frame
                        label="picture" if share>.01 else "black"
                        if last!=label:
                            log(label,hwnd=hwnd,pid=pid,start=begin,end=end,share=share,width=x,height=y)
                            last=label
                            img=Image.frombytes("RGB",(x,y),data.raw,"raw","BGRX")
                            img.thumbnail((800,450))
                            img.save(out/f"{hwnd}-{label}.png")
                        if label=="picture":
                            return
                    stop.wait(.035)
            except Exception as error:
                log("error",message=str(error),hwnd=hwnd)
        last_time, fg = None,None
        deadline=time.monotonic()+540
        try:
            while not (out/"stop").exists() and time.monotonic()<deadline:
                start=time.monotonic()
                if last_time is not None:
                    gaps.append(start-last_time)
                last_time=start
                active,ended=next(stream)
                for row in ended:
                    log("exit",**row)
                for pid,row in active.items():
                    if previous.get(pid)!=row:
                        log("change" if pid in previous else "born",**row)
                current=window_table(active)
                for hwnd in seen.keys()-current.keys():
                    log("gone",**seen[hwnd])
                for hwnd,row in current.items():
                    if seen.get(hwnd)!=row:
                        log("window" if hwnd not in seen else "changed",**row)
                    l,t,r,b=row["rect"]
                    if (row["visible"] and not row["minimized"] and r-l>=200 and b-t>=120
                        and active[row["pid"]]["path"].lower().endswith("shipping.exe")
                        and hwnd not in readers):
                        readers[hwnd]=threading.Thread(target=frames,args=(hwnd,row["pid"]),daemon=True)
                        readers[hwnd].start()
                if foreground()!=fg:
                    fg=foreground()
                    log("foreground")
                previous,seen=active,current
                if not gaps:
                    (out/"ready").write_text("ok")
                time.sleep(max(0,.035-(time.monotonic()-start)))
        finally:
            stop.set()
            stream.close()
            for th in readers.values():
                th.join(1)
            log("stats",samples=len(gaps),maximum_ms=round(max(gaps,default=0)*1000,2),
                over100=sum(t>.1 for t in gaps))


def report(out):
    # The click probe writes DateTime.UtcNow.Ticks (year 1), not FILETIME (1601).
    zero=(int((out/"click.txt").read_text().strip())-621355968000000000)/1e7
    for line in (out/"events.jsonl").read_text("utf8").splitlines():
        r=json.loads(line)
        print(f"{r.pop('time')-zero:8.3f}",r.pop('kind'),r)


if __name__=="__main__":
    action,folder,*args=sys.argv[1:]
    if action=='observe':
        observe(Path(folder),Path(args[0]))
    elif action=='report':
        report(Path(folder))
    else:
        raise SystemExit(__doc__)

