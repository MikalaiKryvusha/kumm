"""Run one targeted launcher regression at a time in a temporary build directory."""
from pathlib import Path
import runpy
import subprocess as sp
import tempfile

k=Path(__file__).resolve().parents[2]
src=k.parent/"OblivionRemastered/github/KrinikOblivionLauncher"
build=runpy.run_path(str(src/"build.py"))
w=k/".work/komp_research/launcher96"
w.mkdir(parents=True,exist_ok=True)
cases=[
 ("Delta","static bool IsBundle(string dir) => BuildUpdate.LocalBundle(dir) != null;","static bool IsBundle(string dir) => false;",["reuse external KOMP payload"]),
 ("Games","if (File.Exists(Path.Combine(dir, Komp.Pending)))","if (false)",["no Play on interrupted install","block actual launch while pending","interrupted before first journal"]),
 ("Launcher",'newest == null ? "none|0"','newest == null ? "нет"',["first crash exactly once","no historical crash prompt"]),
 ("Updates",'string versioned = "KrinikOblivionLauncher_"','string versioned = "DifferentName_"',["exact name preferred"]),
 ("Games","return File.Exists(exe) ? exe : null;","return File.Exists(exe) ? exe : Komp.At(root, Komp.Bootstrap);",["do not fall back to vanilla"]),
 ("Install",'if (current == null && prior.Original == null) return new KompOperation { Kind = "absent", Path = path };','',["remove when pack-only file is missing","only B removed"]),
]
with tempfile.TemporaryDirectory(dir=w) as temp:
    tmp=Path(temp)
    for i,(name,old,new,expected) in enumerate(cases):
        file=src/("KrinikOblivion"+name+".cs")
        text=file.read_text("utf-8-sig")
        assert text.count(old)==1,old
        (tmp/file.name).write_text(text.replace(old,new),"utf-8-sig")
        exe=tmp/("Test"+str(i)+".exe")
        inputs=[tmp/f.name if f==file else f for f in build["SOURCES"]]
        sp.run([str(build['find_csc']()),'-nologo','-langversion:latest','-utf8output','-warn:0','-main:LauncherChecks','-define:CURRENT',f'-out:{exe}',*[f"-r:{build['FRAMEWORK_DIR']/n}" for n in build['REFERENCES']],*map(str,inputs),str(Path(__file__).with_name("komp040_launcher.cs"))],check=True)
        result=sp.run([str(exe),str(tmp)],capture_output=True,timeout=40,cwd=tmp)
        failed=[line[5:] for line in result.stdout.decode("utf8","replace").splitlines() if line.startswith("FAIL ")]
        assert result.returncode==len(expected) and failed==expected,(name,failed,result.returncode,result.stderr[:200])
        print(name,failed)
print("PASS",len(cases),"mutations, temporary sources only")
