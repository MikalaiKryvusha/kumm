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
        (base/"guard39/double39.py").write_text(data,"utf8")
        args = launch.PY+[__file__,str(base)]
        result = subprocess.run(args,capture_output=True,creationflags=launch.HIDDEN)
        sys.stdout.buffer.write(result.stdout+result.stderr)
        result.check_returncode()
        need(b"closed fixtures 5" in result.stdout, "no completed fixtures")


def exercise(base):
    need(base.resolve()==base and base.parent.parent==HERE and base.name=="stage","private root only")
    sys.path.insert(0,str(base))
    import native_settings as native
    from check39 import FAKE, r
    from bound20 import BUILD
    fixtures = base/"guard39/fixtures"
    fixtures.mkdir()
    for mode in ("ok","reverse","wrong","missing","damaged"):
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
            if mode in ("ok","reverse"):
                need(result.returncode==0 and log.count("guard39 restored")==1 and
                     not (root/"game.lock").exists() and "ORIGINAL_INI" in log,log)
                need(original==r.hashes(r.census(saved))==r.hashes(r.census(run/"backup")),"restore")
                pair = decode((run/"pair.json").read_bytes())
                sequence = sorted(pair["actual"],key=lambda k:pair["actual"][k]["exit_filetime"])
                need("".join(sequence)==("AB" if mode=="ok" else "BA"),"wrong exit order")
            else:
                reason = dict(wrong="foreign, reused or unsignaled handle",missing="missing exit",
                              damaged="backup changed")[mode]
                need(result.returncode and reason in log and "guard39 recovery" not in log and
                     (root/"game.lock").exists() and not (run/"verified.txt").exists(),log)
            print("PASS isolated PS guard",mode,flush=True)
    print("closed fixtures 5")


if __name__=="__main__":
    if len(sys.argv)==1:
        stage()
    else:
        exercise(Path(sys.argv[1]))
