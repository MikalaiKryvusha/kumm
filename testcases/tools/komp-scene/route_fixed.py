"""[TESTED: 2026-12-30 · both Fixed loads, System exits and restoration · testcases/reports/2026-12-30_coord49.md#fixed-editions] Operator only. Fixed d20 lease, settings, fru1 selection and protected System exit."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import route_stand as base
import route_load
import route_exit
from route_stand import GAME, WORK, digest, need, pre, stack

CAT = base.D20
COUNTS = {("en","original"):53, ("en","SynthVoiceRu"):125, ("ru","original"):64, ("ru","SynthVoiceRu"):136}
WHO = "kumm-pack15"
LOCK = ["node", str(WORK.parent.parent/"_tools/machine-lock.mjs")]
BACKUP = [sys.executable,"-B","-I","-X","utf8",str(WORK.parent/"testcases/tools/komp_settings_backup.py")]
MODULE = "ue4ss/Mods/KrinikOblivionRussianNames/Scripts/KrinikOblivionRussianNames.dll"
GUARD = "247b988b90a816df82a5545761763467760b93f7c06c994f8be02c8829ad3b9a"


def checked(*argv):
    return subprocess.run(argv,check=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))


def validate_name(run, lang, voice):
    need((lang,voice) in COUNTS and re.fullmatch("d20"+lang+"fixed[a-z0-9]{2,12}",run),
         "use d20<lang>fixed<fresh suffix>")


def lease(run):
    result = subprocess.run([*LOCK,"status"],capture_output=True,timeout=10)
    need(result.returncode == 3 and not result.stderr, "missing operator lease")
    return base._lease_check(base.LOCK,run,result.stdout)


def launch_window(run):
    """Reserve time for startup, both reviews, the 35-minute desk and recovery.

    Check only before setup or launch. Never impose a new cutoff on an active exit.
    """
    guard = lease(run)
    expiry = base.datetime.fromisoformat(pre.decode(base.LOCK.read_bytes())["until"])
    guard()
    need(expiry.timestamp()-base.time.time() >= 65*60, "less than 65 minutes remaining before Play")
    return guard


def originals():
    sys.path.insert(0,str(WORK/"coord33"))
    import shore_route44 as host
    saved = host.r.documents()/"My Games/Oblivion Remastered/Saved"
    expected = WORK/"sliders8/runs/d829tabs/hashes.json"
    need(host.sha(expected) == "f1728ca8cd60412bbc6d14ae2a987a6173d9b87e9742a7a68ded293da5597959",
         "unknown baseline")
    current = host.r.hashes(host.r.census(saved))
    need(len(current) == 64 and current == host.r.manifest(expected.read_bytes()), "changed originals")
    return current


def reserve(run):
    status = subprocess.run([*LOCK,"status"],capture_output=True,timeout=10)
    need(status.returncode == 0 and status.stdout.startswith(b"FREE") and not status.stderr, "busy")
    need(not any((WORK/"coord33"/p).exists() for p in (run,"runs/"+run,"control/"+run,"control/"+run+".lease"))
         and not (base.OUTPUT/run).exists(), "spent identity")
    checked(*LOCK,"take","--who",WHO,"--what","KOMP_"+run,"--minutes","90")
    guard = lease(run)
    originals()
    checked(*BACKUP,"capture","--who",WHO)
    checked(*BACKUP,"verify","--who",WHO)
    guard()
    print("settings retained and verified, originals 64, lease retained",run)


def render(files, lang, voice, sha, full_count, module_sha):
    """Retain the protected desk. Fixed uses the existing live pawn check, not an MSPR event."""
    one = stack.one
    result = files.copy()
    def change(file, text):
        if file.endswith(".py"):
            compile(text,file,"exec")
        result[file] = text.encode("utf8")
        return digest(files[file]), digest(result[file])

    entry = files["entry19.py"].decode()
    entry = one(entry,'("full",'+repr(lang)+',voice,CAT)', '("fixed",'+repr(lang)+',voice,CAT)')
    entry = entry.split("def language_evidence(")[0]
    entry = entry.replace("Full d19","Fixed d20").replace("Full EN variant","Fixed variant")
    old, new = change("entry19.py",entry)
    manual = one(files["manual19.py"].decode(),old,new)
    manual = one(manual,"RECEIPT='REVIEW_REQUIRED'",f"RECEIPT={sha!r}")
    # The verified one-shot selector produces a single submitted record. The
    # Fixed-specific predicate in komp_enter checks pawn, HP and freezing.
    left = manual.index("    sdk=m.GAME")
    right = manual.index("    source=m.saved",left)
    manual = manual[:left] + manual[right:]
    manual = re.sub(r"^    print\(\"MSPR .*?\n","",manual,flags=re.M)
    manual = re.sub(r"^ +load_events\(0\)\n","",manual,flags=re.M)
    manual = one(manual,"            m.save(folder/'mspr_before.txt',str(load_events(0)).encode())",
                 "            check(not list(folder.glob('manual_*_confirm.txt')), 'previous load')")
    manual = one(manual,"            pos=channel.log.stat().st_size\n","")
    left = manual.index("    for _ in range(180):")
    right = manual.index("    live.no_idle_camera()",left)
    manual = manual[:left]+'''    confirmations=list(folder.glob('manual_*_confirm.txt'))
    check(len(confirmations)==1 and confirmations[0].read_text('utf8')=='OK F38|'+menu.key+'|submitted',
          'not one load decision')
    for count in range(180):
        time.sleep(.5)
        k.alive(pid)
        if count >= 40 and count % 6 == 0 and k.in_world(folder):
            break
    else:
        raise RuntimeError('no live Fixed hero')
    assert_current()
    time.sleep(4)
'''+manual[right:]
    manual = one(manual,"    loaded_count=load_events(1)","    loaded_count=len(confirmations)")
    manual = one(manual,"    check(load_events(1)==loaded_count,'additional load')",
                 "    check(k.in_world(folder) and list(folder.glob('manual_*_confirm.txt'))==confirmations,"
                 "'wrong Fixed world or extra load')")
    old_check, = [line for line in (WORK/"coord33/shore_route44.py").read_text("utf8").splitlines()
                  if "KrinikOblivionDeleteSpells.dll" in line]
    fixed_check = f"        check(sha(GAME/prefs.WIN/{MODULE!r})=={module_sha!r},'Fixed names library')"
    extra = f"    assert code.count({old_check!r})==1\n    code=code.replace({old_check!r},{fixed_check!r})\n"
    manual = one(manual,"    return code.replace(",extra+"    return code.replace(")
    need("load_events" not in manual and "KrinikStatus" not in manual and "language_evidence" not in manual
         and manual.count("k.in_world(folder)") == 2, "wrong Fixed predicate")
    prior, fresh = change("manual19.py",manual)
    change("stand19.py",one(files["stand19.py"].decode(),prior,fresh))
    start = one(files["start19.ps1"].decode(),repr(("full",lang,voice)),repr(("fixed",lang,voice)))
    start = one(start,"=="+str(full_count),"=="+str(COUNTS[lang,voice]))
    start = one(start,"REVIEW_REQUIRED",sha)
    start = one(start, "node $lock release --who $who",
                """$verified=Join-Path ".work/coord33/runs/$run" "verified.txt"
