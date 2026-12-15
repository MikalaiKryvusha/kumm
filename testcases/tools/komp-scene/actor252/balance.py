"""Deterministic conformance test of the manager against the specified formula."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import ceil
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]


def require(ok, label):
    if not ok:
        raise ValueError(label)


def census():
    path=ROOT/".work/komp112/actor264/balance.exe"
    output=subprocess.run([str(path)],check=True,text=True,capture_output=True)
    by_level=defaultdict(dict)
    for line in output.stdout.splitlines():
        h,f,v=line.split()
        hero,face=int(h),int(f)
        require(0<=face<100 and face not in by_level[hero],"face")
        level=max(1,ceil(Fraction(hero*face,80)))
        require(v==(str(level) if level<=32767 else "overflow"),"decision")
        by_level[hero][face]=level if level<=32767 else None
    require(set(by_level)=={1,2,10,15,40,50,79,80,81,100,300,301,26478,26479,32767},"levels")
    for hero,faces in by_level.items():
        require(len(faces)==100,"missing face")
        # R is uniform on 0..99. The mass above the design threshold
        # (including equality) is independent of rounding and sample size.
        unrounded=[Fraction(hero*f,80) for f in faces]
        require(sum(x<hero for x in unrounded)==80 and
                sum(x>=hero for x in unrounded)==20 and
                sum(unrounded)/100==Fraction(99*hero,160),"four fifths")
        counts=Counter("refused" if v is None else "below" if v<hero else
                       "above" if v>hero else "equal" for v in faces.values())
        below=0 if hero==1 else 1+(80*(hero-1))//hero
        refused=max(0,99-(32767*80)//hero)
        require([counts[k] for k in ("below","equal","above","refused")]==
                [below,81-below,19-refused,refused],"distribution")
        if not refused:
            mean=Fraction(sum(faces.values()),100)
            # Tail sum: E[L] = 1 + sum Pr[L > k] for positive integer k.
            maximum=ceil(Fraction(99*hero,80))
            require(mean==1+Fraction(sum(99-(80*k)//hero for k in range(1,maximum)),100),"mean")
            if hero in (40,300):
                require(mean=={40:Fraction(2501,100),300:Fraction(18601,100)}[hero],"reference mean")
        print(hero,counts,"mean",mean if not refused else "blocked")
    require(by_level[26478][99]==32767 and by_level[26479][99] is None,"last face")


if __name__=="__main__":
    census()
