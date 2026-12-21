"""Build the live WinForms display test and run it in a disposable Windows station."""
import tempfile, subprocess as sp, runpy, os
from pathlib import Path
k=Path(__file__).resolve().parents[2]
src=k/'.work/komp042/github/KrinikOblivionLauncher'
b=runpy.run_path(str(src/'build.py'))
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    root=Path(tmp)
    (root/'fixture-only').touch()
    app=root/'check.exe'
    sp.run([b['find_csc'](),'-nologo','-main:DisplayCheck','-langversion:latest','-optimize+','-out:'+str(app),
            *['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],
            *['-resource:'+str(f)+',res.'+f.name for f in b['RES_DIR'].glob('*') if f.is_file()],
            *b['SOURCES'],Path(__file__).with_suffix('.cs')],check=True)
    env=dict(os.environ,TEMP=tmp,TMP=tmp,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=tmp,
             KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/',KRINIK_LAUNCHER_STEAM=tmp,KRINIK_LAUNCHER_SEARCH_ROOTS=tmp)
    sp.run([app],env=env,cwd=tmp,timeout=120,check=True)
