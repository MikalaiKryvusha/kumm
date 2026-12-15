"""Replay paired creature AV, death-item and reload evidence against the observed game logs."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parents[2] / ".work/komp112"
PROBE = ROOT / "growth200"
INSTALLED = ROOT / "loot201"


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def actors(folder, name):
    text = (folder / (name+".txt")).read_text("utf8")
    require(text.strip().endswith("end"), name)
    rows = re.findall(r"actor (\w+) base (\w+) cell 00005e3d loaded . lvl (\d+)", text)
    return {base: (ref,int(level)) for ref,base,level in rows}


def samples(log):
    result = {}
    for line in log.splitlines():
        if "comparison accept OK" not in line:
            continue
        for label, obj, stats in re.findall(r"(\w+)=(BP_\w+):([\d,-]+)",line):
            result.setdefault(label,(obj,list(map(int,stats.split(",")))))
    return result


def growth():
    log = (PROBE/"weather.log").read_text("utf8")
    first = samples(log)
    levels = (1,9,16,37,255,256,372)
    expected = {}
    for species, start, hp, fatigue in (("wolf",0x6400670c,20,100),("ogre",0x64006c52,26,56)):
        for level, slot in zip(levels,(1,9,16,37,120,121,122),strict=True):
            obj,values = first[species+str(level)]
            require(values[8] == hp*(2*level+3)//5, (obj,values))
            require(values[10] == fatigue*(3*level+17)//20, (obj,values))
            expected[f"{start+slot-1:08x}"] = level
    require(first["ogre16"][1] == first["native"][1], "Original ogre mismatch")
    initial = actors(PROBE,"level1")
    for step, hero in (("level1",1),("level40",40),("level300",300),("reload",300)):
        current = actors(PROBE, step)
        require(current["00000007"] == ("00000014",hero), step)
        require(current["0000c20d"][1] == max(16,hero-3), "control level")
        for key, level in expected.items():
            require(current[key] == initial[key] and current[key][1] == level,(step,key))
    post = log.split(" quicksave  OK")[-1]
    require(post != log and "aimbeast none" in post, "No read after F9")
    saved, = re.findall(r"^([\d:]+) [\d.]+ quicksave  OK", log, re.M)
    observed, = re.findall(r"^([\d:]+) [\d.]+ aimbeast none OK", post, re.M)
    runtime = (PROBE/"runtime.log").read_text("utf8",errors="replace")
    loads = re.findall(r"^\[2026-12-15 ([\d:]+)\.\d+\].*?StatusEffectFix\] after load:",runtime,re.M)
    require(any(saved < time < observed for time in loads), "No load between save and observation")
    response = post.split(" aimbeast none OK ",1)[1]
    response = re.split(r"^\d{2}:\d{2}:\d{2} ",response,maxsplit=1,flags=re.M)[0]
    wolves = sorted(map(int,re.findall(r"BP_Wolf_C_\d+ (\d+) ",response)))
    require(wolves == [20,78,140,302,2052,2054,2988],wolves)
    require("308/308" in log, "HUD")
    print("Probe: 14 refs stable, HP and fatigue match, reload wounds", wolves)
    for label,base in (("wolf372",25),("ogre372",33)):
        actual = first[label][1][11]
        print("Uncorrected probe before skill fix",label,"expected",base+744,"observed",actual)


def loot():
    log = (INSTALLED/"weather.log").read_text("utf8")
    first = samples(log)
    expected = dict(wolf9=84,wolf37=308,ogre9=109,ogre37=400,
                    fighter9=103,fighter37=280,mage9=77,mage37=217)
    for step, pairs in (("actors", {"wolf": ("64006714","64006730"), "ogre": ("64006c5a","64006c76")}),
                        ("bands", {"fighter": ("64002997","640029b3"), "mage": ("64001912","6400192e")})):
        live = actors(INSTALLED,step)
        require(live["00000007"] == ("00000014",1), step)
        for role, bases in pairs.items():
            for base, level in zip(bases, (9,37), strict=True):
                label = role+str(level)
                require(live[base][1]==level and first[label][1][8]==expected[label],label)
    positions = [dict((name, tuple(map(float,xyz.split()))) for name,xyz in
                      re.findall(r"(BP_\w+) ([-.\d]+ [-.\d]+ [-.\d]+)",part.split(" OK ")[0]))
                 for part in log.split(" freeze positions OK ")[1:]]
    require(len(positions)==6,"three movement checks")
    for start, labels in ((0,["dremora"]),(2,list(expected)[:4]),(4,list(expected)[4:])):
        for label in labels:
            name = first[label][0]
            require(math.dist(positions[start][name],positions[start+1][name])<3,name)
    ref,level=actors(INSTALLED,"living")["64000833"]
    require(level==9 and "64000833" not in actors(INSTALLED,"initial"),"spawn")
    for step in ("living","dead","preopen","opened","reopened"):
        require(actors(INSTALLED,step)["64000833"]==(ref,9),step)
        rows=(INSTALLED/(step+".txt")).read_text("utf8").splitlines()
        inv,=[r for r in rows if r.startswith(" inventory "+ref)]
        require("*" in inv and re.findall(r"0001ec8f:(-?\d+)",inv)==([] if step=="living" else ["1"]),inv)
    opens = log.split(" body open OK open")[1:]
    require(len(opens)==2 and "Дремора-кинрив" in opens[0],"body UI")
    for menu in opens:
        require("text_block\tСердце даэдра" in menu.split(" actorproof ")[0],"missing heart")
    for name in ("Шкура волка","Волчье мясо","Зубы огра","Золото"):
        require("text_block\t"+name in log,name)
    print("Installed: 8 health values, 9 stationary targets, death item 0 -> 1 -> 1 -> 1")


def coverage():
    records=json.loads((ROOT/"actors-ec36942f0eac/records.json").read_bytes())
    for tag in ("NPC_","CREA"):
        roles=defaultdict(dict)
        for row in records.values():
            if row["tag"]==tag and row["name"].startswith("KOLS"):
                role,level=row["name"].rsplit("L",1)
                roles[role][int(level)]=row["links"]
        for field in ("CNTO","INAM"):
            counts=Counter()
            for group in roles.values():
                require(set(group)==set(range(1,125)), "missing level")
                choices={tuple(i for t,i in links if t==field) for links in group.values()}
                counts["absent" if choices=={()} else "fixed" if len(choices)==1 else "varies"]+=1
            print(tag, field, dict(counts))


if __name__=="__main__":
    growth()
    loot()
    coverage()
