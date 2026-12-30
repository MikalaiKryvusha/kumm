"""One operator invocation per fresh protected d20 single-client branch. No activation."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import re
import secrets
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import quest47
from replay import SLOT_SHA, WORLD, decode, need
from routes import site

BUILD = decode((HERE/"d20.json").read_bytes())
ARRIVAL = (HERE/"arrive47.lua").read_text("utf8")
ADD = "player.additem 00008032 1"
START = "StartQuest 00034EA2"


def one_instance(images,pid,started):
    current = images.scan()
    need(len(current)==1,"one protected game required")
    process, birth = next(iter(current))
    need(process==pid and (birth/10**7-11644473600).hex()==started,"foreign game")
    return process,birth


def settle(cam, guard, key, clock):
    # The remote has a 45 s travel block. The independent fade predicate holds 31 whole seconds.
    start = clock.monotonic()
    clock.sleep(45)
    while clock.monotonic()-start<180:
        guard()
        state = cam.lua(ARRIVAL,"read "+key)
        if state=="settled "+key:
            need(45<=clock.monotonic()-start<180,"travel deadline")
            return
        if state=="pending "+key:
            # Only poll the marker. Never repeat the travel command.
            clock.sleep(.2)
            continue
        remaining = re.fullmatch("remaining "+key+r" (\d+)",state)
        need(remaining and 1<=int(remaining[1])<=46, "no unambiguous arrival")
        clock.sleep(int(remaining[1]))
    raise TimeoutError("arrival not confirmed")


def prepare(cam, forms, case, order, guard, location, guild, state_body, *, clock=time):
    """Stop at a measured active quest and one bust. No target interaction is allowed."""
    need(case in ("B0","B3") and order[0]=="Oblivion.esm" and order[0x6F]=="LI_EmpireHeart.esp",
         "unknown room or plugin order")
    _,destination,room,target,base = site("A" if case=="B0" else "B",0x6F)
    need(guild.binding(case,order)==tuple(int(v,16) for v in (target,base,room)),"guild target drift")
    desk = cam.desk
    need(desk.n==1,"fresh single-client branch only")
    timeline = []
    began = clock.monotonic()

    def clean():
        guard()
        need(cam.lua(state_body)=="ready","player controls or world not ready")
        guard()

    def query():
        return quest47.state(forms,guard,exe_sha=BUILD["game_sha"])

    def submit(command):
        guard()
        need(desk.call("send",["kcscmd",command])=="submitted","unconfirmed input")
        guard()

    def await_effect(item):
        deadline = clock.monotonic()+5
        while clock.monotonic()<deadline:
            current = query()
            counts = guild.local_rows(forms,0x14,7)
            need(clock.monotonic()<deadline, "late preparation response")
            need(not current["completed"] and current["stage"]==0 and
                 counts in ([0,0],[0,1]), "unexpected preparation effect")
            if item:
                need(not current["running"], "TG03 started before item confirmation")
                if counts==[0,1]:
                    return
            else:
                need(counts==[0,1], "bust lost during quest start")
                if current["running"]:
                    return
            clock.sleep(.025)
        raise TimeoutError("no effect confirmed, never resend")

    def record(phase, running):
        current = query()
        need(current["running"] is running and current["stage"]==0 and not current["completed"],
             "unexpected quest state "+phase)
        here = location(forms)
        need(here["interior"] and here["cell"]==int(room,16),"wrong room")
        observed = guild.observe(forms,here,order,case,phase)
        expected = {"player":[0,int(phase!="empty")],"B0":[0,0]}
        if case=="B3":
            expected["B3"]=[0,0]
        need(location(forms)==here and query()==current and observed["raw_flags"]==current["raw_flags"]
             and observed["stage"]==current["stage"] and observed["quest"]==current["quest"]
             and observed["target"]==target and observed["recipient"]=="000092A3"
             and observed["columns"]==["000355ED","00008032"] and observed["counts"]==expected,
             "wrong or unstable distribution "+phase)
        timeline.append(dict(phase=phase,seconds=round(clock.monotonic()-began,3),
                             eval=current,counts=observed["counts"]))

    clean()
    initial = query()
    need(not initial["running"] and not initial["completed"] and initial["stage"]==0,
         "dirty quest before entry")
    key = secrets.token_hex(16)
    need(cam.lua(ARRIVAL,"arm "+key)=="armed "+key,"no arrival marker")
    submit("coc "+destination)
    settle(cam,guard,key,clock)
    clean()
    record("empty",False)
    submit(ADD)
    await_effect(True)
    record("supplied",False)
    submit(START)
    await_effect(False)
    record("before",True)
    clean()
    need(query()==timeline[-1]["eval"],"quest changed after setup")
    return dict(case=case,room=room,target=target,observations=timeline,
                next_operation=desk.n,activation_allowed=False)


def operator(run,case):
    need(__debug__ and sys.flags.isolated and sys.flags.dont_write_bytecode,"use -B -I")
    need(re.fullmatch("d20ru[a-z0-9]{2,20}",run) and run!="d20ru47a","use a fresh protected d20 RU run")
    root = Path.cwd().resolve()
    work = root/".work"
    tools = root/"testcases/tools"
    sys.path[:0] = [str(d) for d in (tools/"komp-scene",tools,work/"coord45/npc45/release",
                                     work/"coord35/quest35",work/"coord38/world38")]
    for path,pin in [(tools/"komp_forms.py",BUILD["tools"]["komp_forms.py"]),
                     (work/"coord38/world38/pid_start38.py",
                      "9202cacfdee4408242caf6096b83ca39c0696cc38e038e3206b333127fdb77bd"),
                     (work/"coord35/quest35/read35.py",
                      "bf28fcd282f1addab74123a383af57f504bb8723192673f47432d5bb0628a765"),
                     (work/"coord45/npc45/release/compare325.py",
                      "c21d444356b4cff9f459f003483572bff399e878b0bad9c52464814e373cfb7d")]:
        need(hashlib.sha256(path.read_bytes()).hexdigest()==pin,"review "+path.name)
    from route_stand import Stand, desk, GAME
    from komp_forms import Forms
    import compare325 as guild
    import read35
    from pid_start38 import Images
    stand = Stand(run,"ru")
    need(stand.recipe==BUILD["catalog"] and stand.slot==BUILD["slot"],"catalogue")
    need(not any((work/"komp_remote"/k/"active.txt").exists() for k in "AB"),"paired receiver present")
    archive = stand.archive
    world = decode((archive/"world19.json").read_bytes())
    need(world["result"]=="RU_WORLD_MATCH" and world["held_s"]>=30 and world["digest"]==SLOT_SHA
         and world["world"]==WORLD and world["culture"]=="ru","disposable fru1 entry required")
    pid, started, boot = [world[k] for k in ("pid","started","session")]
    game = GAME/"OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
    with game.open("rb") as f:
        need(hashlib.file_digest(f,"sha256").hexdigest()==BUILD["game_sha"]==quest47.PIN,"wrong executable")
    images = Images(str(game))
    bound = one_instance(images,pid,started)
    cam = stand.camera(work/BUILD["receipts"],BUILD["receipt"],boot,pid,started,1)
    def guard():
        cam.desk.ready()
        need(not any((work/"komp_remote"/k/"active.txt").exists() for k in "AB")
             and one_instance(images,pid,started)==bound and shutil.disk_usage(work).free>120<<30,
             "process or disk reserve")
    catalog = decode((stand.pack/"catalog.json").read_bytes())
    order, = [v["plugins"] for v in catalog["profiles"] if v["id"]=="full" and v["language"]=="ru"]
    guard()
    forms = Forms(pid)
    try:
        result = prepare(cam,forms,case,order,guard,read35.location,guild,desk.client.STATE)
        return dict(result,run=run,pid=pid,session=boot,started=started)
    finally:
        forms.kernel.CloseHandle.argtypes=[ctypes.c_void_p]
        forms.kernel.CloseHandle(forms.process)


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("run")
    cli.add_argument("case",choices=("B0","B3"))
    cli.add_argument("--operator",action="store_true",required=True)
    opt = cli.parse_args()
    print(json.dumps(operator(opt.run,opt.case),ensure_ascii=False))
