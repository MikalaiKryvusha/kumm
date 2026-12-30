"""Use the staged fixture branch and inert Python processes. Never touch the live profile."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
from types import SimpleNamespace

sys.path.insert(0,str(Path(__file__).resolve().parent))
import launch20 as launch
from replay import Archive, HERE, need, decode

RUN = "d20pair47mock"


def stage():
    a = Archive(launch.WORK)
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        base = Path(tmp)/"stage"
        launch.prepare(a,base,RUN,SimpleNamespace(A=None,B=None))
        data = a.text("coord39/guard39/double39.py")
        a.raw("coord39/guard39/double39.py","85db206279a5cfdf881c838342847668d2fc9014a972ad9e9a38e84aac6e4099")
        data = data.replace("d1539mock",RUN).replace("r.Streaming.MipBias=4","r.Streaming.MipBias=16")
        data = data.replace("HERE.parents[1] / 'coord38/world38'",repr(str(a.work/"coord38/world38")))
        data = data.replace("import pid_start38 as pid","import entry38\nimport pid_start38 as pid")
        # Inert process identities are real. Use the actual worker loop for the job/quit boundary.
        data = data.replace("'KompMock'+role","'Komp'+role.lower()*12")
        hook = f"""
        if mode in ('mismatch','noack','late','intervening'):
            sys.path[:0]=[str(HERE.parent),{str(HERE)!r}]
            from test_guard20 import supervised
            resolved=False
            try:
                resolved=supervised(HERE.parent,root,expected,mode)
            finally:
                if not resolved:
                    # End only the inert fixture children without certifying a game exit.
                    for role in roles:
                        (root/('stop_'+role)).touch(exist_ok=False)
                        processes[role].wait(5)
            if not resolved:
                return 19
