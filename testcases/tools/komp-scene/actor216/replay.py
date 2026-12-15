"""Verify the committed observation excerpts, without a game or the original scratch directory."""
from pathlib import Path
import re
import sys


def verify(lines,cold):
    starts=[]
    for run in (lines,cold):
        boot=re.fullmatch(r"[0-9:]{8} start pid=(\d+) session=([0-9a-f]{16})",run[0])
        if not boot or not run[-1].endswith(" pid="+boot[1]+" exit 0"):
            raise ValueError("unverified game process")
        starts.append(boot.groups())
    times=[row[:8] for row in lines+cold]
    if times!=sorted(times) or lines[-1][:8]>=cold[0][:8] or any(x==y for x,y in zip(*starts)):
        raise ValueError("expected two distinct ordered sessions")
    def sequence(rows, checks):
        it=iter(rows)
        for text in checks:
            if not any(text in row for row in it):
                raise ValueError(f"missing or out of order: {text}")
    first="ff000829 1=78/84 cur=78|ff00082a 2=308/308 cur=308|ff000830 control cur=20"
    wounded="ff000829 current=78.0 max=84.0 scripts=64.0 damage=-6.0 changed=0.0 scene=78.0/84.0 level=1"
    healthy="ff00082a current=308.0 max=308.0 scripts=288.0 damage=0.0 changed=0.0 scene=308.0/308.0 level=1"
    sequence(lines,[
        "created uid=1 level=9 hp=84/84","paired 1 ff000829",
        "ff000829 current=20.0 max=20.0 scripts=0.0",
        "ff000829 current=84.0 max=84.0 scripts=64.0 damage=0.0 changed=64.0 scene=84.0/84.0 level=1",
        "created uid=2 level=37 hp=308/308","paired 2 ff00082a",
        "ff00082a current=20.0 max=20.0 scripts=0.0",
        "ff00082a current=308.0 max=308.0 scripts=288.0 damage=0.0 changed=288.0 scene=308.0/308.0 level=1",
        "HUD 84/84","cast  OK sent","HUD 78/84",wounded,healthy,
        wounded+" manager=78/84",healthy+" manager=308/308",first,"quicksave  OK","after load",
        first,wounded,healthy,"HUD 78/84","HUD 308/308","quit  OK"])
    sequence(cold,["after load",first,"HUD 308/308","HUD 78/84","quit  OK"])
    if sum(" publish write" in l for l in lines)!=2 or any(" publish " in l for l in cold):
        raise ValueError("unexpected SDK write or cold request")


if __name__=="__main__":
    d=Path(__file__).parent
    a,b=[(d/(name+".txt")).read_text("utf8").splitlines() for name in ("actor216","actor216b")]
    verify(a,b)
    for left,right in (([x.replace("max=84.0","max=20.0") for x in a],b),
                       (a,[x for x in b if "HUD 78/84" not in x]),
                       (a,b[:-1]+[b[-1][:8]+" unexpected publish write1",b[-1]]),
                       (a,[b[0],a[-2],*b[1:]])):
        try:verify(left,right)
        except ValueError:continue
        sys.exit("invalid trace accepted")
    print("PASS: SDK + HUD, Flare 84 -> 78, other 308, control 20, F9, cold load, four mutations rejected")
