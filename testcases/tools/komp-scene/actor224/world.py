"""Replay paired references and all 21 modified skills, before and after reload."""
from pathlib import Path
import re
import sys
import hashlib

HERE=Path(__file__).resolve().parent
WORK=HERE.parents[3]/".work"/"komp112"
TRIALS={
    "actor225":("0001e649","0002ee57",12,300,"e40ec991727baae5509387db31105d1b9a00559919af6ef267afdd37f576dbbc"),
    "actor226":("00025314","0002fe34",5,15,"c1077673cdc8a1c350e5f9853fcc752ba9603c3cd215282972496fad2e78857d")
}

def require(ok,detail):
    if not ok: raise ValueError(detail)

def extract(name):
    d=WORK/name
    lines=[]
    for line in (d/"runtime.log").read_text("utf8",errors="replace").splitlines():
        if "[KOMP creatures]" in line or "StatusEffectFix] after load:" in line:
            lines.append(line[12:20]+" "+line.split("[Lua] ")[-1])
    for line in (d/"weather.log").read_text("utf8").splitlines():
        if re.match(r"\d\d:\d\d:\d\d ",line):
            t=line[:8]
            if re.search(r" (monsters|sequence|actorproof|herolevel|impden|ratden|quicksave|freeze|quit|selftest) ",line):
                lines.append(line)
        elif re.fullmatch(r"[a-f0-9]{8} [a-f0-9]{8} .+",line) or re.match("actor [a-f0-9]{8} base (0001e649|00025314) ",line):
            lines.append(t+" "+line)
    lines.sort(key=lambda s:s[:8])
    return "\n".join([*lines,"slot "+hashlib.sha256((d/"test_quicksave.sav").read_bytes()).hexdigest(),(d/"exit.txt").read_text().strip()])+"\n"

def examine(name,text):
    base,cell,count,parent,digest=TRIALS[name]
    require(text.count("[KOMP creatures]")==1 and "[KOMP creatures] ready" in text,"startup or manager error")
    require("slot "+digest in text and text.endswith("exit 0\n"),"wrong test slot or exit")
    entry,after=text.split("quicksave  OK quicksave")
    require("StatusEffectFix] after load:" in after,"no completed reload")
    require("sequence  OK 1\n" in entry and f"sequence  OK {count+1}\n" in after,"sequence")
    before=entry.split("ratden  OK" if name=="actor226" else "impden  OK")[1]
    require(re.search(rf"actor 00000014 .*cell {cell} loaded 0 lvl {parent} ",before),"wrong parent")
    if name=="actor226":
        require("herolevel 40 OK" in before and f"cell {cell} loaded 0 lvl 40 " in after,"no growth")
    expected={}
    for phase in (before,after):
        matches=re.findall(rf"(\w{{8}}) {base} ([\d|]+) ([0-9,]+) \d+",phase)
        seen=set()
        for ref,raw,observed in matches:
            row=list(map(int,raw.split("|")))
            uid,species,l,hp,maximum,mp,ft,c,m,t,stored,eff=row
            require(stored==int(ref,16) and species==int(base,16),"identity")
            require(l in {max(1,(parent*d+79)//80) for d in range(100)},("roll",ref,l))
            if name=="actor225":
                stats=(15*(2*l+3)//5,20*l,21*(3*l+17)//20,20+2*l,60+2*l,15+2*l)
            else:
                stats=(4*(2*l+3)//5,0,60*(3*l+17)//20,18+2*l,48+2*l,18+2*l)
            require((hp,mp,ft,c,m,t)==stats and hp==maximum==eff,("profile",ref,row))
            require(list(map(int,observed.split(",")))==[hp,mp,ft]+[c]*7+[m]*7+[t]*2+[c]+[t]*4,("AVs",ref))
            require(f"actor {ref} base {base} cell {cell} loaded 1 lvl {l} " in phase,("getter",ref))
            if ref in expected:
                require(expected[ref]==raw,("changed",ref))
            else:
                require(phase is before,"new subject")
                expected[ref]=raw
            seen.add(ref)
        require(len(seen)==count and seen==set(expected),("count",seen))
    require(len({v.split("|")[0] for v in expected.values()})==count,"duplicate UID")
    if name=="actor226":
        require(set(expected)=={f"{n:08x}" for n in range(0x65060,0x65065)},"direct placements")
    return [int(expected[k].split("|")[2]) for k in sorted(expected)]

if __name__=="__main__":
    for name in TRIALS:
        path=HERE/(name+".txt")
        if "--extract" in sys.argv:path.write_text(extract(name),encoding="utf8")
        text=path.read_text("utf8")
        print(name,examine(name,text))
        for bad in (text.replace("StatusEffectFix] after load:","missing"),text.replace("exit 0","exit 3"),
                    re.sub(r"(actor \w+ base \w+ cell \w+ loaded 1 lvl )\d+",r"\g<1>0",text)):
            try:examine(name,bad)
            except ValueError:continue
            raise ValueError("missed mutation")
        print("PASS: direct game readings, 24 values per actor, F9, three mutations rejected")
