from pathlib import Path
import runpy,subprocess,sys
k=Path(__file__).resolve().parents[2]
src=k.parent/'OblivionRemastered/github/KrinikOblivionLauncher'
b=runpy.run_path(str(src/'build.py'))
work=k/'.work/komp_research/launcher96'
work.mkdir(exist_ok=True,parents=True)
exe=work/'LauncherChecks.exe'
current=['-define:CURRENT'] if '--baseline' not in sys.argv else []
if '--ui' in sys.argv:
    current.extend(['-define:UI',*[f'-resource:{p},res.{p.name}' for p in sorted(b['RES_DIR'].glob('*')) if p.is_file()]])
subprocess.run([str(b['find_csc']()),'-nologo','-langversion:latest','-utf8output','-main:LauncherChecks',*current,f'-out:{exe}',*[f"-r:{b['FRAMEWORK_DIR']/n}" for n in b['REFERENCES']],*map(str,b['SOURCES']),str(Path(__file__).with_suffix('.cs'))],check=True)
sys.exit(subprocess.run([str(exe),str(work)],timeout=120,cwd=work).returncode)