if (!(Test-Path -LiteralPath $verified) -or (Get-Content -LiteralPath $verified -Raw).Trim() -ne 'verified 64') {throw 'originals'}
node $lock release --who $who""")
    change("start19.ps1",start)
    return result


class Fixed(base.Stand):
    def __init__(self,run,lang,voice):
        validate_name(run,lang,voice)
        super().__init__(run,lang,voice,catalog_sha=CAT)
        self.full_count = self.count
        cat = pre.pinned(self.pack/"catalog.json",CAT)
        profile = pre.variants(cat)["fixed",lang,voice]
        need(not profile.get("launch") and not profile.get("launchArguments"), "wrong bootstrap")
        self.items = {cat["artifacts"][k]["path"]:cat["artifacts"][k] for k in profile["artifacts"]}
        self.count = COUNTS[lang,voice]
        need(len(self.items) == len(profile["artifacts"]) == self.count, "wrong Fixed file count")
        module = "OblivionRemastered/Binaries/Win64/"+MODULE
        self.names = self.items[module]["sha256"]
        self.inert = self.render.scripts
        self.render.scripts = self.fixed

    def template(self):
        raise ValueError("use a validated Fixed binding")

    def fixed(self,run,lang,voice,copies,sha):
        need((run,lang,voice)==(self.run,self.lang,self.voice), "wrong Fixed run")
        return render(self.inert(run,lang,voice),lang,voice,pre.pin(sha),self.full_count,self.names)

    def installed(self, copies, sha):
        folder = Path(copies).absolute()
        need(folder.is_relative_to(WORK) and folder.resolve(strict=True)==folder, "private copies")
        raw = base._pair(folder)
        need(pre.pin(sha)==digest(raw) and raw==base._pair(GAME/".komp"), "changed pair")
        need(not any((folder/x).samefile(GAME/".komp"/y) for x in base.RECEIPTS for y in base.RECEIPTS),
             "alias of installed receipt")
        doc, rows = pre.validate(self.pack,raw,self.recipe,sha)
        need((doc["profile"],doc["language"],doc["voice"]) == ("fixed",self.lang,self.voice)
             and len(rows)==self.count and not any((GAME/".komp").glob("*pending*")), "wrong installed profile")
        return raw

    def check_files(self):
        for path,item in self.items.items():
            f = GAME/path
            need(f.is_file() and f.stat().st_size == item["size"], "missing or changed " + path)
            with f.open("rb") as stream:
                need(hashlib.file_digest(stream,"sha256").hexdigest() == item["sha256"], "wrong " + path)
        print("Fixed verified", self.lang, self.voice, self.count, flush=True)


def preflight(s,a):
    """Read originals at both boundaries. Hash the entire payload immediately before Play."""
    check = launch_window(s.run)
    checked(*BACKUP,"verify","--who",WHO)
    need(shutil.disk_usage(WORK).free > 122 << 30,"reserve")
    originals()
    s.installed(a.copies,a.sha)
    if a.op == "start":
        s.check_files()
    check()
    return check


def check_exit(folder):
    """Recovery can also succeed after an aborted entry. Never count that as a System exit."""
    need((folder/"verified.txt").read_text("utf-16").strip()=="verified 64","recovery")
    need(not any((folder/name).exists() for name in ("entry.failed", "desks.failed"))
         and all((folder/name).is_file() for name in ("manual.checked", "menu_exit.intent", "menu_exit.result")),
         "recovered without a complete System exit")
    who = pre.decode((folder/"channel-identity.json").read_bytes())
    intent = pre.decode((folder/"menu_exit.intent").read_bytes())
    result = pre.decode((folder/"menu_exit.result").read_bytes())
    proc = result["process"]
    need(intent["identity"] == who and who["folder"] == str(folder) and
         (proc["pid"], proc["birth"], proc["code"]) == (who["pid"], intent["birth"], 0) and
         proc["death"] > proc["birth"] and (result["reply"], result["guard"], result["restored"]) == ("ACK",0,64),
         "wrong terminal evidence")


def main():
    cli = argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    cli.add_argument("op", choices=("window","reserve","prepare","start","labels","approve-labels","dialog","approve-dialog",
                                    *route_exit.PHASES))
    cli.add_argument("run")
    cli.add_argument("lang",choices=("ru","en"))
    cli.add_argument("--voice",choices=pre.VOICES)
    cli.add_argument("--copies",type=Path)
    cli.add_argument("--sha")
    cli.add_argument("--decision")
    cli.add_argument("--boot")
    cli.add_argument("--pid",type=int)
    cli.add_argument("--started")
    cli.add_argument("--start",type=int,default=1)
    cli.add_argument("--approve-page")
    cli.add_argument("--approve-question")
    cli.add_argument("--approve-review",type=int)
    cli.add_argument("--approve-dialog")
    a = cli.parse_args()
    a.voice = a.voice or ("original" if a.lang == "en" else "SynthVoiceRu")
    if a.op == "window":
        need(re.fullmatch("d(2[0-9]|[3-9][0-9])"+a.lang+"[a-z0-9]{2,20}", a.run), "wrong run name")
        launch_window(a.run)
        print("lease checked for", a.run)
        return
    validate_name(a.run,a.lang,a.voice)
    need(a.op.startswith("approve-") == (a.decision is not None), "decision only on approval")
    if a.op == "reserve":
        pre.pinned(WORK/"komp051/d20/catalog.json", CAT)
        return reserve(a.run)
    need(a.copies and a.sha, "two private receipt copies and independent SHA")
    s = Fixed(a.run,a.lang,a.voice)
    if a.op in ("prepare","start"):
        check = preflight(s,a)
        folder, source = s.bound(a.copies,a.sha,stage=a.op=="prepare")
        if a.op == "prepare":
            need((folder/"start19.ps1").read_bytes() == source["start19.ps1"],"start script")
            for cmd in (["digest"],["dry"],["prepare",a.run]):
                check()
                checked(sys.executable,"-B","-I","-X","utf8",str(folder/"stand19.py"),*cmd)
            need(digest((WORK/"coord33"/s.run/"guard.ps1").read_bytes()) == GUARD, "wrong guard")
            print("prepared",a.run,flush=True)
            return
        check()
        launch_window(s.run)
        # This is the operator's only Play command. The bound script owns cleanup
        # and final hash checks. Never release the lease from an error handler.
        checked("powershell.exe","-NoProfile","-NonInteractive","-File",str(folder/"start19.ps1"))
        # The protected script already verified originals, receipts and all hashes under
        # the lease. Once the lease is released inspect only this run's private evidence.
        check_exit(s.archive)
        return
    lease(s.run)
    if a.op in route_exit.PHASES:
        need(a.boot and a.pid and a.started,"original session, PID and start required")
        a.phase = vars(a).pop("op")  # route_exit names its own op for every step
        print(json.dumps(route_exit.run(s,a),ensure_ascii=False))
        return
    read = route_load.reader(s,a.copies,a.sha)
    gate = a.op.removeprefix("approve-")
    if a.op.startswith("approve-"):
        route_load.publish(s.archive,gate,a.decision,lambda:read(gate))
        print("published once",gate,flush=True)
        if gate == "dialog":
            return
        gate = "dialog"
    route_load.wait(s.archive,gate,360)
    print(json.dumps(read(gate)[0],ensure_ascii=False),flush=True)


if __name__ == "__main__":
    main()
