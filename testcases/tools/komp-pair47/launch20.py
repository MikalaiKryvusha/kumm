"""Offline preflight by default. Only the operator can select a guarded live run."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from replay import HERE, need, digest, decode
from routes import binding
import stage20

WORK = Path.cwd().resolve()/".work"
PY = [sys.executable,"-B","-I","-u","-X","utf8"]
HIDDEN = getattr(subprocess,"CREATE_NO_WINDOW",0)
PROBE = """
import sys
from pathlib import Path
base=Path(sys.argv[1])
sys.path.insert(0,str(base))
import pair as p
import native_settings as native
from bound20 import BUILD,RUN
from check39 import ini_guard38
import manual_dual
assert p.m.CAT==ini_guard38.CAT==ini_guard38.ini.CAT==manual_dual.entry.fru1().catalog==BUILD["catalog"]
assert p.m.RECEIPT==BUILD["receipt"] and p.m.PACK==p.WORK/BUILD["pack"]
assert p.manual.pins=={f.name:p.sha(f) for f in p.manual.seed.iterdir()}
assert p.sha(p.DEBUG)==p.PIN and p.sha(p.REMOTE)==p.MAIN
assert p.sha(p.PLAY)=="39824072d70774e7d287fc482fdf0a0161942287fa3a0b5bdbaa718db0cb6d8a"
assert p.preferences.digest()=="571518822284ed621873d086702706ca80d263b128a9045c2ba03f234b3a3181"
assert p.wait39.WORK==p.WORK and p.wait39.WORKER==Path(p.w.__file__)
assert Path(p.lean39.__file__).parent==base and p.lean39.LOCK==p.WORK.parents[1]/'_tools/machine-lock.json'
assert p.d.ACTIONS==p.m.ACTION and p.d.BASE==p.WORK/'komp_remote'
p.installed.archives()
sys.stdout.buffer.write(native.compose(p.preferences.digest()).encode('utf-8-sig'))
"""


def candidate(a):
    old = decode((HERE/"d19.json").read_bytes())
    b = decode((HERE/"d20.json").read_bytes())
    for name,pin in b["tools"].items():
        need(digest((a.work.parent/"testcases/tools"/name).read_bytes())==pin,"tool "+name)
    speed = replay.sources(a)
    _, personal = replay.profile(a,old)
    replay.single(a,old,personal)
    replay.paired(a,old,personal,speed)
    cat = a.obj(b["pack"]+"/catalog.json",b["catalog"])
    names = ("installation.json","installation.copy.json")
    paths = [a.work/b["receipts"]/name for name in names]
    need(not paths[0].samefile(paths[1]), "aliased receipt copies")
    doc, twin = [a.obj(b["receipts"]+"/"+k,b["receipt"]) for k in names]
    need(doc==twin and (doc["recipeId"],doc["version"],doc["profile"],doc["language"],doc["voice"],
         doc["targetGame"]) == (b["catalog"],old["release"],"full","ru","SynthVoiceRu",old["game"])
         and cat["executableSha256"]==old["game_sha"]==b["game_sha"], "wrong target")
    p, = [v for v in cat["profiles"] if (v["id"],v["language"],v["voice"])==("full","ru","SynthVoiceRu")]
    items = [cat["artifacts"][k] for k in p["artifacts"]]
    expected = replay.unique((item["path"].casefold(),(item["sha256"],item["size"])) for item in items)
    actual = replay.unique((item["path"].casefold(),(item["sha256"],item["bytes"])) for item in doc["files"])
    need(expected==actual and len(expected)==b["files"] and p["plugins"][0]=="Oblivion.esm" and
         p["plugins"].index("LI_EmpireHeart.esp")==b["slot"] and
         p["plugins"].index("OuterSuburbs_AIO.esp")==0x6E,"wrong profile inventory")
    for filename,pin in (("plugins.txt",old["order"]),("li_empireheart.esp",b["heart"]),
                         ("outersuburbs_aio.esp",b["outer"])):
        entry, = [h for k,h in expected.items() if k.endswith("/"+filename)]
        need(entry[0]==pin,filename)
        payload = a.raw(b["pack"]+"/payload/"+pin,pin)
        need(len(payload)==entry[1],filename+" size")
        if filename=="plugins.txt":
            need(payload.decode("utf-8-sig").splitlines()==p["plugins"],"order")
    # d15's Outer pin is obsolete. Recheck all six actual transitions against the new plugin.
    folder = "coord45/npc45/release"
    a.raw(folder+"/door327.py","e7bc2a7126a99bfafa695cd0b57673f4d93e3ffed7833274dd93d2c020e5011a")
    sys.path.insert(0,str(a.work/folder))
    import door327
    door327.structure(p["plugins"],payload)
    personal = dict(personal,recipe=b["catalog"])
    zips = replay.settings(a,b,personal)
    for role,boot in (("A","a4a8839061873a9b"),("B","bd6b426d4d3811e6")):
        a.raw(f"komp_remote/{role}/{boot}/actions.lua",
              "5a74959b92d8d8f4f5750c48b99fa04c0b4da1040859f83ee9ed44e4dbeccaa9")
    return b, binding(dict(b,originals=old["originals"]),zips,b["slot"])


def job_spec(stage, selection):
    if selection is None:
        return dict(path=str(stage/"job20.py"),name="passive",sha=digest((HERE/"job20.py").read_bytes()))
    path, name, pin = selection
    path = Path(path).absolute()
    need(path.resolve(strict=True)==path and path.is_relative_to(WORK) and path.suffix==".py"
         and name.isidentifier() and name!="passive" and re.fullmatch("[0-9a-f]{64}",pin),
         "explicit private job path, name and SHA required")
    raw = path.read_bytes()
    need(digest(raw)==pin,"changed job")
    compile(raw,str(path),"exec")
    return dict(path=str(path),name=name,sha=pin)


def inspect(folder, run):
    raw = subprocess.check_output(PY+["-c",PROBE,str(folder)],creationflags=HIDDEN)
    script = raw.decode("utf-8-sig")
    steps = ["Invoke-Settings39 preflight","Invoke-GuardPhase begin","Invoke-GuardPhase seal",
             "Invoke-Settings39 apply","Invoke-GuardPhase overlay","Invoke-Settings39 publish",
             "$controller control $Name","Invoke-GuardPhase admit","Invoke-GuardPhase inspect",
             "guard39 recovery","Invoke-GuardPhase restored"]
    need(all(script.count(k)==1 for k in steps) and
         [script.index(k) for k in steps]==sorted(script.index(k) for k in steps) and
         run in script and "d1539" not in script, "guard order")
    for k in ("pair.py","guard39/check39.py","guard39/generate39.py","native_profile.py","native_settings.py"):
        need(digest((folder/k).read_bytes()) in script, "missing guard pin "+k)
    # Independent child import order differs from the controller. Check both guard entry points.
    code = """
