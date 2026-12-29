"""Compare two passive readings of a single Rumare body against PA_Skeleton.

[TESTED: 2026-12-29 · d1537repeat pairs 010/011, 014/015, 024/025, 030/031,
testcases/reports/2026-12-29_coord37.md]
Pass a local PA_Skeleton.uasset from retoc to-legacy, followed by two .out
files. The neighboring .uexp and the run51 mapping must be present. No
game process, save file or remote channel is opened by this reader.
"""
from pathlib import Path
import math
import struct
import re
import sys
import json

import komp_cooked_read as cooked

HEADER = {"000C49BA":"0001E58D","000C4A64":"0001E798","000C46A5":"0001E798"}
SLOTS = (*range(38),39)


def need(ok,why):
    if not ok:
        raise ValueError(why)


def vector(v):
    if v is None or v==0:
        return (0.,0.,0.)
    xyz=tuple(map(float,v))
    need(len(xyz)==3 and all(math.isfinite(x) and abs(x)<1e7 for x in xyz),"invalid vector")
    return xyz


def load_setup(path):
    exports=list(cooked.exports(path))
    obj={n:body for _,n,body,ok in exports if ok}
    need(len(exports)==len(obj)==81,"asset export")
    pa=obj["PA_Skeleton"]
    bodies=[obj[n] for n in pa["SkeletalBodySetups"]]
    names=[b["BoneName"] for b in bodies]
    need(len(set(names))==len(names)==40 and names[38]=="GAME_Root","body layout")
    center={}
    for j in SLOTS:
        shape,=[e for group in bodies[j]["AggGeom"].values() for e in group]
        center[j]=vector(shape.get("Center"))
    links={}
    for j,n in enumerate(pa["ConstraintSetup"]):
        c=obj[n]["DefaultInstance"]
        u,v=((names.index(c["ConstraintBone"+i]), vector(c.get("Pos"+i))) for i in ("1","2"))
        if j==38:
            need((u[0],v[0])==(0,38),"kinematic link")
        else:
            need(u[0] in SLOTS and v[0] in SLOTS,"unexpected endpoint")
            links[j]=(u,v)
    need(tuple(links)==SLOTS and links[33][0][0]==1 and links[33][1][0]==0,"links")
    return names,center,links


def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def rotate(angles,v):
    """UE Rotator fields in degrees. Apply Rx(-Roll), Ry(-Pitch), then Rz(Yaw)."""
    pitch,yaw,roll=map(math.radians,angles)
    x,y,z=v
    cr,sr=math.cos(roll),math.sin(roll)
    y,z=cr*y+sr*z,-sr*y+cr*z
    cp,sp=math.cos(pitch),math.sin(pitch)
    x,z=cp*x-sp*z,sp*x+cp*z
    cy,sy=math.cos(yaw),math.sin(yaw)
    return cy*x-sy*y,sy*x+cy*y,z


def parse(raw):
    s=raw.strip().lstrip("\ufeff")
    if s.startswith('"'):
        s=json.loads(s)
    f=s.removeprefix("OK ").split("|")
    need(len(f)==47 and f[0]=="J37" and HEADER.get(f[1])==f[2],"status or identity")
    for t,count in zip(f[3:5],(3,5)):
        handles=t.split(":")
        need(len(handles)==count and all(re.fullmatch(r"[1-9]\d*",x) for x in handles),"invalid handles")
    pivot,hero,mesh=[vector(v.split(",")) for v in f[5:8]]
    rows={}
    for j,line in zip(SLOTS,f[8:],strict=True):
        tokens=line.split(",")
        need(len(tokens)==11 and all(re.fullmatch(r"-?\d{1,10}",x) for x in tokens),"malformed body")
        k,sim,*values=map(int,tokens)
        need(k==j and sim in (0,1),"index or sim")
        delta,rot,com=(vector(x/100 for x in values[off:off+3]) for off in (0,3,6))
        need(max(map(abs,rot))<=360.01,"invalid rotation")
        position=add(pivot,delta)
        rows[j]=(position,rot,add(position,com),sim)
    return tuple(f[1:5]),pivot,hero,mesh,rows


def analyze(obs, centers, links):
    """Compute each joint endpoint from its own socket and local offset."""
    ident,pivot,hero,mesh,rows=obs
    root=rows[0][2]
    p={j:sub(r[0],root) for j,r in rows.items()}
    center_errors={j:math.dist(sub(r[2],r[0]),rotate(r[1],centers[j])) for j,r in rows.items()}
    def point(b,v):
        return add(p[b],rotate(rows[b][1],v))
    errors={}
    lengths={}
    flags=[]
    for j,(a,b) in links.items():
        errors[j]=math.dist(point(*a),point(*b))
        lengths[j]=math.dist(p[a[0]],p[b[0]])
        if errors[j]>2:
            flags.append("joint:"+str(j))
    for j in SLOTS:
        if not rows[j][3]:
            flags.append("inactive:"+str(j))
        if center_errors[j]>1:
            flags.append("COM:"+str(j))
    if math.dist(pivot,mesh)>10:
        flags.append("mesh-pivot")
    return errors,lengths,center_errors,flags


def paired(a,b):
    need(a[0]==b[0],"world, actor, reference, mesh or other binding changed")
    deltas={j:max(math.dist(a[4][j][k],b[4][j][k]) for k in (0,2)) for j in SLOTS}
    return max(max(deltas.values()),math.dist(a[1],b[1]),math.dist(a[3],b[3])),math.dist(a[2],b[2])


def report(raw, centers, links):
    obs=parse(raw)
    errors,lengths,offsets,flags=analyze(obs, centers, links)
    worst=max(errors,key=errors.get)
    c=max(offsets,key=offsets.get)
    print(obs[0][0],"pelvis 33 length/gap cm",round(lengths[33],3),round(errors[33],3),
          "max joint",worst,round(errors[worst],3),"max COM error",c,round(offsets[c],3),
          "REVIEW" if flags else "compact",*flags)
    return obs,flags


def main():
    need(len(sys.argv)==4, "usage: komp_rumare_joints.py PA_Skeleton.uasset first.out second.out")
    _,centers,links=load_setup(Path(sys.argv[1]))
    a,b=map(Path,sys.argv[2:])
    need(a.parent.resolve()==b.parent.resolve() and not a.samefile(b), "distinct files in one run required")
    start=b.with_suffix(".intent")
    need(start.stat().st_mtime-a.stat().st_mtime>=2, "short interval")
    need(start.stat().st_mtime<=b.stat().st_mtime,"reversed reply")
    observations=[report(p.read_text(encoding="utf-8-sig"), centers, links) for p in (a,b)]
    flagged=any(reasons for _,reasons in observations)
    movement,hero=paired(*(obs for obs,_ in observations))
    print("max motion cm",round(movement,3),"hero",round(hero,3))
    flagged |= movement>1 or hero>2
    print("Geometry screen only. Independently verify interval, source and camera.")
    return int(flagged)


if __name__=="__main__":
    try:
        sys.exit(main())
    except (struct.error,OSError,ValueError,TypeError,KeyError,IndexError,AttributeError) as error:
        print("HOLD",error)
        sys.exit(2)
