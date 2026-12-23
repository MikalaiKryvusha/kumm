"""Run the real build in a private copy and query the resulting WinForms skin."""
import hashlib
from pathlib import Path
import runpy
import shutil
import subprocess as sp
import sys
import tempfile

k=Path(__file__).resolve().parents[2]
from komp_launcher_tree import REPO as repo
here=repo/'KrinikOblivionLauncher'
facts=runpy.run_path(str(here/'build.py'))
version=facts['version']()
guide=facts['version']('PackVersion')
names=[job[1] for job in runpy.run_path(str(here/'make_res.py'))['JOBS']]
def execute():
    return sp.run([sys.executable,'-B','-I','-X','utf8',root/'build.py'],cwd=root,
                  capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=120)
def active():
    check=r'''
$ErrorActionPreference='Stop'
$file=Get-ChildItem -LiteralPath bin -Filter '*.exe' | Select-Object -First 1
$asm=[Reflection.Assembly]::Load([IO.File]::ReadAllBytes($file.FullName))
$skin=$asm.GetType('Skin',$true).GetProperty('On').GetValue($null)
Write-Output "Skin.On=$skin"
$asm.GetManifestResourceNames()
'''
    out=sp.check_output(['powershell.exe','-NoProfile','-NonInteractive','-Command',check],cwd=root,text=True)
    return out.splitlines()
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    tree=Path(tmp)/'copy'
    root=tree/here.name
    for name in ['KrinikOblivionLauncher','feedback','mods/KrinikOblivionManager','pack/labels']:
        shutil.copytree(repo/name,tree/name,ignore=shutil.ignore_patterns('bin','obj','__pycache__','.git'))
    for name in ['pack/build-manager.py','pack/version_label.py','launcher/Komp.Launcher.ico',
                 'docs/guide/Krinik_Oblivion_Mod_Pack_'+guide+'_guide.pdf']:
        (tree/name).parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(repo/name,tree/name)
    exe=root/'bin'/f'KrinikOblivionLauncher_{version}.exe'
    for name,invalid in [('plate-secondary.png',None),('app.ico',None),('divider.png',b''),
                         ('wallpaper.jpg',b'not an image'),('plate-language.png',b'broken bytes')]:
        path=root/'res'/name
        good=path.read_bytes()
        if invalid is None:path.unlink()
        else:path.write_bytes(invalid)
        r=execute()
        if exe.exists():print('unexpected build:',active()[0])
        assert r.returncode!=0 and not exe.exists() and name in r.stderr,(name,r.returncode,r.stdout,r.stderr)
        path.write_bytes(good)
        print('PASS refused',name)
    result=execute()
    assert result.returncode==0,(result.stdout,result.stderr)
    evidence=active()
    assert evidence[0]=='Skin.On=True' and all('res.'+n in evidence for n in names),evidence
    digest=hashlib.sha256(exe.read_bytes()).hexdigest()
    (root/'res/plate-primary.png').unlink()
    retry=execute()
    assert retry.returncode!=0 and 'plate-primary.png' in retry.stderr and hashlib.sha256(exe.read_bytes()).hexdigest()==digest
    print('PASS',evidence[0],len(names),'assets. Prior EXE retained',digest)
