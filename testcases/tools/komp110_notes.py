"""Launcher 1.1.0, plan 147. Build and click actual Windows controls on isolated fixtures. [TESTED: 2026-12-20 · testcases/reports/2026-12-20_komp110_notes.md]"""
import os
from pathlib import Path
import runpy
import subprocess
import tempfile

tools = Path(__file__).resolve().parent
kumm = tools.parents[1]
src = kumm / ".work/komp041/github/KrinikOblivionLauncher"
build = runpy.run_path(str(src / "build.py"))
out = kumm / ".work/launcher110-notes"
out.mkdir(exist_ok=True, parents=True)
resources = sorted(p for p in build["RES_DIR"].glob("*") if p.is_file())
if not (build["RES_DIR"] / "panel-ivory.png").is_file():
    raise RuntimeError("Run make_res.py first")
exe = out / "NotesChecks.exe"
subprocess.run([str(build["find_csc"]()), "-nologo", "-langversion:latest", "-utf8output",
                "-main:NotesChecks", "-out:" + str(exe),
                *["-resource:" + str(p) + ",res." + p.name for p in resources],
                *["-r:" + str(build["FRAMEWORK_DIR"] / name) for name in build["REFERENCES"]],
                *build["SOURCES"], tools / "komp040_launcher.cs", tools / "komp110_notes.cs"], check=True)
for dpi in (96, 144):
    with tempfile.TemporaryDirectory(dir=out) as name:
        work = Path(name)
        env = dict(os.environ, TEMP=name, TMP=name, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_NOACTIVATE="1",
                   KRINIK_LAUNCHER_SYSTEM_LANG="ru-RU", KRINIK_LAUNCHER_STATE_DIR=str(work / "state"),
                   KRINIK_LAUNCHER_STEAM=name, KRINIK_LAUNCHER_SEARCH_ROOTS=name,
                   KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/", KRINIK_LAUNCHER_SNAPSHOT=f"{work}/preview.png;{dpi}")
        try:
            subprocess.run([exe, work, out, str(dpi)], cwd=work, env=env, check=True, timeout=60)
        except subprocess.CalledProcessError:
            log = work / "KrinikOblivionLauncher.log"
            if log.exists():
                print(log.read_text("utf-8-sig")[-800:])
            raise
        for lang in ("Ru", "En"):
            for state in ("both", "launcher", "pack"):
                print(state, lang, dpi, (out / f"{state}-{lang}-{dpi}.png").stat().st_size)
