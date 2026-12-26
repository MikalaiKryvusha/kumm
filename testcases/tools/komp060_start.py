"""Launcher 0.6.0 stays open while the game starts, KUMM epic 84: komp060_start.py <folder for the pictures> [case] [dpi]

    KOMP_LAUNCHER_TREE=<public tree> python -B -X utf8 komp060_start.py <folder>

The same private desktop and small packs as komp060_window.py. The program of the game is a stand-in that plays a scene written beside it. The times are
those of the real game divided by five: small windows of its own first, then the window of the game (testcases/reports/2026-12-26_launcher060_start_watch.md).
S1  «Играть»: the plate with «Отмена» and a line of Cyrodiil.txt. Two small windows of the game do not close the launcher, the window of the game does.
    The game goes on.
S2  «Отмена» while nothing is on the screen: every process of the start is gone, «Играть» is back and starts again.
S3  The loader gives up behind its box: the launcher answers it and says so, «Запустить снова» starts, the launcher closes with the window of the game.
S4  The game ends without a window: the launcher says so ten seconds later. «Закрыть»: the first screen is back.
S5  The same, «Отзыв»: the program of the feedback opens.
S6  The launcher is closed while the game starts: the game goes on.
S7  The first program ends and another one takes over five seconds later, as Steam does it: no word of a failure, the launcher waits for the window.
S8  Two minutes without a window: the plate says that it takes longer, both processes are left alone. Prints what the launcher costs meanwhile.
S9  The language is changed during the start: the same line in the other language.
S10 A double click on «Играть»: its second half falls on «Отмена», which comes up in that very place. The start goes on. A second later «Отмена» works.
S11 No process for more than ten seconds, then the game comes after all: the sheet «Игра не запустилась» goes by itself, the launcher waits and closes.
S13 The loader says that the game has been updated: the sheet shows its words in place of the advice about a slow start. Look at S13_*/failed.webp.
S12 The player has minimised the window of the game: the launcher closes, «Отмена» cannot end that game.
Russian and English each. Exit 1 when a case fails. Look at the pictures.
"""
import ctypes as c
from ctypes import wintypes as wt
from pathlib import Path
import shutil
import subprocess as sp
import sys
import time

ARGS = sys.argv[1:]
OUT = Path(ARGS[0]).resolve()
sys.argv = [sys.argv[0], ARGS[0]]
import komp056_window as w  # noqa: E402
import komp060_failed_start as fakes  # noqa: E402