import sys
from pathlib import Path
base=Path(sys.argv[1])
sys.path.insert(0,str(base))
import native_settings
native_settings.select()
import check39,generate39,settings39
from bound20 import BUILD
assert check39.entry38.CAT==check39.ini_guard38.CAT==check39.ini_guard38.ini.CAT==BUILD['catalog']
assert check39.pins(generate39.SEED,False)==check39.PINS
settings39.inputs("571518822284ed621873d086702706ca80d263b128a9045c2ba03f234b3a3181")
assert check39.p.load("profile20",settings39.PROFILE,settings39.COLD_SHA).ENGINE
"""
    subprocess.run(PY+["-c",code,str(folder)],check=True,creationflags=HIDDEN)
    return digest(raw)


def prepare(a, target, run, args):
    build, common = candidate(a)
    specs = {k:job_spec(target,getattr(args,k)) for k in "AB"}
    files = stage20.render(a,build,run,specs,common)
    stage20.materialize(target,files)
    guard = inspect(target,run)
    print("OFFLINE d20 Full RU",build["receipt"],"901 rows, two ZIPs, 64 originals, 2 exits replayed")
    print("private guard",guard,"job names",[v["name"] for v in specs.values()],flush=True)
    return files,guard


def command(folder, *args):
    subprocess.run(PY+[str(folder/"pair.py"),*args],check=True,creationflags=HIDDEN)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("check","launch","approve","second","cleanup"),nargs="?",default="check")
    parser.add_argument("run",nargs="?",default="d20pair47trial")
    parser.add_argument("decision",nargs="*")
    for name in "AB":
        parser.add_argument("--"+name,nargs=3,metavar=("JOB_PY","FUNCTION","SHA256"))
    args = parser.parse_args()
    need(__debug__ and sys.flags.isolated and sys.flags.dont_write_bytecode,"use python -B -I")
    run = args.run
    need(re.fullmatch("d20pair47[a-z0-9]{1,14}",run),"new d20 pair label")
    t = time.perf_counter()
    a = replay.Archive(WORK)
    if args.mode=="check":
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            prepare(a,Path(tmp)/"stage",run,args)
        print(f"checked offline in {time.perf_counter()-t:.3f}s. No live authorization.")
        return
    need(run!="d20pair47trial","operator must choose a fresh name")
    stage = WORK/"coord47"/("dual_"+run)
    side = stage/run
    if args.mode=="launch":
        need(not args.decision and not stage.exists(), "used run")
        files, guard = prepare(a,stage,run,args)
        command(stage,"prepare",run)
        need(digest((side/"guard.ps1").read_bytes())==guard,"rendered guard changed")
        command(stage,"start",run)
        closed(replay.Archive(WORK),run,stage,decode(files["expected.json"]))
        return
    files, guard = retained(a,stage,run,args)
    need(digest((side/"guard.ps1").read_bytes())==guard,"guard changed")
    if args.mode=="approve":
        need(args.decision in (["A"],["B"]), "inspect the load row and actual dialog first")
        command(stage,"approve",run,args.decision[0])
    elif args.mode=="second":
        row = decode((side/"baseline.json").read_bytes())
        need(args.decision==[row["digest"]] and row["process"]["stand"]=="A" and
             row["mode"]=="single" and row["count"]==30,"review baseline and pressure first")
        publish = side/"second.prepare"
        with publish.open("xb") as stream:
            stream.write(json.dumps(dict(run=run,baseline=row["digest"],proceed=True)).encode())
            stream.flush()
            os.fsync(stream.fileno())
        os.link(publish,side/"second.json")
        publish.unlink()
    else:
        command(stage,"cleanup",run)


def closed(a,run,stage,expected):
    root,control = "coord33/runs/"+run,"coord33/control/"+run
    need(expected["run"]==run and set(expected["jobs"])=={"A","B"}, "wrong expected job pair")
    pair, admission = a.obj(root+"/pair.json"),a.obj(control+"/admitted.json")
    need(admission["pair"]==digest(a.raw(root+"/pair.json")) and admission["system_idle"] is True
         and admission["run"]==run==pair["run"] and admission["result"]=="BOTH_EXITED"
         and admission["child_codes"]=={"A":0,"B":0} and pair["aborted"] is False
         and set(pair["expected"])==set(pair["actual"])=={"A","B"}, "unresolved attempt")
    results = decode((stage/run/"result.json").read_bytes())
    need(set(results)=={"A","B"},"two job results required")
    for role, p in pair["expected"].items():
        row = a.obj(root+"/"+role+"/exited.json")
        need(re.fullmatch(role.lower()+"[a-f0-9]{15}",p["boot"]) and row==pair["actual"][role]
             and row["process"]==p and row["code"]==0 and row["signaled"] is True
             and row["pid"]==p["pid"] and row["created_filetime"]==p["filetime"],
             "bad OS exit")
        folder = "komp_remote/"+role+"/"+p["boot"]
        end = a.obj(folder+"/worker.quit.json")
        job = results[role]
        need(job==a.obj(folder+"/worker.jobs.json") and job["process"]==p==end["process"]
             and job.get("binding")==expected["binding"] and job.get("job")==expected["jobs"][role]
             and job.get("event")=="jobs" and job.get("stand")==role and job.get("boot")==p["boot"]
             and isinstance(job.get("result"),dict) and job["result"]
             and job["run"]==run==end["run"]
             and end["event"]=="quit" and end["reason"]=="requested"
             and a.text(folder+"/retired.txt")==p["boot"], "unconfirmed job or quit")
        if job["job"]["name"]=="passive":
            import quest47
            result = job["result"]
            state = result.get("quest",{})
            need(result.get("pid")==p["pid"] and result.get("kind")=="passive"
                 and result.get("hero")=="00000014" and result.get("activation_allowed") is False
                 and re.fullmatch(p["boot"]+"[a-f0-9]{16}",result.get("ticket",""))
                 and type(state.get("stage")) is int and 0<=state["stage"]<=255 and state==
                 dict(quest="00034EA2",stage=state["stage"],source="native Eval equivalent",
                      **quest47.predicate(state.get("raw_flags"))),
                 "incomplete passive receipt")
    need(a.raw(root+"/verified.txt").decode("utf-16").strip()=="verified 64"
         and a.raw(root+"/exit.txt").decode("utf-16").strip()=="exit 0" and
         (stage/run/"patch.applied").read_bytes()==(stage/run/"patch.removed").read_bytes(),
         "incomplete restoration")
    print("Both workers exited, guard restored 64. Inspect individual job outcomes.")


def retained(a,stage,run,args):
    b, common = candidate(a)
    specs = {k:job_spec(stage,getattr(args,k)) for k in "AB"}
    files = stage20.render(a,b,run,specs,common)
    for key,data in files.items():
        path = stage/key
        need(path.resolve(strict=True)==path and path.read_bytes()==data, "stage drift "+key)
    return files,inspect(stage,run)


if __name__=="__main__":
    main()
