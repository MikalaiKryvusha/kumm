"""Follow the three operator decisions. Default to replay, never approve implicitly."""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parent))
import profile47
from replay import Archive, HERE, OLD, SLOT, SLOT_SHA, WORLD, NS, EPOCH, need, digest, decode

STEPS = ("A","second","B")


class Watch:
    def __init__(self,a,name,*,closed=False):
        if name!=OLD:
            profile47.revision(name,"pair")
        self.name,self.a,self.live = name,a,name!=OLD and not closed
        self.side = ("coord47/dual_"+name if name!=OLD else "coord39")+"/"+name
        self.run = "coord33/runs/"+name
        self.ctrl = "coord33/control/"+name

    def path(self,key):
        return self.a.work/key

    def stamp(self,key):
        p = self.path(key)
        need(p.resolve(strict=True)==p and p.is_file(),"indirect or missing marker")
        return p.stat().st_mtime_ns

    def marker(self,step):
        return self.side+"/baseline.json" if step=="second" else self.run+"/"+step+"/dialog.txt"

    def decision(self,step):
        return self.side+"/second.json" if step=="second" else self.run+"/"+step+"/approved.txt"

    def session(self,role):
        lane = self.run+"/"+role
        a = self.a
        cfg = a.obj(lane+"/config.json")
        boot = cfg["boot"]
        need(cfg["stand"]==role and re.fullmatch(role.lower()+"[0-9a-f]{15}",boot),"foreign boot")
        folder = "komp_remote/"+role
        remote = folder+"/"+boot
        token = folder+"/active.txt" if self.live else remote+"/retired.txt"
        need(a.text(token)==boot and a.obj(remote+"/stand.json")==cfg,"wrong channel")
        found = a.obj(lane+"/found.json")
        p = {k:found[k] for k in ("stand","desktop","pid","filetime","started")}
        p["boot"] = boot
        need(all(p[k]==cfg[k] for k in cfg) and found["boot"] is None and found["event"]=="FOUND"
             and type(p["pid"]) is int and p["pid"]>0 and p["filetime"]>EPOCH
             and p["started"]==(p["filetime"]/10**7-11644473600).hex() and
             int(a.text(lane+"/game.txt"))==p["pid"] and a.raw(lane+"/launcher.exit")==b"0",
             "foreign process or launcher")
        need(a.obj(remote+"/ready.json")["process"]==p and
             a.obj(remote+"/worker.intent")==dict(process=dict(p,boot=None),run=self.name),
             "wrong worker")
        ident = dict(run=self.name,stand=role,boot=boot,process=p)
        for event in ("ready","load_started"):
            row = a.obj(remote+"/worker."+event+".json")
            need(row["event"]==event and all(row[k]==v for k,v in ident.items()),"changed "+event)
        need(a.obj(remote+"/go.load.json")==dict(ident,action="load",start_ns=None)
             and a.obj(remote+"/entry.intent")==dict(process=p,folder=str(self.path(lane)),slot=SLOT),
             "wrong load request")
        if self.live:
            for file in ("restart","go.quit.json","worker.hold.json","worker.timeout.json",
                         "worker.closing.json","worker.quit.json","worker.title_review.json"):
                need(not os.path.lexists(self.path(remote+"/"+file)),"worker stopped "+file)
        prompt = a.text(lane+"/dialog.txt")
        need(prompt.strip()=="Вы уверены, что хотите загрузить эту игру?","unknown load dialog")
        select, = self.path(lane).glob("manual_*_select.txt")
        question, = self.path(lane).glob("manual_*_dialog.txt")
        clicked = a.text(lane+"/"+select.name).split("|")
        need(len(clicked)==4 and clicked[0]=="OK F38" and re.fullmatch("[0-9a-f]{32}",clicked[1])
             and clicked[2:]==["clicked",SLOT] and
             a.text(lane+"/"+question.name).split("|")==clicked[:2]+["dialog",prompt],
             "wrong row, ticket or prompt")
        return dict(process=p,remote=remote,key=clicked[1],prompt=prompt,slot=SLOT)

    def prior(self,session):
        a = self.a
        remote = session["remote"]
        row = a.obj(remote+"/entry.json")
        need(a.text(self.decision("A"))==session["prompt"] and row["process"]==session["process"]
             and row["action"]==session["key"] and row["slot_sha256"]==SLOT_SHA and row["slot"]==SLOT
             and row["world"]==WORLD and row["verified_ns"]-row["observed_ns"]>=30*NS,
             "unconfirmed first world")
        ref = a.obj(self.marker("second"))
        series = a.obj(remote+"/single.json")
        raw = json.dumps(series,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
        need(ref==a.obj(remote+"/control.single.json") and ref["process"]==row["process"]==series["process"]
             and ref["count"]==series["count"]==30 and ref["mode"]==series["mode"]=="single"
             and ref["digest"]==digest(raw),"unconfirmed baseline")
        return ref

    def snapshot(self,step):
        a = self.a
        begin = self.path(self.side+"/guard.log").stat().st_birthtime_ns
        mark = self.stamp(self.marker(step))
        claim = a.obj(self.run+"/cold.ready")["claim"]
        need(claim["backup"]==digest(a.raw(self.ctrl+"/sealed.json")) and
             claim["lease"]==digest(a.raw(self.ctrl+".lease")) and
             a.obj(self.run+"/settings.ready")["seal"]==claim["backup"],"lost common guard")
        if self.live:
            stage = self.side.rsplit("/",1)[0]
            need(a.raw(stage+"/job20.py")== (HERE/"job20.py").read_bytes(),
                 "use the same launcher directory as the operator")
            expected = a.obj(stage+"/expected.json")
            need(expected["run"]==self.name and set(expected["jobs"])=={"A","B"}
                 and all(v["name"]=="passive" for v in expected["jobs"].values()),
                 "default passive pair only")
            need(claim["catalog"]==profile47.inputs(self.name,"pair")["catalog"] and
                 " KOMP_"+self.name+" " in a.text(self.ctrl+".lease"),"wrong lease or build")
        first = self.session("A")
        baseline = self.prior(first) if step!="A" else None
        current = first
        if step=="B":
            current = self.session("B")
            need(all(first["process"][k]!=current["process"][k] for k in
                     ("desktop","pid","boot","filetime")) and first["key"]!=current["key"],
                 "crossed A and B")
            need(a.obj(self.decision("second"))==dict(run=self.name,baseline=baseline["digest"],proceed=True),
                 "unapproved second client")
        p = current["process"]
        need(begin <= (p["filetime"]-EPOCH)*100 <= mark,"wrong run timeline")
        code = ("B+ "+baseline["digest"][:6] if step=="second" else step+" "+p["boot"][:6])
        return dict(stage=step,guard=claim,begin_ns=begin,mark_ns=mark,first=first,baseline=baseline,
                    current=current,confirm=code)

    def check_open(self,step):
        for key in (self.side+"/abort",self.run+"/verified.txt",self.run+"/pair.json",
                    self.run+"/exit.txt",self.decision(step),self.decision(step)+".prepare"):
            need(not os.path.lexists(self.path(key)),"stopped or already handled "+key)

    def wait(self,step,clock=time):
        until = clock.monotonic()+1200
        marker = self.path(self.marker(step))
        watch = {}
        while clock.monotonic()<until:
            self.check_open(step)
            try:
                for role in ("AB" if step=="B" else "A"):
                    cfg = self.path(self.run+"/"+role+"/config.json")
                    if role not in watch and cfg.is_file():
                        boot = decode(cfg.read_bytes())["boot"]
                        need(re.fullmatch(role.lower()+"[0-9a-f]{15}",boot),"foreign boot")
                        watch[role] = self.path("komp_remote/"+role+"/"+boot)
                for remote in watch.values():
                    need(not any((remote/key).exists() for key in ("restart","worker.hold.json",
                         "worker.timeout.json","worker.closing.json","worker.title_review.json",
                         "go.quit.json")),"worker stopped while waiting")
                if marker.is_file() and marker.stat().st_size:
                    self.a.copies.clear()
                    return self.snapshot(step)
            except PermissionError:
                # The writer might not have closed the dialog yet. No command has been sent.
                pass
            clock.sleep(.05)
        raise TimeoutError("no decision point "+step)

    def decide(self, snapshot, response, invoke, clock=time):
        step = snapshot["stage"]
        need(response==snapshot["confirm"],"operator did not confirm")
        self.check_open(step)
        self.a.copies.clear()
        need(self.snapshot(step)==snapshot,"session changed while reviewing")
        need(0 <= clock.time_ns()-snapshot["mark_ns"] < 240*NS,"expired decision")
        if step=="second":
            invoke("second",self.name,snapshot["baseline"]["digest"])
        else:
            invoke("approve",self.name,step)
        self.a.copies.clear()
        if step=="second":
            need(self.a.obj(self.decision(step))==dict(run=self.name,baseline=snapshot["baseline"]["digest"],
                 proceed=True),"second decision unconfirmed")
        else:
            need(self.a.text(self.decision(step))==snapshot["current"]["prompt"],"approval unconfirmed")


def history(a,name=OLD):
    view = Watch(a,name,closed=True)
    result = []
    for step in STEPS:
        snapshot = view.snapshot(step)
        issued = view.stamp(view.decision(step))
        if step=="second":
            need(a.obj(view.decision(step))==dict(run=name,baseline=snapshot["baseline"]["digest"],
                 proceed=True),"wrong baseline decision")
        else:
            need(a.text(view.decision(step))==snapshot["current"]["prompt"],"wrong dialog approval")
        need(snapshot["mark_ns"]<=issued,"decision predates request")
        result.append((step,(snapshot["mark_ns"]-snapshot["begin_ns"])/NS,
                       (issued-snapshot["mark_ns"])/NS))
    return result


def operator(a,run):
    view = Watch(a,run)
    need(view.live,"closed archive")
    need(sys.stdin.isatty(),"interactive terminal required for the three operator decisions")
    def invoke(*args):
        subprocess.run([sys.executable,"-B","-I","-X","utf8",str(HERE/"launch20.py"),*args],
                       check=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    for step in STEPS:
        shot = view.wait(step)
        p = shot["current"]["process"]
        elapsed = (shot["mark_ns"]-shot["begin_ns"])/NS
        print(f'+{elapsed:.3f} с · {run} · {p["stand"]} · PID {p["pid"]} · {p["boot"]}',flush=True)
        if step=="second":
            print("Проверь память и допуск B. Контроль A, 30 ответов.",shot["baseline"]["digest"])
        else:
            print("Проверь строку и вопрос в текущей игре.",SLOT,shot["current"]["prompt"],sep="\n")
        response = input("Для подтверждения введи "+shot["confirm"]+" > ")
        view.decide(shot,response,invoke)
        print(f'Решение {step} записано через {(time.time_ns()-shot["mark_ns"])/NS:.3f} с.',flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--operator",metavar="FRESH_PASSIVE_RUN")
    args = cli.parse_args()
    need(sys.flags.isolated and sys.flags.dont_write_bytecode and __debug__,"use -B -I")
    archive = Archive(Path(".work"))
    if args.operator:
        operator(archive,args.operator)
    else:
        for step,elapsed,review in history(archive):
            print(f"d1539f {step} requested +{elapsed:.3f}s operator gap {review:.3f}s")