stand, base, win = w.stand, w.base, w.win
base.DPI = ARGS[2] if len(ARGS) > 2 else "96"
CANCEL, AGAIN, CLOSE = {"отмена", "cancel"}, {"запустить снова", "start again"}, {"закрыть", "close"}
FEEDBACK = {"ru": "отзыв", "en": "feedback"}
SLOW = {"ru": "сиродилу нужно ещё немного времени", "en": "cyrodiil needs a little more time"}
SHIPPING, LOADER = "OblivionRemastered-Win64-Shipping.exe", "obse64_loader.exe"
# One word: window, hidden, small, gone, box, relay, late. Without arguments it is read from start.txt beside the program.
SCENE = r"""using System;using System.Diagnostics;using System.IO;using System.Runtime.InteropServices;using System.Threading;
static class P{delegate IntPtr Proc(IntPtr w,uint m,IntPtr a,IntPtr b);
[StructLayout(LayoutKind.Sequential,CharSet=CharSet.Unicode)]struct WC{public uint style;public Proc proc;public int a,b;public IntPtr inst,icon,cursor,brush;public string menu,name;}
[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern ushort RegisterClassW(ref WC c);
[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern IntPtr CreateWindowExW(uint ex,string c,string t,uint s,int x,int y,int w,int h,IntPtr p,IntPtr m,IntPtr i,IntPtr d);
[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern IntPtr DefWindowProcW(IntPtr w,uint m,IntPtr a,IntPtr b);
[DllImport("user32.dll")]static extern bool ShowWindow(IntPtr w,int how);
[DllImport("user32.dll")]static extern int GetMessageW(IntPtr m,IntPtr w,uint a,uint b);
[DllImport("user32.dll")]static extern IntPtr DispatchMessageW(IntPtr m);
static Proc keep=DefWindowProcW;
static IntPtr Make(string name,string title,int w,int h){var c=new WC{proc=keep,name=name,brush=new IntPtr(5)};RegisterClassW(ref c);
return CreateWindowExW(0,name,title,0x80000000,0,0,w,h,IntPtr.Zero,IntPtr.Zero,IntPtr.Zero,IntPtr.Zero);}
static void Pump(int ms){var end=Stopwatch.StartNew();var m=Marshal.AllocHGlobal(64);new Timer(_=>PostThreadMessageW(id,0x400,IntPtr.Zero,IntPtr.Zero),null,0,100);
while(end.ElapsedMilliseconds<ms&&GetMessageW(m,IntPtr.Zero,0,0)>0)DispatchMessageW(m);}
[DllImport("user32.dll")]static extern bool PostThreadMessageW(uint t,uint m,IntPtr a,IntPtr b);[DllImport("kernel32.dll")]static extern uint GetCurrentThreadId();static uint id;
static int Main(string[] a){id=GetCurrentThreadId();string here=AppDomain.CurrentDomain.BaseDirectory;
string word=a.Length>0?a[0]:File.ReadAllText(Path.Combine(here,"start.txt")).Trim();
if(word=="gone"){Thread.Sleep(1500);return 3;}
if(word=="box"){Process.Start(new ProcessStartInfo(Path.Combine(here,@"OblivionRemastered\Binaries\Win64\obse64_loader.exe"),"\"OBSE64 Loader\" game \""+Path.Combine(here,@"OblivionRemastered\Binaries\Win64\standin")+"\""){UseShellExecute=false});return 0;}
if(word=="relay"||word=="late"){Process.Start(new ProcessStartInfo(Path.Combine(here,@"..\relay.exe"),(word=="late"?"14000":"5000")+" \""+Path.Combine(here,@"OblivionRemastered\Binaries\Win64\scene\OblivionRemastered-Win64-Shipping.exe")+"\""){UseShellExecute=false});return 0;}
int ms;if(int.TryParse(word,out ms)){Thread.Sleep(ms);Process.Start(new ProcessStartInfo(a[1],"window"){UseShellExecute=false});return 0;}
Pump(1000);ShowWindow(Make("UAC_InputIndicatorOverlayWnd","",0,0),4);ShowWindow(Make("UAC Input Indicator","UAC Input Indicator",150,150),4);
var game=Make("UnrealWindow","The Elder Scrolls IV: Oblivion Remastered  ",1280,720);
Pump(4000);if(word=="window")ShowWindow(game,1);if(word=="small")ShowWindow(game,7);Pump(200000);return 0;}}"""


def compile_scene(csc):
    (stand.root / "scene.cs").write_text(SCENE, "utf8")
    sp.run([csc, "-nologo", "-langversion:latest", "-platform:x64", "-target:winexe", "-out:" + str(stand.root / "scene.exe"), str(stand.root / "scene.cs")], check=True)


def text_of(scene):
    """The words of the plate: its window text is the heading, a full stop and the line."""
    return next((k for k in scene.own if k.startswith(("запуск игры. ", "starting the game. "))), "")


def lines(lang):
    rows = (stand.REPO / "KrinikOblivionLauncher/Cyrodiil.txt").read_text("utf8").splitlines()
    return [w.plain(r.split("|")[0 if lang == "ru" else 1].strip()) for r in rows if r.strip() and r[0] != "#"]


def running(player):
    """Every process whose program lies in the game folder of this case."""
    find = f"Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -like '{player.game}\\*' }} | ForEach-Object {{ \"$($_.ProcessId) $($_.Name)\" }}"
    said = sp.run(["powershell", "-NoProfile", "-Command", find], capture_output=True, text=True).stdout.splitlines()
    return dict(line.split(" ", 1) for line in said if line.strip())


