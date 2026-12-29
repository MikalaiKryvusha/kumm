"""Two real launcher builds, disposable data, loopback-only feed and two native test windows. No installed game."""
import argparse
import ast
import ctypes as c
from ctypes import wintypes as w
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess as sp
import sys
import tempfile
import threading
import time
from types import SimpleNamespace
import uuid


# Place beside komp_hidden.py and komp042_window.py in KUMM/testcases/tools.
# Pass the parent of KrinikOblivionLauncher in --tree or KOMP_LAUNCHER_TREE.
# No launcher build, real pack, installation, game data or game instance needed.
KUMM = next(p for p in Path(__file__).resolve().parents if (p / "testcases/tools/komp_hidden.py").is_file())
TOOLS = KUMM / "testcases/tools"
CSC = Path(os.environ["SystemRoot"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
user = c.WinDLL("user32", use_last_error=True)
kernel = c.WinDLL("kernel32", use_last_error=True)
visitor = c.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)
user.GetThreadDesktop.argtypes = [w.DWORD]
user.GetThreadDesktop.restype = w.HANDLE
user.GetUserObjectInformationW.argtypes = [w.HANDLE, c.c_int, c.c_void_p, w.DWORD, c.POINTER(w.DWORD)]
user.EnumDesktopWindows.argtypes = [w.HANDLE, visitor, w.LPARAM]
user.GetWindowThreadProcessId.argtypes = [w.HWND, c.POINTER(w.DWORD)]
user.IsWindowVisible.argtypes = [w.HWND]
user.GetWindowTextW.argtypes = [w.HWND, w.LPWSTR, c.c_int]
user.GetClassNameW.argtypes = [w.HWND, w.LPWSTR, c.c_int]
user.PostMessageW.argtypes = [w.HWND, w.UINT, w.WPARAM, w.LPARAM]


def need(value, reason):
    if not value:
        raise RuntimeError(reason)


def desktop():
    desk = user.GetThreadDesktop(kernel.GetCurrentThreadId())
    buf, size = c.create_unicode_buffer(256), w.DWORD()
    need(user.GetUserObjectInformationW(desk, 2, buf, c.sizeof(buf), c.byref(size)), "desktop name")
    need(buf.value.startswith("Komp") and os.environ.get("KOMP_HIDDEN") == "1", "hidden desktop required")
    return desk, buf.value


def pid_of(handle):
    owner = w.DWORD()
    user.GetWindowThreadProcessId(handle, c.byref(owner))
    return owner.value


def windows(desk, processes):
    """Same PID/window test as komp159_instance.windows, plus exact title and uniqueness."""
    found = {}
    @visitor
    def visit(hwnd, unused):
        pid = pid_of(hwnd)
        if pid in processes and user.IsWindowVisible(hwnd):
            title = c.create_unicode_buffer(128)
            user.GetWindowTextW(hwnd, title, len(title))
            cls = c.create_unicode_buffer(128)
            user.GetClassNameW(hwnd, cls, len(cls))
            if title.value == "KUMM fixture " + str(pid) and cls.value == "UnrealWindow":
                found.setdefault(pid, []).append(hwnd)
        return True
    c.set_last_error(0)
    if not user.EnumDesktopWindows(desk, visit, 0):
        error = c.get_last_error()
        # A newly created private desktop may still be empty while the child starts.
        if error:
            raise c.WinError(error)
    return {pid: values[0] for pid, values in found.items() if len(values) == 1}


WINDOW = '// Stand-in for launcher tests. No game files, input, start helpers or network access.\nusing System;\nusing System.Diagnostics;\nusing System.Runtime.InteropServices;\nusing System.Text;\nusing System.Windows.Forms;\n\nstatic class KummWindow38\n{\n    // Same native window class as the visible phase of komp060_start.SCENE.\n    delegate IntPtr Proc(IntPtr window, uint message, IntPtr a, IntPtr b);\n    [StructLayout(LayoutKind.Sequential, CharSet=CharSet.Unicode)]\n    struct WC\n    {\n        public uint style;\n        public Proc proc;\n        public int extraClass, extraWindow;\n        public IntPtr instance, icon, cursor, brush;\n        public string menu, name;\n    }\n    static readonly Proc Keep = Dispatch;\n    [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern ushort RegisterClassW(ref WC wc);\n    [DllImport("user32.dll", CharSet=CharSet.Unicode)]\n    static extern IntPtr CreateWindowExW(uint ex, string cls, string title, uint style, int x, int y,\n                                        int width, int height, IntPtr parent, IntPtr menu, IntPtr instance, IntPtr data);\n    [DllImport("user32.dll", CharSet=CharSet.Unicode)]\n    static extern IntPtr DefWindowProcW(IntPtr w, uint m, IntPtr a, IntPtr b);\n    [DllImport("user32.dll")] static extern void PostQuitMessage(int status);\n    [DllImport("user32.dll")] static extern bool DestroyWindow(IntPtr w);\n    static IntPtr Dispatch(IntPtr w, uint m, IntPtr a, IntPtr b)\n    {\n        if (m == 2) PostQuitMessage(0);\n        return DefWindowProcW(w, m, a, b);\n    }\n    [DllImport("kernel32.dll")] static extern uint GetCurrentThreadId();\n    [DllImport("user32.dll")] static extern IntPtr GetThreadDesktop(uint thread);\n    [DllImport("user32.dll", CharSet=CharSet.Unicode)]\n    static extern bool GetUserObjectInformation(IntPtr handle, int index, StringBuilder value, uint length, out uint size);\n\n    [STAThread]\n    static int Main()\n    {\n        var name = new StringBuilder(256);\n        uint size;\n        if (!GetUserObjectInformation(GetThreadDesktop(GetCurrentThreadId()), 2, name, 512, out size)\n            || !name.ToString().StartsWith("Komp", StringComparison.OrdinalIgnoreCase))\n            return 31;\n        int delay;\n        if (int.TryParse(Environment.GetEnvironmentVariable("KUMM_WINDOW38_DELAY"), out delay)\n            && delay > 0 && delay <= 30000) System.Threading.Thread.Sleep(delay);\n        var wc = new WC { proc = Keep, name = "UnrealWindow", brush = new IntPtr(6) };\n        if (RegisterClassW(ref wc) == 0) return 33;\n        var title = "KUMM fixture " + Process.GetCurrentProcess().Id;\n        var handle = CreateWindowExW(0, wc.name, title, 0x10CF0000, 20, 20, 560, 320,\n                                     IntPtr.Zero, IntPtr.Zero, IntPtr.Zero, IntPtr.Zero);\n        if (handle == IntPtr.Zero) return 34;\n        using (var timer = new Timer())\n        {\n            timer.Interval = 120000;\n            timer.Tick += delegate { Environment.ExitCode = 32; DestroyWindow(handle); };\n            timer.Start();\n            Application.Run();\n            return Environment.ExitCode;\n        }\n    }\n}\n'
BOOT = '// Bootstrap for a throwaway launcher fixture. The child name is fixed, checked and never supplied externally.\nusing System;\nusing System.IO;\nusing System.Diagnostics;\nusing System.Security.Cryptography;\n\nstatic class Boot38\n{\n    static int Main()\n    {\n        var root = AppDomain.CurrentDomain.BaseDirectory;\n        string run = Environment.GetEnvironmentVariable("KUMM_TEST38");\n        if (String.IsNullOrEmpty(run) || !File.Exists(Path.Combine(root,"fixture38.txt")) ||\n            File.ReadAllText(Path.Combine(root,"fixture38.txt")) != run) return 101;\n        var path = Path.Combine(root, @"OblivionRemastered\\Binaries\\Win64\\OblivionRemastered-Win64-Shipping.exe");\n        using (var sha = SHA256.Create())\n        {\n            string digest = BitConverter.ToString(sha.ComputeHash(File.ReadAllBytes(path))).Replace("-","").ToLowerInvariant();\n            if (digest != Environment.GetEnvironmentVariable("KUMM_CHILD38")) return 102;\n        }\n        using (var child = Process.Start(new ProcessStartInfo(path){UseShellExecute=false,WorkingDirectory=root}))\n            File.WriteAllText(Path.Combine(Path.GetTempPath(), "fixture.pid"), child.Id.ToString());\n        return 0;\n    }\n}\n'

SHIP = "OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
RUNNING = "Oblivion Remastered is already running. Close the game before starting it again."
FAILED = "Could not start the game. " + RUNNING
kernel.OpenProcess.argtypes = [w.DWORD, w.BOOL, w.DWORD]
kernel.OpenProcess.restype = w.HANDLE
kernel.CloseHandle.argtypes = [w.HANDLE]
kernel.OpenEventW.argtypes = [w.DWORD,w.BOOL,w.LPCWSTR]
kernel.OpenEventW.restype = w.HANDLE
kernel.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
kernel.QueryFullProcessImageNameW.argtypes = [w.HANDLE, w.DWORD, w.LPWSTR, c.POINTER(w.DWORD)]
kernel.TerminateProcess.argtypes = [w.HANDLE, w.UINT]
user.EnumChildWindows.argtypes = [w.HWND, visitor, w.LPARAM]
user.SendMessageTimeoutW.argtypes = [w.HWND, w.UINT, w.WPARAM, c.c_void_p, w.UINT, w.UINT, c.c_void_p]
user.IsWindowEnabled.argtypes = [w.HWND]


def fixture_controls():
    # Reuse the launcher stand's actual button calls without importing its pack setup.
    source = ast.parse((TOOLS / "komp042_window.py").read_text("utf-8-sig"))
    helpers = [n for n in source.body if isinstance(n, ast.FunctionDef) and n.name in ("controls","click")]
    need(len(helpers) == 2, "review changed launcher controls")
    env = dict(c=c, wt=w, win=SimpleNamespace(user=user, callback=visitor))
    exec(compile(ast.Module(body=helpers,type_ignores=[]), "<launcher controls>", "exec"), env)
    return env["controls"], env["click"]


controls, click = fixture_controls()


class Feed(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length","2")
        self.end_headers()
        self.wfile.write(b"[]")


def wait(probe, reason, seconds=15):
    end = time.monotonic()+seconds
    while time.monotonic()<end:
        result = probe()
        if result:
            return result
        time.sleep(.08)
    raise RuntimeError(reason)


class Child:
    def __init__(self, path, pid):
        self.pid = pid
        self.handle = kernel.OpenProcess(0x101001, False, pid)
        need(self.handle, "new process handle")
        size = w.DWORD(1024)
        buf = c.create_unicode_buffer(1024)
        if not (kernel.QueryFullProcessImageNameW(self.handle,0,buf,c.byref(size)) and
                Path(buf.value).resolve() == path.resolve()):
            kernel.CloseHandle(self.handle)
            raise RuntimeError("foreign process image")
    def alive(self):
        return kernel.WaitForSingleObject(self.handle, 0) == 258
    def close(self, desk):
        if self.alive():
            hwnd = windows(desk,{self.pid}).get(self.pid)
            if hwnd and pid_of(hwnd)==self.pid:
                user.PostMessageW(hwnd,16,0,0)
                kernel.WaitForSingleObject(self.handle, 2500)
            if self.alive():
                kernel.TerminateProcess(self.handle, 38)
                kernel.WaitForSingleObject(self.handle, 3000)
        need(not self.alive(), "stub survived cleanup")
        kernel.CloseHandle(self.handle)


def setup(root):
    fake = root / "replica"
    (fake / SHIP).parent.mkdir(parents=True)
    (fake / "OblivionRemastered/Content/Dev/ObvData/Data").mkdir(parents=True)
    compile_program(root, WINDOW, fake / SHIP)
    child_sha = hashlib.sha256((fake / SHIP).read_bytes()).hexdigest()
    compile_program(root, BOOT, fake / "OblivionRemastered.exe")
    marker = uuid.uuid4().hex
    (fake/"fixture38.txt").write_text(marker,encoding="ascii")
    payload = b"fixture only"
    (fake/"OblivionRemastered/fixture.txt").write_bytes(payload)
    receipt = dict(profile="full",language="en",voice="original",version="0.6.0",
                   targetGame="1.512.105.0",recipeId=hashlib.sha256(marker.encode()).hexdigest(),
                   files=[dict(path="OblivionRemastered/fixture.txt",sha256=hashlib.sha256(payload).hexdigest(),
                               original=None)])
    (fake/".komp").mkdir()
    for name in ("installation.json", "installation.copy.json"):
        (fake/".komp"/name).write_text(json.dumps(receipt),encoding="utf8")
    return fake, marker, child_sha


def inspect(desk, pid):
    found, windows = {}, []
    @visitor
    def visit(hwnd, unused):
        if pid_of(hwnd) == pid and user.IsWindowVisible(hwnd):
            windows.append(hwnd)
            found.update({key.strip().replace("&", "").casefold():value for key,value in controls(w.HWND(hwnd)).items()})
        return True
    user.EnumDesktopWindows(desk,visit,0)
    return found, windows


def launcher_free():
    # LauncherInstance.Enter is session-wide in interactive mode, even on a separate desktop.
    handle = kernel.OpenEventW(0x100000, False, r"Local\KrinikOblivionLauncher.Window")
    if handle:
        kernel.CloseHandle(handle)
        return False
    need(c.get_last_error()==2,"cannot verify launcher availability")
    return True


def operate(root, url):
    desk, name = desktop()
    fake, marker, child_sha = setup(root)
    children = {}
    print("isolated desktop", name, "synthetic shipping", SHIP, flush=True)
    def visible():
        return windows(desk,children)
    def act(label, app, stand, action):
        wait(launcher_free, "another launcher owns the session", seconds=3)
        prior = visible()
        private = root / label
        state = private / "state"
        state.mkdir(parents=True)
        for file, value in (("language.txt","en"),("game.txt",str(fake))):
            (state/file).write_text(value,encoding="utf8")
        exe = private / app.name
        shutil.copyfile(app,exe)
        env = {k:v for k,v in os.environ.items() if not k.startswith("KRINIK_LAUNCHER_")}
        env.update(KRINIK_LAUNCHER_STATE_DIR=str(state),KRINIK_LAUNCHER_SEARCH_ROOTS=str(fake),
                   KRINIK_LAUNCHER_STEAM=str(state),KRINIK_LAUNCHER_FEED=url,
                   KOMP_STAND_ID=stand, KUMM_TEST38=marker, KUMM_CHILD38=child_sha, TEMP=str(private),
                   TMP=str(private), KUMM_WINDOW38_DELAY="16000" if action=="cancel" else "750")
        process = sp.Popen([str(exe)],cwd=private,env=env,creationflags=sp.CREATE_NO_WINDOW)
        event = private / "fixture.pid"
        def captions():
            return inspect(desk,process.pid)[0]
        def pid():
            value = event.read_text("ascii") if event.exists() else ""
            return int(value) if value.isdecimal() else None
        def register():
            number = pid()
            if number is not None and number not in children:
                children[number] = Child(fake/SHIP, number)
            return number
        try:
            def play():
                need(process.poll() is None, "launcher exited before Play, check other running tests")
                return captions().get("play")
            button = wait(play, "no Play on " + label)
            click(button)
            if action=="deny":
                expected = FAILED if app == DEBUG else RUNNING
                wait(lambda: expected.casefold() in captions(), "no exact running refusal")
                need(not event.exists() and visible()==prior, "unexpected new process or peer loss")
                print(label,"PASS visible refusal",expected,"unchanged",prior,flush=True)
                return
            number = wait(register, "no synthetic child")
            child = children[number]
            need(number not in prior and child.alive(), "reused game pid")
            if action=="cancel":
                time.sleep(1.3)
                need(process.poll() is None and visible()==prior, "A falsely completed B")
                click(wait(lambda: captions().get("cancel"), "no Cancel"))
                wait(lambda: not child.alive() and captions().get("play"), "B not cancelled")
                need(visible()==prior, "lost A or unexpected child on cancel")
                print(label,"PASS cancelled only",number,"A unchanged",prior,flush=True)
            else:
                wait(lambda: number in visible() and process.poll()==0, "window or launcher exit missing")
                need(visible()==prior | {number:visible()[number]}, "lost peer")
                print(label,"PASS launcher exit 0, visible UnrealWindow",visible(),flush=True)
        except Exception:
            log = private / "KrinikOblivionLauncher.log"
            print(label, "process", process.poll(), "captions", list(captions())[:15],
                  "log", log.read_text("utf-8-sig",errors="replace")[-950:] if log.exists() else "-", flush=True)
            raise
        finally:
            if process.poll() is None:
                for hwnd in inspect(desk,process.pid)[1]:
                    user.PostMessageW(hwnd,16,0,0)
                try:
                    process.wait(timeout=2)
                except sp.TimeoutExpired:
                    process.terminate()
                    process.wait(timeout=4)
            register()
    try:
        act("normal_A", NORMAL, "A", "show")
        act("normal_B", NORMAL, "B", "deny")
        act("debug_B_cancel", DEBUG, "B", "cancel")
        act("debug_B", DEBUG, "B", "show")
        act("debug_third", DEBUG, "B", "deny")
        need(len(visible()) == 2 and sum(x.alive() for x in children.values())==2, "final window count")
    finally:
        for child in reversed(list(children.values())):
            child.close(desk)
    need(not visible(),"fixture leak")
    print("PASS both closed by owned handles", flush=True)



def compile_program(root, source, target):
    code = root / (target.stem + ".cs")
    code.write_text(source, encoding="utf-8-sig")
    sp.run([str(CSC), "/nologo", "/target:winexe", "/platform:x64",
            "/r:System.Windows.Forms.dll", "/r:System.Drawing.dll", "/out:"+str(target), str(code)],
           cwd=root, env=dict(os.environ,TEMP=str(root),TMP=str(root)),creationflags=sp.CREATE_NO_WINDOW,
           check=True,timeout=20)


def main():
    global NORMAL, DEBUG
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree", type=Path, default=os.environ.get("KOMP_LAUNCHER_TREE"))
    parser.add_argument("--work", type=Path, required=True, help="existing private folder under KUMM/.work")
    parser.add_argument("--version", default="0.6.0")
    parser.add_argument("--inside", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--check-only", action="store_true", help="compile and validate throwaway fixtures only")
    args = parser.parse_args()
    work = args.work.resolve(strict=True)
    need(work.is_relative_to(KUMM / ".work") and work != KUMM / ".work", "private work folder required")
    if args.check_only:
        with tempfile.TemporaryDirectory(dir=work) as folder:
            fake, marker, sha = setup(Path(folder))
            need((fake / "fixture38.txt").read_text() == marker, "bootstrap marker")
            need(hashlib.sha256((fake / SHIP).read_bytes()).hexdigest() == sha, "stub content")
            need((fake / "OblivionRemastered.exe").is_file(), "bootstrap missing")
            need((fake / ".komp/installation.json").read_bytes() ==
                 (fake / ".komp/installation.copy.json").read_bytes(), "fixture receipt pair")
        print("PASS private fixture compilation and receipt copies. No windows started.")
        return
    need(args.tree is not None, "pass --tree or set KOMP_LAUNCHER_TREE")
    bins = args.tree.resolve(strict=True) / "KrinikOblivionLauncher/bin"
    need(len(args.version.split(".")) == 3 and all(s.isdigit() for s in args.version.split(".")), "version")
    stem = "KrinikOblivionLauncher_" + args.version
    NORMAL, DEBUG = bins / (stem + ".exe"), bins / (stem + "_debug.exe")
    need(NORMAL.is_file() and DEBUG.is_file(), "both launcher builds required")
    need(launcher_free(), "another launcher owns this Windows session")
    if args.inside:
        desktop()
        with tempfile.TemporaryDirectory(dir=work) as tmp, ThreadingHTTPServer(("127.0.0.1",0),Feed) as feed:
            thread = threading.Thread(target=feed.serve_forever,daemon=True)
            thread.start()
            try:
                operate(Path(tmp), "http://127.0.0.1:" + str(feed.server_port) + "/releases")
            finally:
                feed.shutdown()
        return
    command = [sys.executable,"-B","-I","-X","utf8",str(Path(__file__).resolve()),"--inside",
               "--tree",str(args.tree.resolve()),"--work",str(work),"--version",args.version]
    log = work / ("debug_pair_" + uuid.uuid4().hex[:8] + ".log")
    status = runpy.run_path(str(TOOLS / "komp_hidden.py"))["run"](log,command)
    print(log.name, log.read_text("utf8",errors="replace"),flush=True)
    need(status==0,"launcher fixture failed")


if __name__=="__main__":
    main()
