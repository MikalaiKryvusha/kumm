"""Replay the Cheydinhal approach. Keep the failed developer return as a control."""
from pathlib import Path
import math
import re

ROOT = Path(__file__).resolve().parents[2] / ".work/komp112"
MEADOW = (96700, 81250)


def population(line):
    actors = {}
    for entry in line.split("|"):
        name,x,y,z,hidden,health = entry.split(",")
        if name in actors or not name.startswith("BP_Sheep"):
            raise ValueError("Invalid actor list")
        actors[name] = (float(x), float(y), float(z), hidden, int(health))
    return actors


def regional(actors):
    # This is a coarse altitude exclusion for bug 190. It does not test ground contact.
    return {name for name,(x,y,z,hidden,hp) in actors.items()
            if math.dist((x,y),MEADOW) < 6500 and 3000 < z < 6300 and hidden == "false" and hp > 0}


def samples(log):
    return [population(s) for s in re.findall(r"^.*? meadow  OK (.*)$",log,re.M)]


def walk(log):
    points, entries = [], []
    inside = False
    for line in log.splitlines():
        p = re.search(r" status  OK .*?L_Tamriel.*?\((-?\d+), (-?\d+), (-?\d+)\)",line)
        if p:
            x,y,z = map(int,p.groups())
            point = (x*.7,-y*.7,z*.7)
            points.append(point)
            here = math.dist(point[:2],MEADOW) < 6500
            if here and not inside:
                entries.append([])
            inside = here
        if inside and " meadow  OK " in line:
            entries[-1].append(regional(population(line.split(" meadow  OK ",1)[1])))
    # Exclude the initial test scene, then identify both walks into the region.
    points = [p for p in points if math.dist(p[:2],MEADOW) < 10000]
    route = [math.dist(p[:2],MEADOW) < 6500 for p in points]
    if len(points)<20 or route[0] or not route[-1] or sum(x!=y for x,y in zip(route,route[1:])) != 3:
        raise ValueError("Approach, leave and return not observed")
    if any(math.dist(a,b)>1100 for a,b in zip(points,points[1:])):
        raise ValueError("Discontinuous route")
    groups = samples(log)
    if len(groups)<6 or len(groups[0])!=6 or any(set(g)!=set(groups[0]) for g in groups):
        raise ValueError("Changed flock identities")
    if any(not 3000<z<6300 or hidden!="false" or hp<=0 for g in groups for x,y,z,hidden,hp in g.values()):
        raise ValueError("Animal missing, dead or outside altitude envelope")
    if len(entries) != 2 or not all(entries):
        raise ValueError("Missing flock observation during a visit")
    if len(entries[0][-1]) != 6 or not 5 <= len(entries[1][-1]) <= 7:
        raise ValueError("Check count and bounds")
    print("walk",len(points),"positions,",len(groups),"samples, inside",len(entries[0][-1]),len(entries[1][-1]))


if __name__=="__main__":
    log = (ROOT / "sheep194c/weather.log").read_text("utf8")
    walk(log)
    previous = (ROOT/"sheep194b/weather.log").read_text("utf8")
    visits = re.split(r"^.*? meadow (go|away|shrine) OK \1$",previous,flags=re.M)
    if visits[1::2] != ["go","away","shrine","go"]:
        raise ValueError("Incomplete travel sequence")
    for kind, body in zip(visits[1::2],visits[2::2]):
        groups = samples(body)
        if not groups:
            raise ValueError("No sample")
        if kind != "go":
            marks = ("BP_RowBoat01_", "BP_AnvilDockStart01_", "BP_CornStalk_") if kind=="away" else (
                "BP_StatueGodJulianos01_", "BP_WayshrineAltarJulianos04_")
            if not all(name in body for name in marks) or " surroundings  OK " not in body:
                raise ValueError("Missing world objects")
        print(kind, "loaded", len(groups[0]), "inside", [len(regional(g)) for g in groups])
    failed = samples(visits[-1])
    if len(failed)<2 or len(failed[0])!=6 or any(set(g)!=set(failed[0]) for g in failed):
        raise ValueError("Missing return samples")
    for group in failed:
        for x,y,z,hidden,hp in group.values():
            if math.dist((x,y),MEADOW)>=6500 or hidden!="false" or hp<=0 or not z<0:
                raise ValueError("Expected live animals at meadow XY with negative Z")
    if len(regional(samples(visits[2])[0]))!=6 or any(regional(g) for g in failed):
        raise ValueError("Altitude control failed")
    lines=log.splitlines()
    initial=next(l for l in lines if " meadow  OK " in l)
    no_visits="\n".join([initial]*6+[l for l in lines if " meadow  OK " not in l])
    for altered in (log.replace(",false,",",true,",1),no_visits):
        try:
            walk(altered)
        except ValueError as exc:
            print("Control rejected",exc)
        else:
            raise ValueError("Invalid walk accepted")
