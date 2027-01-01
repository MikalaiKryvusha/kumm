"""Place and check Bruma gifts against measured walking corridors and the actual grid.

From KUMM run python -B testcases/tools/komp-tree/gift_corridors.py [--write].
Read only the archived master, ground and material probes and walkers.lua replies.
Cells are unordered. The recorder samples each step every 10 cm. Cover each
20 cm cell and bridge gaps between nearby cells without relying on print order.
All horizontal distances here are in UE centimetres.
"""
import argparse
import math
from pathlib import Path
import re

import numpy as np

import grid
import paths

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[2] / ".work"
SPOTS = HERE / "spots"
GATE = 39852, -209596
SOURCES = {"okno": (7, "b1 b2"), "chasovnya": (4, "c1 c2"), "koster": (1, "f1")}
FLOOR = re.compile("Landscape|SnowPile|BrumaLedge|Rock_Dress|Steps")
CELL = math.hypot(10, 10)
WALK, WAY, BRIDGE = 44, 130, 120
PAPER = [(5, 3), (6, 2), (3, 1), (5, 1), (4, 1), (6, 2), (1, 1), (3, 2), (5, 3), (2, 1)]


def traces(folder, files):
    cells = set()
    for key in files.split():
        raw = (folder / f"cells_{key}.txt").read_text("utf8")
        count, text = re.search(r"(\d+) cells ([^\r\n]+)", raw).groups()
        points = {(20*int(i)+10, 20*int(j)+10) for i, j in re.findall(r"(-?\d+),(-?\d+)", text)}
        if not points or len(points) != int(count):
            raise ValueError(f"{key}: incomplete walking evidence")
        cells.update(points)
    # Cover every short chord, including diagonal shortcuts between traces.
    # A vertex without a neighbour still represents a whole occupied cell.
    ordered = sorted(cells)
    lines = [(a, b) for a in ordered for b in ordered
             if a <= b and math.dist(a, b) <= BRIDGE]
    return len(cells), lines


def distances(x, y, lines):
    """Minimum distance to closed segments in the local patch."""
    best = np.full(x.shape, 1000.0**2)
    for (a, b), (u, v) in lines:
        dx, dy = u-a, v-b
        t = np.clip(((x-a)*dx+(y-b)*dy) / max(1, dx*dx+dy*dy), 0, 1)
        np.minimum(best, (x-a-t*dx)**2 + (y-b-t*dy)**2, out=best)
    return np.sqrt(best)


def terrain(folder, number, x, y, z):
    raw = (folder / f"ground_{number}.txt").read_text("utf8")
    names = (folder / f"under_{number}.txt").read_text("utf8")
    origin = r"x from (-?\d+) step (\d+)"
    x0, step = map(int, re.search(origin, raw).groups())
    ids = dict(re.findall(r"([A-Z])=([^ ]+)", names))
    rows = re.findall(r"(-?\d+):([-\d none]+?) \|", raw)
    tags = re.findall(r"(-?\d+):([A-Z]+) ", names)
    if (re.search(origin, names).groups() != re.search(origin, raw).groups()
            or [a for a, _ in rows] != [a for a, _ in tags] or len(rows) < 3):
        raise ValueError("unmatched ground and surface scans")
    level = np.array([[float(t) if t != "none" else np.nan for t in s.split()] for _, s in rows])-z
    blocked = np.array([[not FLOOR.search(ids[t]) for t in s] for _, s in tags])
    if level.shape != blocked.shape:
        raise ValueError("incomplete ground scan")
    y0 = int(rows[0][0])
    if x0 + (level.shape[1]-1)*step/2 != x or y0 + (len(rows)-1)*step/2 != y:
        raise ValueError("scan from another tree")
    bad = [(x0+i*step-x, y0+j*step-y) for j, i in zip(*np.where(blocked | ~np.isfinite(level)))]

    def height(u, v):
        fx, fy = (u+x-x0)/step, (v+y-y0)/step
        i, j = np.floor(fx).astype(int), np.floor(fy).astype(int)
        if i.min()<0 or i.max()+1 >= level.shape[1] or j.min()<0 or j.max()+1 >= len(rows):
            raise ValueError("outside measured ground")
        a, b = fx-i, fy-j
        return (level[j,i]*(1-a)*(1-b) + level[j,i+1]*a*(1-b)
                + level[j+1,i]*(1-a)*b + level[j+1,i+1]*a*b)
    return height, [(p, p) for p in bad]


def plane(height, x, y, r):
    """Fit the slope, then lower the whole base to its lowest measured contact."""
    samples = [(d*math.cos(k*math.pi/8), d*math.sin(k*math.pi/8))
               for d in (r/2, r) for k in range(16)] + [(0, 0)]
    levels = [(a,b,height(x+a,y+b)) for a,b in samples]
    moment = sum(a*a for a,b in samples)
    e = np.round(sum(a*h for a,b,h in levels)/moment, 2)
    s = np.round(sum(b*h for a,b,h in levels)/moment, 2)
    offsets = [h-a*e-b*s for a,b,h in levels]
    low = np.floor(np.minimum.reduce(offsets))
    error = np.maximum.reduce(offsets)-low
    return low, e, s, error