"""
        need(data.count("        order = roles")==1,"controller test anchor")
        data = data.replace("        order = roles",hook+"        order = roles")
        (base/"guard39/double39.py").write_text(data,"utf8")
        args = launch.PY+[__file__,str(base)]
        result = subprocess.run(args,capture_output=True,creationflags=launch.HIDDEN)
        sys.stdout.buffer.write(result.stdout+result.stderr)
        result.check_returncode()
        need(b"closed fixtures 9" in result.stdout, "no completed fixtures")


def exercise(base):
    need(base.resolve()==base and base.parent.parent==HERE and base.name=="stage","private root only")
    sys.path.insert(0,str(base))
    import native_settings as native
    from check39 import FAKE, r
    from bound20 import BUILD
    fixtures = base/"guard39/fixtures"
    fixtures.mkdir()
    for mode in ("mismatch","noack","late","intervening","ok","reverse","wrong","missing","damaged"):
        with tempfile.TemporaryDirectory(dir=fixtures) as temp:
            root = Path(temp)
            saved,seed,side,run = root/"saved",root/"seed",root/"side",root/RUN
            cfg = saved/"Config/Windows"
            cfg.mkdir(parents=True)
            (saved/"SaveGames").mkdir()
            side.mkdir()
            seed.mkdir()
            for filename,data in FAKE.items():
                (seed/filename).write_bytes(data)
            (saved/"SaveGames/saves_meta.sav").write_bytes(b"old synthetic metadata")
            (saved/"SaveGames/Save_Settings.sav").write_bytes(b"owner double")
            (side/"Save_Settings.sav").write_bytes(b"stand double")
            (root/"mode").write_text(mode,"ascii")
            (root/"control.lease").write_bytes(b"BUSY kumm-pack15 private synthetic lease")
            (cfg/"GameUserSettings.ini").write_bytes(
                b"[/Script/Altar.AltarGameUserSetting]\r\nResolutionSizeX=3840\r\nResolutionSizeY=2160\r\n"
                b"FrameRateLimit=120\r\n[ScalabilityGroups]\r\nsg.TextureQuality=3\r\n")
            (cfg/"Engine.ini").write_bytes(b"[SystemSettings]\r\nr.Streaming.MipBias=4\r\n")
            for i in range(60):
                (cfg/f"n{i}.ini").write_bytes(str(i).encode())
            original = r.hashes(r.census(saved))
            need(len(original)==64,"fixture count")
            text = native.compose(r.checksum(b"stand double"),root)
            need(not any(k in text for k in ("Start-Process","OBLIVION_GAME_DIR","MyDocuments",
                 "machine-lock","My Games","pair.py","'live'","D:/Games","-Verb RunAs"))
                 and "double39.py" in text and " fixture " in text,"unsafe test guard")
            script = root/"guard.ps1"
            script.write_text(text,"utf-8-sig")
            env = {k:v for k,v in os.environ.items() if k.casefold()!="psmodulepath"}
            env.update(TEMP=temp,TMP=temp,TMPDIR=temp)
            result = subprocess.run(["powershell.exe","-NoProfile","-NonInteractive","-File",str(script)],
                              cwd=root,env=env,capture_output=True,creationflags=launch.HIDDEN,timeout=90)
            log = (result.stdout+result.stderr).decode("utf8","replace")
            need("double reached cold pair" in log, log)
            need(decode((run/"cold.ready").read_bytes())["claim"]["catalog"]==BUILD["catalog"],
                 "wrong cold binding")
            if mode in ("ok","reverse","mismatch"):
                need(result.returncode==0 and log.count("guard39 restored")==1 and
                     not (root/"game.lock").exists() and "ORIGINAL_INI" in log,log)
                if mode=="mismatch":
                    need("two confirmed quits after refused read" in log,log)
                need(original==r.hashes(r.census(saved))==r.hashes(r.census(run/"backup")),"restore")
                pair = decode((run/"pair.json").read_bytes())
                sequence = sorted(pair["actual"],key=lambda k:pair["actual"][k]["exit_filetime"])
                need("".join(sequence)==("BA" if mode=="reverse" else "AB"),"wrong exit order")
            else:
                reason = dict(wrong="foreign, reused or unsignaled handle",missing="missing exit",
                              damaged="backup changed").get(mode,"HOLD unresolved controller")
                if mode in ("noack","late","intervening"):
                    need("held without quit "+mode in log,log)
                need(result.returncode and reason in log and "guard39 recovery" not in log and
                     (root/"game.lock").exists() and not (run/"verified.txt").exists(),log)
            print("PASS isolated PS guard",mode,flush=True)
    print("closed fixtures 9")


def supervised(base,root,expected,mode):
    """Run the actual generated worker state machine including the original quit path."""
    from unittest.mock import patch
    import time
    sys.path.insert(0,str(base))
    import pair as p
    import bound20
    import quest47
    import job20
    need(Path(job20.__file__).parent==base,"fixture shadowed staged job")
    from test_launch20 import configure,exchange,factory
    need(Path(p.__file__).parent==base and root.parent==base/"guard39/fixtures","fixture scope")
    # This helper imports the real code verifier. Feed it the pinned offline image and two local samples.
    image,blocks = quest47.archive(p.WORK/"team21/exe/game_1_512_105.exe")
    side = base/bound20.RUN
    side.mkdir(exist_ok=True)
    d = side/"abort"
    if d.exists():
        need(mode in ("late","intervening") and d.read_bytes()==b"job interrupted","unexpected mock stop")
        d.rename(root/"previous_mock_abort")
    quits=[]
    # The refused reader is B. Run the independent A through its regular route too.
    for role in ("A","B"):
        process=expected[role]
        folder=root/("channel_"+role)
        folder.mkdir()
        with patch.object(p.w,"serve",factory):
            watched = p.wait39.serve(p.w,folder,None,None,None)
        worker=object.__new__(watched)
        worker.identity=process
        worker.run=bound20.RUN
        worker.root,worker.log=folder,folder/"worker.jsonl"
        worker.timeout,worker.clock=2,time
        worker.ended,worker.safe=False,False
        ch=worker.ch=SimpleNamespace(stand=role,cfg=process,process=lambda:process)
        configure(ch,folder,process)
        worker.bound=ch.bound
        worker.check_guard=lambda:(ch.bound,p.manual.slot.digest)
        def checked_quit(check):
            check()
            quits.append(role)
            return "OK quit"
        ch.checked_quit=checked_quit
        ch.send=lambda *args:need(False,"unexpected unchecked quit")
        def signal(action):
            p.w.publish(folder,"go."+action+".json",dict(run=worker.run,stand=role,
                        boot=process["boot"],process=process,action=action,start_ns=None))
        def connected(wait):
            worker.safe=True
            signal("load")
        worker.connect=connected
        t=time.time_ns()
        entry=dict(process=process,stand=role,slot_sha256=p.manual.slot.digest,
                   observed_ns=t-31*10**9,verified_ns=t)
        def load(w):
            return None,entry
        worker.measure=lambda *args,**kw:dict(process=process,count=30,mode="single",run=worker.run,
                                              start_ns=t+1,end_ns=t+2)
        record=worker.record
        def observe(event,**fields):
            row=record(event,**fields)
            if event=="load" and role=="A":
                signal("single")
            elif event in ("load","single"):
                p.w.publish(folder,"control.jobs.intent",dict(run=worker.run,process=process,
                            job=bound20.JOBS[role],binding=bound20.BINDING))
                signal("jobs")
            elif event=="jobs":
                if role=="B" and mode=="intervening":
                    exchange(folder,process["boot"],"normal")
                signal("quit")
            return row
        worker.record=observe
        def lua(body,arg):
            exchange(folder,process["boot"],mode if role=="B" else "normal")
            return "OK LOGIC37 "+arg+" 111 222 333 811 77 -55 80 80"
        live=SimpleNamespace(pid=process["pid"],lua=lua)
        flags=iter([0,1] if role=="B" else [0,0])
        def read(at,n):
            if at>=image:
                return blocks[at-image,n]
            need(at in (4096+0x78,4096+0xB8) and n==1,"unexpected form field")
            return bytes([next(flags) if at==4096+0x78 else 0])
        def close(handle):
            need(handle==process["pid"],"wrong close")
        forms=SimpleNamespace(process=process["pid"],base=image,kernel=SimpleNamespace(CloseHandle=close),
             form={0x14:1024,quest47.TG03:4096}.get,u32={1040:0x14,4112:quest47.TG03}.get,
             kind=lambda ptr:0x3B,read=read)
        doubles={"komp_live":SimpleNamespace(Live=lambda path:live),
                 "komp_forms":SimpleNamespace(Forms=lambda pid:forms)}
        with patch.dict(sys.modules,doubles):
            try:
                worker.run_loop(load,lambda *args:True)
            except ValueError as exc:
                need(role=="B" and mode in ("noack","late","intervening") and
                     (folder/"worker.hold.json").is_file() and quits==["A"]
                     and not (folder/"worker.quit.json").exists(),str(exc))
                reason={"noack":"missing response","late":"bad or late exchange",
                        "intervening":"intervening action"}[mode]
                need(reason in str(exc),str(exc))
                print("held without quit",mode,flush=True)
                return False
        need((folder/"worker.quit.json").is_file() and not (folder/"worker.hold.json").exists(),
             "no normal worker exit")
        if role=="B":
            result=decode((folder/"worker.jobs.json").read_bytes())["result"]
            need(result.get("refusal")=="quest changed during observation" and "quest" not in result,
                 "rejection became success")
    need(quits==["A","B"],"expected both exits")
    print("two confirmed quits after refused read",flush=True)
    return True


if __name__=="__main__":
    if len(sys.argv)==1:
        stage()
    else:
        exercise(Path(sys.argv[1]))
