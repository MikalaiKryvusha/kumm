"""Count bytes passed to Komp.Hash while the normal disposable transfer stand runs."""
import os, runpy, subprocess, sys, tempfile
from pathlib import Path

tools=Path(__file__).resolve().parent
k=tools.parents[1]
from komp_launcher_tree import REPO as repo
src=repo/'KrinikOblivionLauncher'
b=runpy.run_path(str(src/'build.py'))
old=sys.argv[1]=='before'
mark='public static string Hash(string path) => Feed.Sha256(path, null, () => false);'
probe="""public static string Hash(string path) {
    var result=Feed.Sha256(path,null,()=>false);
    var root=Path.Combine(Environment.CurrentDirectory,"game")+Path.DirectorySeparatorChar;
    if(path.StartsWith(root,StringComparison.OrdinalIgnoreCase)){
        var rel=path.Substring(root.Length).Replace((char)92,'/');
        if(rel.StartsWith("OblivionRemastered/") && rel!=Komp.Shipping)
            File.AppendAllText(Environment.GetEnvironmentVariable("KOMP_HASH_LOG"),
               new System.Diagnostics.StackFrame(1).GetMethod().Name+"|"+new FileInfo(path).Length+"|"+rel+Environment.NewLine);
    }
    return result;
}"""
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    stage=Path(tmp)
    exe=stage/'counter.exe'
    inputs=[]
    for f in b['SOURCES']:
        s=(subprocess.check_output(['git','-C',repo,'show','e14bdcc:KrinikOblivionLauncher/'+f.name]).decode('utf-8-sig')
           if old else f.read_text('utf-8-sig'))
        if f.name=='KrinikOblivionInstall.cs':
            assert mark in s
            s=s.replace(mark,probe)
        out=stage/f.name
        out.write_text(s,'utf8')
        inputs.append(out)
    subprocess.run([b['find_csc'](),'-nologo','-langversion:latest','-optimize+','-target:winexe','-out:'+str(exe),
        *['-r:'+str(b['FRAMEWORK_DIR']/n) for n in b['REFERENCES']],*inputs],check=True)
    env=dict(os.environ,KOMP_HASH_LOG=str(stage/'hash.log'),KOMP_MEASURE_DLL=str(exe))
    subprocess.run([sys.executable,'-B','-I','-X','utf8',tools/'komp040_transfer.py','--candidate',k/'.work/komp041/_work/full05/delivery',
                    '--cumulative',k/'.work/komp042/_work'/('replay041' if old else 'replay159'),'--edition',sys.argv[2],'--language',sys.argv[3]],env=env,check=True)
    from collections import Counter
    counts,volume=Counter(),Counter()
    for line in (stage/'hash.log').read_text('utf-8-sig').splitlines():
        if line=='START':counts.clear();volume.clear();continue
        phase,size,path=line.rsplit('|',2)
        counts[path]+=1
        volume[phase]+=int(size)
    assert counts
    print('Managed path reads',sum(counts.values()),'bytes',sum(volume.values()),'by call site',volume,'repeats',Counter(counts.values()))
