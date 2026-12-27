"""Independent values for the observed Robber's Glen encounter."""
from pathlib import Path
import re
import sys

def require(ok,where):
    if not ok:
        raise ValueError(where)

def encounter(s):
    subjects=re.findall(r"roll (\d+)\|done uid=- (ff[0-9a-f]{6}) [^|]*? parent=300",s)
    require(len(subjects)==len(set(ref for face,ref in subjects))==12,"expected twelve rolls")
    expected={}
    for face,ref in subjects:
        level=max(1,(300*int(face)+79)//80)
        hp=15*(2*level+3)//5
        mana=20*level
        fatigue=21*(3*level+17)//20
        c,m,t=20+2*level,60+2*level,15+2*level
        expected[ref]=level,[hp,mana,fatigue]+[c]*7+[m]*7+[t]*2+[c]+[t]*4
    return expected

def inspect(s,expected):
    rows=re.findall(r"av (ff\w+) 0001e649 ([0-9,-]+)",s)
    require(len(rows)>=12,"missing modified skills")
    for ref,values in rows:
        require(ref in expected and list(map(int,values.split(",")))==expected[ref][1],(ref,values))
    require({r for r,v in rows}==set(expected),"wrong subjects")
    uids=set()
    for ref,(level,values) in expected.items():
        native=f"actor {ref} base 0001e649 cell 0002ee57 loaded 1 lvl {level} "
        require(native in s,native)
        hp,mp,ft=values[:3]
        uid=re.search(f"uid=(\\d+) ref={ref} level={level} manager={hp}/{hp} game={hp}/15 ",s)
        require(uid and int(uid[1])>0,ref)
        uids.add(uid[1])
        require(f"uid={uid[1]} {ref} level={level} hp={hp}/{hp} " in s,ref)
        require(f"mana={mp}/{mp} fatigue={ft}/{ft} skills={values[3]},{values[10]},{values[17]} " in s,ref)
        require(f"KOMP:actor:{ref}={uid[1]}|124489|{level}|{hp}|{hp}|{mp}|{ft}|" in s,ref)
    require(len(uids)==12,"duplicate UID")
    print("PASS: 12 native references, 12 UIDs, 288 UE values, TES bars and saved rows",sorted(l for l,v in expected.values()))

if __name__=="__main__":
    src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("actor224.txt")
    s=src.read_text("utf8").split(" impden ")[1]
    expected=encounter(s)
    first,rest=s.split("quicksave  OK quicksave")
    reloaded,lowered=rest.split("herolevel 40 OK")
    require("roll " not in rest and "failed " not in s,"unexpected reroll or failure")
    for phase in (first,reloaded,lowered):inspect(phase,expected)
