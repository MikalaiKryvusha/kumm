"""Run launcher review cases in a fresh directory, without a live game."""
import os, runpy, subprocess, tempfile
from pathlib import Path

tools=Path(__file__).resolve().parent
k=tools.parents[1]
src=k/'.work/komp042/github/KrinikOblivionLauncher'
b=runpy.run_path(str(src/'build.py'))
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    exe=Path(tmp)/'Review050.exe'
    env=dict(os.environ,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=tmp,TEMP=tmp,TMP=tmp)
    subprocess.run([b['find_csc'](),'-nologo','-langversion:latest','-main:Review050','-out:'+str(exe),
        *['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],*b['SOURCES'],
        tools/'komp040_launcher.cs',tools/'komp050_review.cs'],check=True,cwd=tmp)
    subprocess.run([exe,tmp],env=env,cwd=tmp,timeout=90,check=True)
    env.update(KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/',KRINIK_LAUNCHER_NOACTIVATE='1',
               KRINIK_LAUNCHER_STEAM=tmp,KRINIK_LAUNCHER_SEARCH_ROOTS=tmp,
               KRINIK_LAUNCHER_SNAPSHOT=str(Path(tmp)/'hidden.png')+';96')
    for main in (('RepairWindow',) if os.getenv('KOMP_WINDOW_ONLY') else ('LauncherChecks','RepairWindow')):
        subprocess.run([b['find_csc'](),'-nologo','-langversion:latest','-define:CURRENT,UI',
            '-main:PrivateDesktop','-out:'+str(exe),*['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],
            *['-resource:'+str(f)+',res.'+f.name for f in b['RES_DIR'].glob('*') if f.is_file()],
            *b['SOURCES'],tools/'komp040_launcher.cs',tools/'komp050_review.cs'],check=True,cwd=tmp)
        if main=='RepairWindow' and not os.getenv('KOMP_REPRO_CLOSE'):
            env.pop('KRINIK_LAUNCHER_SNAPSHOT',None)
        try:
            subprocess.run([exe,tmp,main],env=env,cwd=tmp,timeout=45,check=True)
        except subprocess.SubprocessError:
            log=Path(tmp)/'KrinikOblivionLauncher.log'
            if log.exists(): print(log.read_text('utf-8-sig')[-1100:])
            raise
