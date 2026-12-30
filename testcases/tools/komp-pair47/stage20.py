"""Derive only private, hash-bound operator sources. Never run Play from the renderer."""
import json
import re
from replay import digest, need, HERE


def swap(text, old, new):
    need(text.count(old) == 1, "review anchor "+old[:48])
    return text.replace(old,new)


def render(a, b, run, specs, binding):
    """Reuse the reviewed seed, shared protection and watcher. Keep the roots explicit."""
    label = b["pack"].split("/")[-1]
    need(re.fullmatch("d[1-9][0-9]+",label) and re.fullmatch(label+"pair47[a-z0-9]{1,14}",run),
         "fresh matching dual run required")
    root = repr(str(a.work))
    out = {}

    def put(name, data):
        if isinstance(data,str):
            data = data.encode("utf8")
        if name.endswith(".py"):
            compile(data,name,"exec")
        out[name] = data
        return digest(data)

    def revise(path, changes):
        code = a.text(path)
        for old,new in changes:
            code = swap(code,old,new)
        return code

    guard = "coord39/guard39/"
    # Every child must import the same catalogue-bound entry before loading ini_guard38.
    entry = revise("coord38/world38/entry38.py", [
        ("c8651adc14d1fdf4bc8f3d4f99fddc7d055c93e3a659191dc08ec3607373f194", b["catalog"]),
        ("HERE = Path(__file__).resolve().parent", f"HERE = Path({root})/'coord38/world38'")])
    entry_pin = put("guard39/entry38.py",entry)
    generate = revise(guard+"generate39.py", [
        ("WORK = HERE.parents[1]", f"WORK = Path({root})"),
        ("d1539[a-z0-9]{{1,43}}", run),
        ("d1539mock",run),
        ("PINS = {", "PINS = {\n    HERE/'entry38.py': "+repr(entry_pin)+",")])
    generator_pin = put("guard39/generate39.py",generate)
    checker = revise(guard+"check39.py",[
        ("d1539[a-z0-9]{1,43}",run), ("d1539mock",run),
        ("g.sources()", "g.sources()\nimport entry38\nassert entry38.CAT=="+repr(b["catalog"]) +
         " and Path(entry38.__file__).resolve()==HERE/'entry38.py'")])
    checker_pin = put("guard39/check39.py",checker)
    settings = revise(guard+"settings39.py",[
        ("d1539[a-z0-9]{1,43}",run), ("d1539mock",run),
        ("f6bb48e2b3e2c5332175a038c20e9723a51050da7949bb258596c2ffa1206c6a",generator_pin),
        ("e76051e556a9992c7dffe75b2b1c113383a540dc232ccc9d2d3f8c72e75294d2",checker_pin)])
    settings_pin = put("guard39/settings39.py",settings)
    native = revise("coord39/native_settings.py",[
        ("8d828decff658144346efd938c189e8303ee4029418db29fb847b336a0ccf4f6",settings_pin),
        ("ROOT/'cold39/cold39.py'",f"Path({root})/'coord39/cold39/cold39.py'")])
    put("native_settings.py",native)
    put("native_profile.py",revise("coord39/native_profile.py",[
        ("HERE=Path(__file__).resolve().parent",f"HERE=Path({root})/'coord39'")]))
    put("lean39.py",revise("coord39/lean39.py",[
        ("coord39 dual logic d15","KOMP_"+run),
        ("Path(__file__).resolve().parents[3]",f"Path({root}).parents[1]")]))
    manual = revise("coord38/manual.py",[
        ("here=Path(__file__).resolve().parent",f"here=Path({root})/'coord38'"),
        ("here/'world38/entry38.py'","Path(__file__).resolve().parent/'guard39/entry38.py'"),
        ("8675aa44ad7ab75dd24d2a47e3d030e084343dd99b8596142c3b03c5c4ec7322",entry_pin),
        ("slot=entry.fru1()",f"m.CAT={b['catalog']!r}\nm.RECEIPT={b['receipt']!r}\n"
         f"m.PACK=Path({root})/{b['pack']!r}\nslot=entry.fru1()"),
        ("if not seed.exists():","assert seed.is_dir(), 'review seed first'\n    if not seed.exists():")])
    put("manual.py",manual)
    # Override only the post-load phase. Original connect, guard, load, quit and error handling stay.
    jobs = """
        def quit(self,reason,proof=None):
            passive=getattr(self,'passive_proof',None)
            if passive is not None:
                assert proof is None
                passive.validate()
                proof=passive
            return super().quit(reason,proof)

        def command(self,phase):
            if phase!='parallel':
                return super().command(phase)
            action,stamp=super().command('jobs')
            if action=='quit':
                return action,stamp
            self.safe=False
            from job20 import invoke,stop
            from bound20 import JOBS, BINDING
            import json
            spec=JOBS[self.ch.stand]
            intent=json.loads((self.root/'control.jobs.intent').read_bytes())
            assert intent==dict(process=self.identity,run=self.run,job=spec,binding=BINDING)
            self.record('jobs_started')
            try:
                result=invoke(self,folder,spec,BINDING)
                self.guard()
                self.record('jobs',**result)
            except BaseException:
                stop(Path(__file__).resolve().parent.parent/self.run)
                raise
            self.safe=True
            return super().command('quit')
"""
    wait = revise(guard+"wait39.py",[
        ("WORK = HERE.parents[1]",f"WORK = Path({root})"),
        ("    class Watched(w.Worker):","    class Watched(w.Worker):"+jobs)])
    put("guard39/wait39.py",wait)
    put("job20.py",(HERE/"job20.py").read_bytes())
    put("quest47.py",(HERE/"quest47.py").read_bytes())
    put("expected.json",json.dumps(dict(run=run,jobs=specs,binding=binding)).encode())
    put("bound20.py",f"JOBS={specs!r}\nBINDING={binding!r}\nBUILD={b!r}\nRUN={run!r}\n")
    put("installed20.py",(HERE/"installed20.py").read_bytes())
    # Check every imported source again in each fresh controller/worker process.
    pins = {k:digest(value) for k,value in out.items()}
    manifest = a.text(guard+"sources_f_revised.sha256")
    archive = {line.split("  ")[1]:line[:64] for line in manifest.splitlines()}
    prefix = f"""
import hashlib
assert __debug__ and sys.flags.dont_write_bytecode and sys.flags.isolated
for base,table in [(HERE,{pins!r}),(WORK,{archive!r}),(WORK.parent/'testcases/tools',{b['tools']!r})]:
    for key,expected in table.items():
        path=base/key
        assert path.resolve(strict=True)==path and hashlib.sha256(path.read_bytes()).hexdigest()==expected,key
sys.path[:0]=[str(HERE),str(HERE/'guard39')]
import entry38
import manual
import installed20 as installed
from bound20 import BUILD,BINDING,JOBS,RUN
assert entry38.CAT==manual.slot.catalog==BUILD['catalog']
"""
    controller = revise("coord39/pair.py",[
        ("WORK=HERE.parent",f"WORK=Path({root})"),
        ("import manual, check as installed, dual37 as d",prefix+"\nimport dual37 as d"),
        ("sys.path[:0]=[str(HERE),str(HERE/'cold39')]",
         "sys.path[:0]=[str(HERE),str(HERE/'guard39'),str(WORK/'coord39'),str(WORK/'coord39/cold39')]\n"
         "import manual_dual,logic37,lean39\nmanual_dual.entry=logic37.world=entry38"),
        ("re.fullmatch('d1539[a-z0-9]+',label)", "label==RUN"),
        ("def reserve():","def reserve():\n    installed.archives()"),
        ("def before_play(s):", "def before_play(s):\n    installed.archives()"),
        ("Path('F:/ai_sandbox/KUMM_TEMP/coord39')","Path('F:/ai_sandbox/KUMM_TEMP/coord47')"),
        ("result=job.parallel()", "from job20 import dispatch\n            "
         "result=dispatch(compare39,{s:compare39.Lane(s,name) for s in 'AB'},JOBS,BINDING,sealed,side=side)"),
        ("d.fresh(lane/'approved.txt',text)", "installed.publish(lane/'approved.txt',text,sealed)"),
        ("m.prefs.keep(side/'prefs')", "m.prefs.keep(side/'prefs')\n    installed.check_prefs(m.prefs,side/'prefs')"),
        ("check(m.prefs.back(side/'prefs')==0,'preference mismatch')",
         "installed.restore_prefs(m.prefs,side,m.current)"),
        ("def prepare():\n    import native_settings as settings39\n    installed.verify()",
         "def prepare():\n    import native_settings as settings39\n    installed.verify(capture=True)"),
        ("            time.sleep(1)\n            ok=True","            ok=True")])
    # The performance report depends on the original parallel experiment's windows.
    # Preserve both meter streams and exit checks for these two different tasks.
    start = controller.index("    if ok:\n        try:\n            arms=[]")
    stop = controller.index("def approve(s):",start)
    controller = controller[:start] + "    print('jobs completed',ok,flush=True)\n\n" + controller[stop:]
    put("pair.py",controller)
    return out


def materialize(folder, files):
    need(not folder.exists() and folder.parent.resolve(strict=True)==folder.parent,"occupied stage")
    folder.mkdir()
    for name,data in files.items():
        path = folder/name
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as stream:
            need(stream.write(data)==len(data),"short private write")
        need(path.read_bytes()==data, "staged source drift")
