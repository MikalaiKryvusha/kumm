"""Launcher 0.6.0, KUMM bug 304: neither a start that failed nor one that hangs locks the next one.

  komp_hidden.py <log> <python> -B -X utf8 komp060_failed_start.py <folder of the launcher sources>     on the hidden desktop, message boxes come up

The built EXE is loaded and its Komp.CloseFailedStart, GameRunningFrom, StartHeld and EndHeldStart are called. Loader and game are stand-ins of ours in a
folder of their own. A held start is made as OBSE64 0.2.2 makes it, main.cpp and Inject.cpp: the game is created suspended, a thread of the loader runs in
it, the loader waits for that thread without an end. The last two cases take a copy of the real obse64_loader.exe, which finds no game beside it and shows
its real box and writes My Games/.../OBSE/Logs/obse64_loader.txt, the log of the real game: not beside a run of another seat, see the lock. The installed game is only read. The buttons of the window: komp060_window.py. [TESTED: 2026-12-26 · testcases/reports/2026-12-26_launcher060_repairs.md]
"""
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import time

K = Path(__file__).resolve().parents[2]

REAL = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/obse64_loader.exe")
BIN = "OblivionRemastered/Binaries/Win64/"
GAME = "OblivionRemastered-Win64-Shipping.exe"
# <title or word> <game or nothing> [folder of the game]. A word instead of a title: held, late (lets the game go when the file «go» is there and ends),
# wait (the same, but lives on as with -waitforclose), bare (the first moment: the game is made and nothing runs in it yet), - (alive with a game that
# runs). Without arguments it is the game.
FAKE = r"""using System;using System.Diagnostics;using System.IO;using System.Runtime.InteropServices;using System.Text;using System.Threading;
static class P{[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern int MessageBox(IntPtr w,string t,string c,uint k);
[StructLayout(LayoutKind.Sequential,CharSet=CharSet.Unicode)]struct SI{public int cb;public string a,b,c;public int d,e,f,g,h,i,j,k;public short l,m;public IntPtr n,o,p,q;}
[StructLayout(LayoutKind.Sequential)]struct PI{public IntPtr process,thread;public int pid,tid;}
[DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)]static extern bool CreateProcessW(string app,StringBuilder line,IntPtr a,IntPtr b,bool i,uint flags,IntPtr env,string dir,ref SI s,out PI p);
[DllImport("kernel32.dll")]static extern IntPtr CreateRemoteThread(IntPtr p,IntPtr a,IntPtr s,IntPtr start,IntPtr data,uint f,IntPtr id);
[DllImport("kernel32.dll",CharSet=CharSet.Unicode)]static extern IntPtr GetModuleHandleW(string n);
[DllImport("kernel32.dll",CharSet=CharSet.Ansi)]static extern IntPtr GetProcAddress(IntPtr m,string n);
[DllImport("kernel32.dll")]static extern uint WaitForSingleObject(IntPtr h,uint ms);
[DllImport("kernel32.dll")]static extern uint ResumeThread(IntPtr h);
static int Main(string[] a){if(a.Length==0){Thread.Sleep(60000);return 0;}
string here=AppDomain.CurrentDomain.BaseDirectory,exe=Path.Combine(a.Length>2?a[2]:here,"OblivionRemastered-Win64-Shipping.exe"),go=Path.Combine(here,"go");
if(a[0]=="held"||a[0]=="late"||a[0]=="wait"||a[0]=="bare"){
 var s=new SI();s.cb=Marshal.SizeOf(s);PI p;
 if(a[1]!="game"){Thread.Sleep(60000);return 0;}
 if(!CreateProcessW(exe,null,IntPtr.Zero,IntPtr.Zero,false,4,IntPtr.Zero,null,ref s,out p))return 9;
 if(a[0]=="bare"){Thread.Sleep(60000);return 0;}
 var t=CreateRemoteThread(p.process,IntPtr.Zero,IntPtr.Zero,GetProcAddress(GetModuleHandleW("kernel32.dll"),"Sleep"),new IntPtr(a[0]=="held"?-1:60000),0,IntPtr.Zero);
 if(t==IntPtr.Zero)return 8;
 if(a[0]=="held")WaitForSingleObject(t,0xFFFFFFFF);
 while(!File.Exists(go))Thread.Sleep(20);
 ResumeThread(p.thread);
 if(a[0]=="wait")WaitForSingleObject(p.process,0xFFFFFFFF);
 return 0;}
var g=a[1]=="game"?Process.Start(new ProcessStartInfo(exe){UseShellExecute=false}):null;
if(a[0]=="-")Thread.Sleep(60000);else MessageBox(IntPtr.Zero,File.Exists(Path.Combine(here,"words.txt"))?File.ReadAllText(Path.Combine(here,"words.txt")):"Couldn't inject DLL.",a[0],0x30);
if(g!=null)g.Kill();return 1;}}"""
# Prints: milliseconds of the action, is a game seen, is a start held. ask is what a button does before it decides.
HOST = r"""using System;using System.IO;using System.Reflection;using System.Threading;static class H{static void Main(string[] a){var t=Assembly.LoadFrom(a[0]).GetType("Komp",true);
var f=BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic;Func<string,object> call=name=>t.GetMethod(name,f).Invoke(null,new object[]{a[1]});
call("GameRunningFrom");call("StartHeld");
if(a[2]=="late"){if(!(bool)call("StartHeld"))throw new Exception("not held before");File.WriteAllText(a[3],"");Thread.Sleep(1500);}
var w=System.Diagnostics.Stopwatch.StartNew();
if(a[2]=="close")call("CloseFailedStart");if(a[2]=="ask"){call("CloseFailedStart");call("GameRunningFrom");call("StartHeld");}if(a[2]=="end"||a[2]=="late")call("EndHeldStart");
Console.Write(w.ElapsedMilliseconds+" "+call("GameRunningFrom")+" "+call("StartHeld"));}}"""


