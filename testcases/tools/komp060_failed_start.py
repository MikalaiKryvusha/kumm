"""Launcher 0.6.0, KUMM bug 304: a start that ended in the box of the OBSE loader does not lock the next one.

  komp_hidden.py <log> <python> -B -X utf8 komp060_failed_start.py <folder of the launcher sources>     on the hidden desktop, message boxes come up

The built EXE is loaded and its Komp.CloseFailedStart is called. Loader and game are stand-ins of ours in a folder of their own, the last case takes a
copy of the real obse64_loader.exe, which finds no game beside it and shows its real box. The installed game is only read. [NOT-TESTED]
"""
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import time

K = Path(__file__).resolve().parents[2]
from komp052_shared import APP, BUILD  # noqa: E402

REAL = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/obse64_loader.exe")
BIN = "OblivionRemastered/Binaries/Win64/"
FAKE = r"""using System;using System.Diagnostics;using System.IO;using System.Runtime.InteropServices;using System.Threading;
static class P{[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern int MessageBox(IntPtr w,string t,string c,uint k);
static int Main(string[] a){if(a.Length==0){Thread.Sleep(60000);return 0;}
var g=a[1]=="game"?Process.Start(new ProcessStartInfo(Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"OblivionRemastered-Win64-Shipping.exe")){UseShellExecute=false}):null;
if(a[0]=="-")Thread.Sleep(60000);else MessageBox(IntPtr.Zero,"Couldn't inject DLL.",a[0],0x30);
if(g!=null)g.Kill();return 1;}}"""
HOST = r"""using System;using System.Reflection;static class H{static void Main(string[] a){var t=Assembly.LoadFrom(a[0]).GetType("Komp",true);
var f=BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic;var w=System.Diagnostics.Stopwatch.StartNew();
if(a[2]=="close")t.GetMethod("CloseFailedStart",f).Invoke(null,new object[]{a[1]});
Console.Write(w.ElapsedMilliseconds+" "+t.GetMethod("GameRunningFrom",f).Invoke(null,new object[]{a[1]}));}}"""


def main():
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp", ignore_cleanup_errors=True) as d:
        d = Path(d)
        for name, text, kind in (("fake", FAKE, "winexe"), ("host", HOST, "exe")):
            (d / (name + ".cs")).write_text(text, "utf8")
            sp.run([BUILD["find_csc"](), "-nologo", "-langversion:latest", "-target:" + kind, "-out:" + str(d / (name + ".exe")), str(d / (name + ".cs"))], check=True)
        env, bad = dict(os.environ, KRINIK_LAUNCHER_STATE_DIR=str(d / "state")), 0

        def case(name, title, behind="", action="close", real=False, elsewhere=False, kill_game=False, want=(False, False)):
            """want: (is the loader still there, does the launcher see a running game)"""
            nonlocal bad
            root = d / name
            here = (d / "other" if elsewhere else root) / BIN
            for folder in {here, root / BIN}:
                folder.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REAL if real else d / "fake.exe", here / "obse64_loader.exe")
            if not real:
                shutil.copyfile(d / "fake.exe", here / "OblivionRemastered-Win64-Shipping.exe")
            p = sp.Popen([here / "obse64_loader.exe", *([] if real else [title, behind])], cwd=here, env=env)
            time.sleep(4 if real else 2)
            if kill_game:
                sp.run(["powershell", "-NoProfile", "-Command", f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={p.pid}' | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force }}"], check=True)
            took, running = sp.run([d / "host.exe", APP, root, action], capture_output=True, text=True, check=True, env=env).stdout.split()
            got = (p.poll() is None, running == "True")
            print("PASS" if got == want else "FAIL", name, "loader there, game seen:", got, "wanted", want, took, "ms", flush=True)
            bad += got != want or (action == "close" and want[0] and int(took) > 1000)
            if p.poll() is None:
                sp.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
                p.wait()

        case("control", "OBSE64 Loader", "game", action="look", want=(True, True))
        case("box_with_game", "OBSE64 Loader", "game")
        case("box_alone", "OBSE64 Loader", "game", kill_game=True)
        case("start_in_progress", "-", "game", want=(True, True))
        case("another_box", "Some question", "game", want=(True, True))
        case("another_folder", "OBSE64 Loader", "game", elsewhere=True, want=(True, False))
        case("real_control", "", action="look", real=True, want=(True, True))
        case("real_loader", "", real=True)
        print("cases 8, bad", bad)
        return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
