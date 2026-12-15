"""Check the game captures independently of the generator and its formulas."""
from pathlib import Path
import re

root=Path(__file__).resolve().parent
def require(value,why):
    if not value:
        raise ValueError(why)

def verify(run,cold,expected,control=True):
    ids=re.findall(r"placeAtMe 0006E912: made ([0-9A-F]+)",run)
    ids=[v.lower() for v in ids]
    require(len(ids)==len(set(ids))==len(expected),"birth count")
    for session in [run]+([cold] if cold else []):
        require("Actor::GetLevel: installed" in session and "failed" not in session,"hook or manager error")
        require("freeze off OK" in session and "quit  OK quit" in session and session.endswith("exit 0\n"),"exit")
    before,after=run.split("quicksave  OK quicksave")
    initial,wounded=before.split("cast  OK sent")
    require("HUD %d/%d"%(expected[0][1],expected[0][1]) in initial,"HUD before")
    if cold:
        require(run.splitlines()[0]!=cold.splitlines()[0] and "placeAtMe" not in cold,"cold boot")
        require(re.search("OK selftest (\\w+)",run)[1]!=re.search("OK selftest (\\w+)",cold)[1],"same session")
    for index,(level,hp) in enumerate(expected):
        uid=index+1
        ref=ids[index]
        start=f"uid={uid} {ref} level={level} hp={hp}/{hp} scripts={hp-20} damage=0 changed={hp-20} "
        require(initial.count(start)==1,start)
        current=hp-(6 if index==0 else 0)
        native=f"actor {ref} base 0006e912 cell 00005e3d loaded 1 lvl {level} "
        mirrored=f"uid={uid} ref={ref} level={level} manager={current}/{hp} game={current}/20 "
        observed=f"uid={uid} {ref} level={level} hp={current}/{hp} scripts={hp-20} damage={current-hp} changed=0 "
        for phase in [wounded,after]+([cold] if cold else []):
            for token in [native,mirrored,observed]:
                require(token in phase,token)
        for restored in [after]+([cold] if cold else []):
            require("save event: loaded" in restored and f"pair {ref} {uid}" in restored,"missing restore")
            require(not re.search(r"changed=(?!0 )",restored),"bonus repeated")
            require(f"HUD {current}/{hp}\n" in restored,"HUD after load")
    require(f"HUD {expected[0][1]-6}/{expected[0][1]}\n" in wounded,"wound")
    if control:
        ref=re.search(r"uid=- (\w+) level=1 hp=20/20",wounded)[1]
        for phase in (wounded,after,cold):
            require(f"uid=- {ref} level=1 hp=20/20 scripts=0 damage=0 changed=0 " in phase,"control")
            require(f"actor {ref} base 0006e912 cell 00005e3d loaded 1 lvl 1 " in phase,"control level")

def read(name):
    return (root/(name+".txt")).read_text(encoding="utf8")

def verify_gap(run):
    require(run.count("placeAtMe 0006E912: made")==1 and run.endswith("exit 0\n"),"one placement")
    row="KOMP:actor:ff000829=1|452882|9|84|84|0|220|43|23|43|4278192169|84"
    missing="KOMP:actor:ff000829=missing"
    native="actor ff000829 base 0006e912 cell 00005e3d loaded 1 lvl "
    restored="uid=1 ff000829 level=9 hp=84/84 scripts=64 damage=0 changed=0 "
    for token in ("birth gap OK held","busy pair",missing,"uid=0 ref=ff000829",native+"9 ",
                  "quicksave  OK quicksave",row,"events  OK busy","save event: loaded",row,restored,
                  native+"9 ","HUD 84/84","releasebinding  OK retired",missing,native+"1 ",
                  "save event: loaded",row,restored,native+"9 ","quit  OK quit"):
        before,found,run=run.partition(token)
        require(found,token)