def scene_is(player, word):
    (player.game / "start.txt").write_text(word, "utf8")


def prepare(player, word):
    there = player.game / "OblivionRemastered/Binaries/Win64"
    for folder, source in (("standin", "fake.exe"), ("scene", "scene.exe")):
        (there / folder).mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stand.root / source, there / folder / SHIPPING)
    shutil.copyfile(stand.root / "fake.exe", there / LOADER)
    shutil.copyfile(stand.root / "scene.exe", player.game / "OblivionRemastered.exe")
    shutil.copyfile(stand.root / "scene.exe", player.here / "relay.exe")
    scene_is(player, word)


def scenario(name, lang, word, steps, closes, limit=60):
    """closes: a check of the player after the launcher has closed by itself, None: it has to stay open."""
    keep = {}

    def act(player, log):
        keep.update(player=player, log=log)
        return steps(player, log, keep)
    base.LIMIT = limit
    try:
        said = w.scenario(name, lang, lambda player, asked, log: act(player, log), lambda player: prepare(player, word))
        assert not closes, "the launcher did not close: " + str(said)
        return said
    except (AssertionError, KeyError) as error:
        # KeyError: the window is gone and its process not yet.
        if not closes or isinstance(error, AssertionError) and str(error) != "the launcher closed":
            raise
        assert keep.get("ready"), "the launcher closed too early"
        return closes(keep["player"], keep["log"])
    finally:
        base.LIMIT = 60
        if "player" in keep:
            for pid in running(keep["player"]):
                sp.run(["taskkill", "/F", "/PID", pid], capture_output=True)


def went_on(player, log):
    """The window of the game has come, the launcher has seen it and is gone, the game runs."""
    text = w.lines(log)
    assert "окно игры появилось через" in text and "игра не запустилась" not in text, text[-700:]
    alive = running(player)
    assert alive, "the game has gone with the launcher"
    return text.split("окно игры появилось через ")[-1].splitlines()[0] + ", then the launcher closed, the game runs"


def plate(scene, lang):
    return CANCEL & scene.own.keys() and w.plain(w.PLAY[lang]) not in scene.own and text_of(scene)


def started(lang, keep, name="start"):
    """«Играть» and the plate. Everything else of the first screen is hidden, as on the mockup. Returns more than a second later, «Отмена» works then."""
    yield from w.until(lambda s: s.press(w.plain(w.PLAY[lang])))
    scene = yield from w.until(lambda s: plate(s, lang))
    said = text_of(scene).split(". ", 1)[1]
    assert w.plain(said) in lines(lang), said
    assert not {FEEDBACK[lang], w.SETTINGS[lang]} & scene.own.keys(), list(scene.own)
    time.sleep(1.1)
    scene.shoot(name)
    keep["said"] = said
    keep["ready"] = True
    return scene


