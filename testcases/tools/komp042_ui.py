"""Exercise the Stronghold update controls with a disposable installation."""
import os
from pathlib import Path
import runpy
import subprocess
import tempfile

tools = Path(__file__).resolve().parent
kumm = tools.parents[1]
src = kumm / ".work/komp042/github/KrinikOblivionLauncher"
build = runpy.run_path(str(src / "build.py"))
out = kumm / ".work/komp042/_work/ui"
out.mkdir(exist_ok=True, parents=True)
resources = sorted(p for p in build["RES_DIR"].glob("*") if p.is_file())
if not (build["RES_DIR"] / "panel-ivory.png").is_file():
    raise RuntimeError("Run make_res.py first")
exe = out / "NotesChecks.exe"
subprocess.run([str(build["find_csc"]()), "-nologo", "-langversion:latest", "-utf8output",
                "-main:NotesChecks", "-out:" + str(exe),
                *["-resource:" + str(p) + ",res." + p.name for p in resources],
                *["-r:" + str(build["FRAMEWORK_DIR"] / name) for name in build["REFERENCES"]],
                *build["SOURCES"], tools / "komp040_launcher.cs", tools / "komp042_ui.cs",
                tools / "komp042_transition.cs"], check=True)
for dpi in ([96] if os.environ.get('KOMP_CAPTURE_CLOSE') else (96, 120, 144, 192, 288, 384)):
    with tempfile.TemporaryDirectory(dir=out) as name:
        work = Path(name)
        env = dict(os.environ, TEMP=name, TMP=name, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_NOACTIVATE="1",
                   KRINIK_LAUNCHER_SYSTEM_LANG="ru-RU", KRINIK_LAUNCHER_STATE_DIR=str(work / "state"),
                   KRINIK_LAUNCHER_STEAM=name, KRINIK_LAUNCHER_SEARCH_ROOTS=name,
                   KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/")
        env.pop("KRINIK_LAUNCHER_SNAPSHOT", None)
        if not os.environ.get("KOMP_CAPTURE_CLOSE"):
            env["KRINIK_LAUNCHER_FRAMES"]=str(work/"frames")+";"+str(dpi)
        try:
            subprocess.run([exe, work, out, str(dpi)], cwd=work, env=env, check=True, timeout=60)
        except subprocess.CalledProcessError:
            log = work / "KrinikOblivionLauncher.log"
            if log.exists():
                print(log.read_text("utf-8-sig")[-800:])
            raise
        if os.environ.get("KOMP_CAPTURE_CLOSE"):
            from PIL import Image, ImageChops
            capture = out / 'close-960'
            timing = list(map(int,(capture/'times.txt').read_text('utf-8-sig').split()))
            start,end,*times = timing
            assert len(times) >= 72 and start < end <= times[-1], timing[:5]
            def pixels(i):
                with Image.open(capture/f'{i}.bmp') as f:
                    return f.convert('RGB')
            final = pixels(len(times)-1)
            dialog = pixels(max(i for i,t in enumerate(times) if t < start-20))
            assert ImageChops.difference(dialog,final).getbbox(), 'empty capture'
            first = None
            for i,t in enumerate(times):
                if t < start: continue
                frame = pixels(i)
                if first is None and not ImageChops.difference(dialog,frame).getbbox(): continue
                if first is None: first=t
                change = ImageChops.difference(frame,final)
                assert max(hi for lo,hi in change.getextrema()) <= 2, (i,t,change.getbbox())
            assert first is not None and first <= end+20
            print('PASS transition',len(times),'samples, first restored at',first-start,'ms')
            continue
        for lang in ("Ru", "En"):
            for state in ("both", "launcher", "pack"):
                print(state, lang, dpi, (out / f"{state}-{lang}-{dpi}.png").stat().st_size)