if __name__=="__main__":
    first,cold=read("actor217b"),read("actor217c")
    pair=[(9,84),(37,308)]
    verify(first,cold,pair)
    for old,new in (("level=9 ","level=1 "),("changed=0 ","changed=64 "),("HUD 78/84","HUD 84/84"),("lvl 37 ","lvl 1 "),("20/20 scripts","78/84 scripts")):
        try:
            verify(first,cold.replace(old,new),pair)
        except ValueError:
            continue
        raise AssertionError(old)
    print("PASS 217: two SDK births, native levels, HUD, wound, control, F9, cold load, five mutations rejected")
    high=read("actor218")
    limits=[(372,2988),(255,2052),(256,2060),(32767,262148)]
    verify(high,None,limits,False)
    for level,hp in limits:
        require(f"HUD {hp}/{hp}\n" in high.split("cast  OK sent")[0],"HUD before hit")
        try:
            verify(high.replace(f"lvl {level} ", "lvl 1 "),None,limits,False)
        except ValueError:
            continue
        raise AssertionError(level)
    print("PASS 218: 372, 255, 256, 32767, four HUDs, F9 and wound, four mutations rejected")
    gap=read("actor219")
    verify_gap(gap)
    for item in ("savedrow  OK KOMP:actor:ff000829=1","releasebinding  OK retired","events  OK busy"):
        try:
            verify_gap(gap.replace(item,"absent"))
        except ValueError:
            continue
        raise AssertionError(item)
    print("PASS 219: save before attach, two F9s, release, three mutations rejected")
    timing=read("actor220")
    verify(first,timing,pair)
    restored=timing.split("save event: loaded")
    require(len(restored)==3,"two loads")
    for phase in restored[1:]:
        begin,visible=phase.split("|visible")
        for token in ("|begin|","uid=1 ff000829 level=9 hp=78/84","uid=2 ff00082a level=37 hp=308/308"):
            require(token in begin,token)
        for token in ("HUD 78/84","HUD 308/308","uid=- ff000830 level=1 hp=20/20"):
            require(token in visible,token)
    print("PASS 220: native restoration before fade end on cold load and F9")
    rollback=read("actor221b")
    for token in ("sequence  OK empty","sequence  OK 2","uid=2 ff00082a level=37 hp=308/308",
                  "keys of mods taken out of the map before the load: 3","sequence  OK empty",
                  "uid=- ff00082a level=1 hp=20/20 scripts=0","birth gap OK held uid=1",
                  "conflict inject OK KOMP:actor:ff00082a=occupied","no file is written for it",
                  "conflict remove OK KOMP:actor:ff00082a=missing","quicksave  OK quicksave",
                  "savedrow  OK KOMP:actor:ff00082a=1|452882|9|84|84","events  OK busy",
                  "keys of mods taken out of the map before the load: 2","sequence  OK 1",
                  "uid=1 ff00082a level=9 hp=84/84 scripts=64 damage=0 changed=0","HUD 84/84","exit 0"):
        before,found,rollback=rollback.partition(token)
        require(found,token)
    print("PASS 221: slot rollback, reused ID, rejected save, retry and restored UID")
    retry=read("actor222")
    require(retry.count("placeAtMe 0006E912: made")==1 and retry.count("birth waiting for storage")==1,"one birth and notice")
    require(retry.count("no file is written for it")==2,"both attempts refused")
    for token in ("conflict inject OK","no file is written for it","deliver  OK delivered",
                  "busy failed uid=1 birth waiting for storage","no file is written for it",
                  "conflict remove OK","uid=1 ff000829 level=9 hp=84/84 scripts=64 damage=0 changed=64",
                  "manager=84/84 game=84/20","quicksave  OK quicksave","save event: loaded",
                  "uid=1 ff000829 level=9 hp=84/84 scripts=64 damage=0 changed=0",
                  "actor ff000829 base 0006e912 cell 00005e3d loaded 1 lvl 9 ","HUD 84/84","exit 0"):
        before,found,retry=retry.partition(token)
        require(found,token)
    print("PASS 222: blocked live delivery, two refusals, one attachment, F9")