def s1(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        yield from w.until(lambda s: False)
    return scenario("S1", lang, "window", steps, went_on)


def s2(lang):
    def steps(player, log, keep):
        scene = yield from started(lang, keep)
        keep["ready"] = False
        assert running(player)
        time.sleep(1.5)
        scene.press(CANCEL)
        yield from w.until(lambda s: w.plain(w.PLAY[lang]) in s.own and not text_of(s))
        assert not running(player), running(player)
        scene_is(player, "window")
        yield from started(lang, keep, "again")
        yield from w.until(lambda s: False)
    return scenario("S2", lang, "hidden", steps, went_on)


def failed(lang):
    scene = yield from w.until(lambda s: AGAIN & s.own.keys() and FEEDBACK[lang] in s.own and CLOSE & s.own.keys())
    time.sleep(.5)
    scene.shoot("failed")
    return scene


def s3(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        keep["ready"] = False
        yield from failed(lang)
        assert not running(player), running(player)
        scene_is(player, "window")
        scene = yield
        scene.press(AGAIN)
        yield from w.until(lambda s: plate(s, lang))
        text = w.lines(log)
        assert "в нём было: Couldn't inject DLL." in text, text[-500:]
        log.write_text(text.replace("игра не запустилась", "(the first start)"), "utf8")
        keep["ready"] = True
        yield from w.until(lambda s: False)
    return scenario("S3", lang, "box", steps, went_on)


def s4(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        begin = time.monotonic()
        scene = yield from failed(lang)
        took = time.monotonic() - begin
        assert 9 < took < 16, took
        scene.press(CLOSE)
        yield from w.until(lambda s: w.plain(w.PLAY[lang]) in s.own and FEEDBACK[lang] in s.own and not AGAIN & s.own.keys())
        return f"said after {took:.1f} s, «Закрыть» leads back"
    return scenario("S4", lang, "gone", steps, None)


def uppermost(window, caption):
    """The button in front: the same word stands on a button of the first screen under the sheet, and Windows Forms drops a click on a covered one."""
    found = []

    @win.callback
    def visit(handle, _):
        text = c.create_unicode_buffer(256)
        win.user.SendMessageTimeoutW(wt.HWND(handle), 13, len(text), text, 2, 300, None)
        if win.user.IsWindowVisible(wt.HWND(handle)) and w.plain(text.value) == caption:
            found.append(wt.HWND(handle))
        return True
    win.user.EnumChildWindows(window, visit, 0)
    assert len(found) == 2, found
    return found[0]


def s5(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        scene = yield from failed(lang)
        w.click(uppermost(scene.main, FEEDBACK[lang]))
        find = f"Get-CimInstance Win32_Process -Filter \"Name='KrinikOblivionFeedback.exe' and ParentProcessId={scene.pid}\" | ForEach-Object {{ $_.ProcessId }}"
        end = time.monotonic() + 15
        while time.monotonic() < end:
            pids = sp.run(["powershell", "-NoProfile", "-Command", find], capture_output=True, text=True).stdout.split()
            if pids:
                time.sleep(1.5)
                for pid in pids:
                    sp.run(["taskkill", "/F", "/PID", pid], capture_output=True)
                return "the program of the feedback opens"
        raise AssertionError("no feedback: " + w.lines(log)[-900:])
    return scenario("S5", lang, "gone", steps, None)


def s6(lang):
    def steps(player, log, keep):
        scene = yield from started(lang, keep)
        win.user.PostMessageW(scene.main, 16, 0, 0)
        yield from w.until(lambda s: False)

    def still_there(player, log):
        text = w.lines(log)
        assert "окно игры появилось" not in text, "too late, the game was there"
        assert running(player), "the game has gone with the launcher"
        time.sleep(5)
        assert running(player), "the game ended behind the launcher"
        return "closed by the player, the game goes on"
    return scenario("S6", lang, "window", steps, still_there)


def s7(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        yield from w.until(lambda s: False)
    return scenario("S7", lang, "relay", steps, went_on)


def spent(pid):
    """Seconds of the processor this launcher has used."""
    times = [wt.FILETIME() for _ in range(4)]
    assert win.kernel.GetProcessTimes(win.processes[pid], *map(c.byref, times))
    return sum((t.dwHighDateTime << 32 | t.dwLowDateTime) / 1e7 for t in times[2:])


def s8(lang):
    def steps(player, log, keep):
        scene = yield from started(lang, keep)
        begin, cost = time.monotonic(), spent(scene.pid)
        scene = yield from w.until(lambda s: SLOW[lang] in text_of(s))
        took, cost = time.monotonic() - begin, spent(scene.pid) - cost
        assert 110 < took < 125 and running(player), took
        time.sleep(.5)
        scene.shoot("slow")
        scene.press(CANCEL)
        yield from w.until(lambda s: w.plain(w.PLAY[lang]) in s.own)
        assert not running(player)
        return f"after {took:.0f} s, the launcher used {cost / took * 100:.1f} % of one core meanwhile"
    return scenario("S8", lang, "hidden", steps, None, limit=170)


def s9(lang):
    other = {"ru": "en", "en": "ru"}[lang]

    def steps(player, log, keep):
        yield from started(lang, keep)
        yield from w.until(lambda s: s.press({"язык окна", "window language"}))
        yield from w.until(lambda s: s.press({"ru": "русский", "en": "english"}[other]))
        scene = yield from w.until(lambda s: text_of(s).startswith({"ru": "запуск", "en": "starting"}[other]))
        said = w.plain(text_of(scene).split(". ", 1)[1])
        assert lines(other).index(said) == lines(lang).index(w.plain(keep["said"])), said
        time.sleep(.5)
        scene.shoot("other")
        scene.press(CANCEL)
        yield from w.until(lambda s: w.plain(w.PLAY[other]) in s.own)
        return "the same line in the other language"
    return scenario("S9", lang, "hidden", steps, None)


def s10(lang):
    def steps(player, log, keep):
        yield from w.until(lambda s: s.press(w.plain(w.PLAY[lang])))
        scene = yield from w.until(lambda s: plate(s, lang))
        w.click(scene.own[next(iter(CANCEL & scene.own.keys()))])
        time.sleep(1.5)
        scene = yield
        assert plate(scene, lang) and running(player), "the double click has cancelled the start"
        scene.press(CANCEL)
        yield from w.until(lambda s: w.plain(w.PLAY[lang]) in s.own and not text_of(s))
        assert not running(player)
        return "the second half of a double click is not heard, a press later is"
    return scenario("S10", lang, "hidden", steps, None)


def s11(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        keep["ready"] = False
        yield from failed(lang)
        yield from w.until(lambda s: plate(s, lang) and not AGAIN & s.own.keys())
        text = w.lines(log)
        assert "игра всё же запускается, лист закрыт" in text, text[-500:]
        log.write_text(text.replace("игра не запустилась", "(the sheet)"), "utf8")
        keep["ready"] = True
        yield from w.until(lambda s: False)
    return scenario("S11", lang, "late", steps, went_on)


def s12(lang):
    def steps(player, log, keep):
        yield from started(lang, keep)
        yield from w.until(lambda s: False)
    return scenario("S12", lang, "small", steps, went_on)


WORDS = ("""Couldn't find OBSE64 DLL (obse64_1_512_105.dll).
Either you have not installed OBSE64 correctly, or a new version of Oblivion Remastered has been released.
Please make sure you have installed OBSE64 correctly and are running it from your Oblivion Remastered folder.

You have game version 1.513.200 installed.""")


def s13(lang):
    def steps(player, log, keep):
        (player.game / "OblivionRemastered/Binaries/Win64/words.txt").write_text(WORDS, "utf8")
        yield from started(lang, keep)
        scene = yield from failed(lang)
        text = w.lines(log)
        assert "в нём было: Couldn't find OBSE64 DLL" in text and "You have game version 1.513.200" in text, text[-700:]
        assert not running(player)
        scene.press(CLOSE)
        yield from w.until(lambda s: w.plain(w.PLAY[lang]) in s.own and not AGAIN & s.own.keys())
        return "the words of the loader are in the log and on the sheet"
    return scenario("S13", lang, "box", steps, None)


CASES = dict(S1=s1, S2=s2, S3=s3, S4=s4, S5=s5, S6=s6, S7=s7, S8=s8, S9=s9, S10=s10, S11=s11, S12=s12, S13=s13)

if __name__ == "__main__":
    w.OUT = OUT
    failures = 0
    with stand.opened():
        csc = stand.build["find_csc"]()
        fakes.compile_fakes(csc, stand.root)
        compile_scene(csc)
        for name, action in CASES.items():
            for lang in ("ru", "en") if name in (ARGS[1].split(",") if len(ARGS) > 1 and ARGS[1] else CASES) else ():
                try:
                    print("PASS", name, lang, "·", action(lang), flush=True)
                except Exception as error:  # noqa: BLE001 - every failure is printed with its case
                    failures += 1
                    print("FAIL", name, lang, "·", type(error).__name__, str(error)[:900], flush=True)
    print("launcher", stand.digest(stand.app.read_bytes())[:12], "pictures in", OUT)
    sys.exit(bool(failures))
