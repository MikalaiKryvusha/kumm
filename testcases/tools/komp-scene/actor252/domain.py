"""Inventory every possible LVLC leaf, without selecting or constructing a life."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import runpy
from struct import unpack, pack, iter_unpack, unpack_from

SCENE = Path(__file__).resolve().parents[1]
JOURNALS = SCENE.parents[2]/".work/komp112"
source = runpy.run_path(str(SCENE/"actor229/source.py"))
require = source["require"]
POINTS = (SCENE/"actor238/points.txt").read_bytes().replace(b"\r\n",b"\n")
PIN = "68748806673f843a70fc555ff782d4bbb64835bcba8b0ccf8023ffb17506e600"


def read():
    originals = {}
    records,bad = source["read_records"](all_actors=True,extra_kinds=(b"ENCH",b"LVLC",b"GMST"),
                                         originals=originals)
    return records,bad,originals


def graph(records,bad,points=POINTS,*,expected=PIN,without_flags=frozenset()):
    pairs = [(int(a,16),int(b,16)) for a,b,*_ in (line.split() for line in points.splitlines())]
    require(pairs and len(dict(pairs))==len(pairs) and all(a and b for a,b in pairs),"point identity")
    lists = {}
    leaves = {}

    def visit(fid,stack):
        require((fid&0xffffff) not in bad,"ambiguous form")
        require(fid in records,"missing form")
        tag,rows,mapping=records[fid]
        if tag in (b"CREA",b"NPC_"):
            return frozenset([fid])
        require(tag==b"LVLC","unexpected encounter type")
        require(fid not in stack,"recursive list")
        if fid in leaves:
            return leaves[fid]
        targets=set()
        ordered=[]
        for field in (b"LVLD",b"LVLF"):
            # Some stock lists omit LVLF. Preserve absence in the signed
            # graph; TES remains the only interpreter of selection flags.
            shape=[] if field==b"LVLF" and fid in without_flags else [1]
            require([len(v) for k,v in rows if k==field]==shape,"missing selection rule")
        for key,value in rows:
            if key==b"EDID":
                continue
            if key==b"LVLO":
                level,local,count=unpack("<H2xIH2x",value)
                require(count and local,"invalid entry")
                target=mapping.resolve(local)
                value=pack("<HIH",level,target,count)
                targets.update(visit(target,stack+(fid,)))
            elif key==b"LVLD":
                require(value[0]<=100,"invalid chance")
            else:
                require(key==b"LVLF" and value[0]<=3,"unhandled list rule")
            ordered.append((key,value))
        lists[fid]=ordered
        leaves[fid]=frozenset(targets)
        return leaves[fid]

    roots = {}
    for fid in sorted({b for _,b in pairs}):
        roots[fid]=visit(fid,())
        require(fid in lists,"point without LVLC")
    h=sha256(points)
    for fid in sorted(lists):
        for key,value in lists[fid]:
            h.update(pack("<I",fid)+key+pack("<I",len(value))+value)
    require(without_flags<=lists.keys() and h.hexdigest()==expected,"source inventory")
    return dict(pairs),roots,lists


def anchor(fid,records,originals):
    tag,rows,_=records[fid]
    require(tag==b"CREA","NPC class required")
    current=dict(rows)
    flags,_,_,_,level,_,_=unpack("<IHHHhHH",current[b"ACBS"])
    # Growth200 and the existing LevelingSystem compiler use the automatic
    # skill slope for the ordinary fixed L1 wolf. No other fixed role inherits it.
    if flags&128 or (fid==0x6E912 and level==1 and current[b"EDID"]==b"CreatureWolf\0"):
        return 1,True
    if level>0:
        return level,False
    require(fid in originals,"no fixed anchor")
    original=dict(originals[fid][1])
    require(original[b"EDID"]==current[b"EDID"],"species changed")
    old,_,_,_,base,_,_=unpack("<IHHHhHH",original[b"ACBS"])
    require(base>0 and not old&128,"no fixed anchor")
    return base,False


def captured(case,pid,digest,points,roots):
    raw=(JOURNALS/f"actor{case}"/f"events_{pid}.bin").read_bytes()
    require(sha256(raw).hexdigest()==digest,"capture")
    n,process,version,hooks=unpack_from("<4I",raw)
    require((process,version,hooks)==(pid,case,18) and n<=262144,"header")
    seen=set()
    claims=set()
    counts=Counter()
    for _,_,stage,point,species,amount,complete in iter_unpack("<Q6I",raw[16:16+n*32]):
        require(complete==1 and stage<90,"incomplete capture")
        if stage==39 and amount==0x6656981:
            require(point not in claims and points.get(point)==species,"source mismatch")
            claims.add(point)
        if stage==58:
            require(point in claims and species in roots[points[point]] and amount,"foreign leaf")
            seen.add(point)
            counts[species]+=amount
    require(seen==claims==set(points),"points")
    return counts


def controls(records,bad,points,roots):
    tag,rows,mapping=records[0x340CF]
    indices=[i for i,(k,v) in enumerate(rows) if k==b"LVLO"]
    index=indices[0]
    level,local,count=unpack("<H2xIH2x",rows[index][1])
    missing=records.copy()
    del missing[0x1E649]
    tests=[(missing,POINTS,"missing form"),
           ({**records,0x1E649:records[0x3368F]},POINTS,"unexpected encounter type"),
           (records,POINTS.replace(b"000A9F5B",b"000340CF",1),"source inventory")]
    for target,amount,label in [(0x340CF,count,"recursive list"),(local,0,"invalid entry")]:
        changed=rows.copy()
        changed[index]=(b"LVLO",pack("<H2xIH2x",level,target,amount))
        tests.append(({**records,0x340CF:(tag,changed,mapping)},POINTS,label))
    repeated=[i for i in indices if unpack("<H2xIH2x",rows[i][1])[1]==0x34094]
    require(len(repeated)==4,"duplicate control")
    changed=rows.copy()
    del changed[repeated[0]]
    tests.append(({**records,0x340CF:(tag,changed,mapping)},POINTS,"source inventory"))
    for source_data,data,label in tests:
        try:
            graph(source_data,bad,data)
        except ValueError as exc:
            require(exc.args[0]==label,exc)
        else:
            raise ValueError(("accepted change",label))
    require(len(points)==24 and len(roots)==5,"point controls")
    for data in (records,missing):
        try:
            graph(data,bad | {0x1E649})
        except ValueError as exc:
            require(exc.args[0]=="ambiguous form",exc)
        else:
            raise ValueError("ambiguous leaf accepted")


if __name__=="__main__":
    records,bad,originals=read()
    points,roots,tables=graph(records,bad)
    members=set.union(set(),*roots.values())
    counts=Counter(records[i][0] for i in members)
    edges=Counter(unpack("<HIH",v)[2] for rows in tables.values() for k,v in rows if k==b"LVLO")
    require(len(tables)==24 and counts=={b"CREA":54,b"NPC_":5} and edges=={1:95,2:21,3:1},"coverage")
    controls(records,bad,points,roots)
    print("24 points, 5 root lists,",len(tables),"total lists",counts,"edge counts",edges)
    supported=runpy.run_path(str(SCENE/"actor233/replay251.py"))["SUPPORTED"]
    print("outside catalogue 251",*[f"{i:08X}" for i in sorted(members-supported)])
    for case,pid,digest in [
        (239,11784,"03b4cd5aa05e9695f08a9df018af9bbbfa75e2d7d24a0f20ef7559d105cd1701"),
        (240,35624,"e3cb7163ed053b43b0a46445516ac97446073fbc064674f457a2c4de57c58b1d"),
        (251,31232,"593a287431b7dd2bc58081fbef4e11110fb857b22960c3262a583923cd1d5d62")]:
        observed=captured(case,pid,digest,points,roots)
        missing=set(observed)-supported
        print(case,sum(observed.values()),"members",len(observed),"species, outside 251",
              *[f"{i:08X} x{observed[i]}" for i in sorted(missing)])
        if case==251:
            require(sum(observed[i] for i in missing)==8 and len(missing)==6,"unsupported members")
    for fid in [0x1E5EA,0x84B1C]:
        require(unpack_from("<h",dict(records[fid][1])[b"ACBS"],10)[0]==-2,"override")
        require(anchor(fid,records,originals)==(15,False),"fixed")
        try:
            anchor(fid,records,{})
        except ValueError as exc:
            require(exc.args[0]=="no fixed anchor",exc)
        else:
            raise ValueError("invented fixed level")
    require(anchor(0x1E5F2,records,originals)==(1,True),"automatic")
    require(anchor(0x6E912,records,originals)==(1,True) and
            anchor(0x1E5F6,records,originals)==(4,False),"wolf controls")
    print("8 damaged graphs rejected, 2 missing anchors rejected")