def contact(height, x, y, z, yaw, width, depth, east, south):
    """Sample a tilted base in its local plane as lay() does in main.lua."""
    a,b = np.meshgrid(np.linspace(-width/2,width/2,17), np.linspace(-depth/2,depth/2,17))
    c,s = math.cos(math.radians(yaw)),math.sin(math.radians(yaw))
    u,v = a*c-b*s,b*c+a*s
    norm = math.sqrt(1+east**2+south**2)
    rise = (u*east+v*south)/norm
    error = z+rise-height(x+u-east*rise/(1+norm), y+v-south*rise/(1+norm))
    if not -5 <= error.min() <= 0 or not error.max() <= .25:
        raise ValueError(f"unsupported or buried base at {x},{y}")


def site(row, points, ways):
    name, ux, uy, uz, _, cuts, file = row
    x, y, z = map(int, (ux, uy, uz))
    ray, logs = SOURCES[name]
    height, walls = terrain(WORK/"coord63", ray, x, y, z)
    count, lines = traces(WORK/"coord64", logs)
    off = {(0x30413, int(i)) for i in cuts.split(",")}
    roads = [((a[0]-x,a[1]-y),(b[0]-x,b[1]-y)) for i,a in points.items() if i not in off
             for j in ways[i] if j>i and j not in off for b in [points[j]] if paths.far((x,y),a,b)<850]
    xx, yy = np.meshgrid(np.arange(-325,326,5), np.arange(-325,326,5))
    d = np.hypot(xx,yy)
    band = (d>=126) & (d<=325)
    xx, yy, d = xx[band], yy[band], d[band]
    # Join cell centres only after first filtering against every measured cell.
    room = np.minimum(distances(xx,yy,roads)-WAY, distances(xx,yy,walls)-20)
    room = np.minimum(room, distances(xx,yy,[(a,b) for a,b in lines if a==b])-WALK-CELL)
    valid = room >= 17
    xx, yy, d, room = (v[valid] for v in (xx, yy, d, room))
    room = np.minimum(room, distances(xx,yy,lines)-WALK-CELL)
    angle = math.atan2(GATE[1]-y, GATE[0]-x)
    front = xx*math.cos(angle)+yy*math.sin(angle)
    # The walk uses the opening chest, not the trunk, as its centre.
    # Leave margin for the model origin's shift along the tilted normal.
    nearby = [(i,p) for i,p in points.items() if i not in off and math.dist((x,y),p[:2]) < 1050]
    def observers(u, v, w):
        n = np.zeros_like(u)
        for i,p in nearby:
            horizontal = np.hypot(x+u-p[0],y+v-p[1])
            if not 400 <= math.dist((x,y),p[:2]) <= 900:
                n[horizontal <= 450*paths.K+5] = -100
            elif set(ways[i])-off:
                n[np.hypot(horizontal,z+w-p[2]) < 450*paths.K-5] += 1
        return n

    low, e, s, err = plane(height,xx,yy,54)
    tilt = np.hypot(e,s)
    rise = 26*.75 / np.sqrt(1+tilt**2)
    enough = observers(xx-e*rise,yy-s*rise,low+rise) >= 4
    safe = (d>184) & (room>=55+40*tilt) & (low<=45) & (err<=5) & (tilt<=.5) & (front>d*.4) & enough
    if not safe.any():
        raise ValueError(f"{name}: no safe chest position, best room {room[enough].max()}")
    best = np.where(safe,front-1.6*tilt*100-err*6+np.minimum(room,90)*.6, -np.inf).argmax()
    chest = (int(xx[best]),int(yy[best]),int(low[best]),0,.75,float(e[best]),float(s[best]))
    gx,gy = chest[:2]
    print(name,count,"cells",len(lines)-count,"chords, chest",chest,"slope",round(tilt[best],3),
          "clearance budget",int(room[best]),"candidate floor",len(xx))
    # A disk at the foot encloses every rotated corner at the top as
    # well, including the offset along the normal and the ribbon edges.
    taken = [(gx,gy,55+40*tilt[best])]
    chests = [("upper",chest)]
    boxes = []

    forward = math.atan2(GATE[1]-y-gy,GATE[0]-x-gx)
    towards = (xx-gx)*math.cos(forward)+(yy-gy)*math.sin(forward)
    side = np.abs((yy-gy)*math.cos(forward)-(xx-gx)*math.sin(forward))
    rng = np.random.default_rng(1233)
    small = [(42,36,28,2,"jewel"), (54,42,36,1,""), (40,34,25,3,""),
             (32,26,23,3,""), (27,24,19,6,""), (24,20,16,12,"")]
    large = [(66,51,43,4,""), (46,37,29,6,""), (40,34,26,2,"jewel"),
             (36,30,24,7,""), (29,25,20,8,""), (26,22,17,4,"")]
    for w,h,tall,number,kind in (large if name=="koster" else small):
        r = 36 if kind else math.ceil(math.hypot(w,h)*.51)+1
        low, e, s, err = plane(height,xx,yy,r)
        tilt = np.hypot(e,s)
        radii = r + np.ceil((tall+10)*tilt*.5 + 1)
        shift = (tall+10)*.5 / np.sqrt(1+tilt**2)
        cx,cy = xx-e*shift, yy-s*shift
        ok = (low<=45) & (tilt<=.48) & (err<=4.5) & (d<=322)
        ok &= ((towards+radii+shift*tilt < -30) | (side > radii+63+shift*tilt)) & (room>=radii+shift*tilt)
        for _ in range(number):
            remaining = np.minimum.reduce([np.hypot(cx-a,cy-b)-br-1 for a,b,br in taken])
            safe = ok & (remaining>=radii)
            if not safe.any():
                break
            # Favour loose clusters along the hem over a neat circular row.
            score = (-np.minimum(remaining-radii,12)*.9 - err*2 - abs(d-232)*.03
                     + rng.random(len(xx))*29)
            j = np.where(safe,score,-np.inf).argmax()
            u,v = int(xx[j]),int(yy[j])
            taken.append((cx[j],cy[j],radii[j]))
            foot = (u,v,int(low[j]),int(rng.integers(-45,46)))
            slope = (float(e[j]),float(s[j]))
            if kind:
                chests.append((kind, (*foot,1.5,*slope)))
            else:
                near = {b[7] for b in boxes if math.hypot(u-b[0],v-b[1])<92}
                paper = next((p for p in PAPER if p[0] not in near),PAPER[len(boxes)%len(PAPER)])
                boxes.append((*foot,w,h,tall,*paper,*slope))
    print("boxes",len(boxes),"chests",len(chests),"quarters", [sum((math.degrees(math.atan2(b[1],b[0]))%360)//90==i for b in boxes) for i in range(4)])

    if len(boxes)<14 or len(chests)!=3:
        raise ValueError(f"{name}: not enough visible presents")
    for b in boxes:
        contact(height,*b[:6],*b[-2:])
    for kind,b in chests:
        if kind=="upper":
            contact(height,*b[:3],round(math.degrees(forward))-90,129*b[4],64*b[4],*b[-2:])
        else:
            contact(height,*b[:4],46,46,*b[-2:])
    # Independent scalar projection for every segment after quantizing positions.
    def gap(segments):
        return min((paths.far((a,b),i,j)-r for a,b,r in taken for i,j in segments),default=1000)
    corridor, street, fixed = gap(lines)-CELL, gap(roads), gap(walls)
    between = min(math.hypot(u-a,v-b)-r-size for n,(a,b,r) in enumerate(taken)
                  for u,v,size in taken[:n])
    approach = min(paths.far((a,b),(gx,gy),(GATE[0]-x,GATE[1]-y))-r for a,b,r in taken[1:])
    if corridor<WALK or street<WAY or fixed<20 or between<1 or approach<18:
        raise ValueError((name,corridor,street,fixed,between,approach))
    print(f"{name}: walked {corridor:.2f} cm, paths {street:.2f}, walls {fixed:.2f}, "
          f"between {between:.2f}, to gate {approach:.2f}")
    def numbers(values):
        return ", ".join(str(t) for t in values)
    rows = [f"-- Written by testcases/tools/komp-tree/gift_corridors.py of KUMM for {x} {y}, do not edit.",
            "local BOXES = {"]
    rows.extend("  {"+numbers(b)+"}," for b in boxes)
    rows.extend(["}","-- mesh, x, y, height, turn, scale, rise to x, to y","local CHESTS = {"])
    rows.extend('  {"'+kind+'", '+numbers(data)+"}," for kind,data in chests)
    rows.append("}")
    return SPOTS/file, "\n".join(rows)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--esm",type=Path,default=WORK/"coord50/stock/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
    args = parser.parse_args()
    paths.ESM = args.esm
    points,ways = grid.town()
    rows = (SPOTS/"spots.txt").read_text("utf8").splitlines()
    reports = [site(row.split(),points,ways) for row in rows if row.strip() and not row.startswith("#")]
    if args.write:
        for path,body in reports:
            path.write_text(body,encoding="utf8",newline="\n")
    elif any(path.read_text("utf8") != body for path,body in reports):
        raise ValueError("the saved tables do not match the measured layout")


if __name__=="__main__":
    main()