def compile_fakes(csc, folder):
    for name, text, kind in (("fake", FAKE, "winexe"), ("host", HOST, "exe")):
        (folder / (name + ".cs")).write_text(text, "utf8")
        sp.run([csc, "-nologo", "-langversion:latest", "-platform:x64", "-target:" + kind, "-out:" + str(folder / (name + ".exe")), str(folder / (name + ".cs"))], check=True)


def main():
    from komp052_shared import APP, BUILD
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp", ignore_cleanup_errors=True) as d:
        d = Path(d)
        compile_fakes(BUILD["find_csc"](), d)
        env, bad, count = dict(os.environ, KRINIK_LAUNCHER_STATE_DIR=str(d / "state")), 0, 0

        def case(name, title, behind="", action="close", real=False, elsewhere=False, kill_game=False, want=(False, False, False), limit=1000, small=False):
            """want: (is the loader still there, does the launcher see a running game, may the player be asked)"""
            nonlocal bad, count
            root = d / name
            here = (d / "other" if elsewhere else root) / BIN
            for folder in {here, root / BIN}:
                folder.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REAL if real else d / "fake.exe", here / "obse64_loader.exe")
            if not real:
                shutil.copyfile(d / "fake.exe", here / (GAME.lower() if small else GAME))
            p = sp.Popen([here / "obse64_loader.exe", *([] if real else [title, behind])], cwd=here, env=env)
            time.sleep(4 if real else 2)
            children = f"Get-CimInstance Win32_Process -Filter 'ParentProcessId={p.pid}' | ForEach-Object {{ $_.ProcessId }}"
            pids = sp.run(["powershell", "-NoProfile", "-Command", children], capture_output=True, text=True).stdout.split()
            assert len(pids) == (behind == "game"), (name, pids)
            if kill_game:
                sp.run(["taskkill", "/F", "/PID", pids[0]], capture_output=True, check=True)
            said = sp.run([d / "host.exe", APP, root, action, here / "go"], capture_output=True, text=True, env=env)
            assert said.returncode == 0, (name, said.stderr[-900:])
            took, running, held = said.stdout.split()
            got = (p.poll() is None, running == "True", held == "True")
            good = got == want and int(took) <= limit
            print("PASS" if good else "FAIL", name, "· loader there, game seen, may be asked:", got, "wanted", want, "·", took, "ms", flush=True)
            bad += not good
            count += 1
            for pid in [str(p.pid), *pids]:
                sp.run(["taskkill", "/T", "/F", "/PID", pid], capture_output=True)
            p.wait()

        case("control", "OBSE64 Loader", "game", action="look", want=(True, True, False))
        case("box_with_game", "OBSE64 Loader", "game")
        case("box_alone", "OBSE64 Loader", "game", kill_game=True)
        case("loader_with_running_game", "-", "game", want=(True, True, False))
        # Windows names a process as its file is written on the disk.
        case("game_in_small_letters", "-", "game", want=(True, True, False), small=True)
        case("another_box", "Some question", "game", want=(True, True, False))
        case("another_folder", "OBSE64 Loader", "game", elsewhere=True, want=(True, False, False))
        case("held_is_not_ended_unasked", "held", "game", action="ask", want=(True, True, True), limit=250)
        case("held_and_ended", "held", "game", action="end")
        # .NET itself waits about 0.8 s for a list of modules. In life this moment lasts milliseconds, here it lasts for good.
        case("just_made", "bare", "game", action="ask", want=(True, True, True), limit=2500)
        case("just_made_and_ended", "bare", "game", action="end")
        case("loader_without_a_game", "held", "", action="end")
        case("held_elsewhere", "held", "game", action="end", elsewhere=True, want=(True, False, False))
        case("came_through_while_asked", "late", "game", action="late", want=(False, True, False))
        case("came_through_loader_waits", "wait", "game", action="late", want=(True, True, False))
        case("real_control", "", action="look", real=True, want=(True, True, True))
        case("real_loader", "", real=True)
        print("cases", count, "bad", bad)
        return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
