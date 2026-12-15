"""251. Check the real pre-construction decisions against independent source reads."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median
import re
from struct import iter_unpack, unpack, unpack_from
import runpy

HERE=Path(__file__).resolve().parent
TRACE=HERE.parents[3]/".work/komp112/actor251/events_31232.bin"
# Catalogue membership at e718391 only. Later additions must not change this control.
SUPPORTED={0x25314,0x6E912,0x1E5F6,0x1E649,0x25E55,0x2AAC3,0x25E4C,
           0x9D6D,0x24DDB,0x1E5F4,0x1E5F2,0x5D2BC}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def link(raw,mapping):
    return mapping[raw[3]] | int.from_bytes(raw[:3],"little")


def trace():
    b=TRACE.read_bytes()
    require(sha256(b).hexdigest()=="593a287431b7dd2bc58081fbef4e11110fb857b22960c3262a583923cd1d5d62","digest")
    n,pid,case,hooks=unpack_from("<4I",b)
    require((n,pid,case,hooks)==(91086,31232,251,18),"trace")
    raw=list(iter_unpack("<Q6I",b[16:16+32*n]))
    # Asynchronous UE pairing can interleave with TES selection. It is not
    # part of the synchronous call grammar. Keep all other threads visible.
    pairing=[r for r in raw if r[2]==36]
    require(len(pairing)==120 and all(r[1]==24820 and r[6]==1 for r in pairing),"pairing")
    return [r for r in raw if r[2]!=36]


def member_data(root, level, records, originals=None):
    # Independent zero-draw oracle from the installed records.
    tag,raw,mapping=records[root]
    d=dict(raw)
    require(tag==b"CREA","profile kind")
    flags,mp,ft,_,anchor,_,_=unpack("<IHHHhHH",d[b"ACBS"])
    _,combat,magic,stealth,soul,hp,_,attack=unpack("<4B4H",d[b"DATA"][:12])
    auto=bool(flags & 128) or root==0x6E912
    if auto:
        anchor=1
    elif anchor<=0:
        require(originals and root in originals,"missing original")
        original=dict(originals[root][1])
        anchor=unpack_from("<h",original[b"ACBS"],10)[0]
        require(anchor>0 and original[b"EDID"]==d[b"EDID"] and
                not original[b"ACBS"][0]&128,"invalid anchor")
    delta=level if auto else level-anchor
    out=[(65,max(1,hp*(level*2+3)//(anchor*2+3)),mp*level//anchor,ft*(level*3+17)//(anchor*3+17)),
         (66,*[max(0,k+2*delta) for k in (combat,magic,stealth)]),
         (67,max(1,attack+delta) if attack else 0,soul,link(d[b"ZNAM"],mapping))]
    picks=0
    values={}
    items,spells,gear=[],[],[]
    def choose(key,count):
        nonlocal picks
        tag,rows,mp=records[key]
        fields=dict(rows)
        if tag in (b"LVLI",b"LVSP"):
            threshold=out[1][2] if key==0x4C90A else level
            eligible=[v for k,v in rows if k==b"LVLO" and int.from_bytes(v[:2],"little")<=threshold]
            if tag==b"LVSP" and fields[b"LVLF"][0]&4:
                for v in eligible:
                    choose(link(v[4:],mp),1)
                return
            if fields[b"LVLD"][0]:
                picks+=1
                return
            if eligible:
                if not fields[b"LVLF"][0]&1:
                    eligible=[v for v in eligible if v[:2]==eligible[-1][:2]]
                picks+=1
                v=eligible[0]
                choose(link(v[4:],mp),int.from_bytes(v[8:10],"little"))
        elif tag==b"SPEL":
            kind=int.from_bytes(fields[b"SPIT"][:4],"little")
            spells.append((71,key,kind,link(fields[b"SCIT"],mp) if b"SCIT" in fields else 0))
            if kind==4:
                for k,v in rows:
                    if k==b"EFIT":
                        values[v[:4]]=values.get(v[:4],0)+int.from_bytes(v[4:8],"little")
        else:
            if flags&4 and tag in (b"WEAP",b"ARMO"):
                off=20 if tag==b"WEAP" else 6
                gear.append((72,len(items),key,int.from_bytes(fields[b"DATA"][off:off+4],"little")))
            items.append((70,key,count,link(fields[b"SCRI"],mp) if b"SCRI" in fields else 0))
    for k,v in raw:
        if k in (b"CNTO",b"SPLO"):
            choose(link(v,mapping),int.from_bytes(v[4:8],"little") if k==b"CNTO" else 1)
    out.extend([(68,*[values.get(k,0) for k in (b"RSFR",b"RSMA",b"WKFI")]),
                (69,len(items),len(spells),len(gear)),*items,*spells,*gear])
    return out,picks


def check(rows,records,*,high=None):
    parent=300 if high else 15
    supported=high["supported"] if high else SUPPORTED
    coverage=high["coverage"] if high else (21,8,74)
    require(all(r[6]==1 and r[2]<90 for r in rows),"loss")
    freq=rows[0][0]
    require(rows[0][2]==45 and freq==10000000 and sum(r[2]==46 for r in rows)==1,"session")
    load=next(i for i,r in enumerate(rows) if r[2]==46)
    start_at=next(i for i,r in enumerate(rows) if r[2]==50)-6
    tid=rows[load][1]
    expected={int(a,16):int(b,16) for a,b,*_ in
              (s.split() for s in (HERE.parent/"actor238/points.txt").read_text().splitlines())}
    seen=set()
    prepared={}
    consumed=set()
    refs=set()
    storage=set()
    returned={}
    later_scripts={}
    player=None
    sources={}
    counts=Counter()
    times={s:[] for s in (50,51,52)}
    if high:
        times[77]=[]
    i=0
    last=0

    def take(stage,*args):
        nonlocal i
        require(load<i<len(rows) and i not in seen,(i,"bounds"))
        x=rows[i]
        require(x[1:3]==(tid,stage) and all(v is None or v==y for v,y in zip(args,(x[0],*x[3:6]))),
                (i,stage))
        seen.add(i)
        i+=1
        return x

    def timing(stage,point,status):
        nonlocal last
        r=take(stage,None,point,None,status)
        require(r[0]>=last and r[0]>0,"clock")
        last=r[0]+r[4]
        times[stage].append(r[4]*1e6/freq)

    def totals(stage,point,prior):
        take(73,stage,point,prior,counts["picks"])
        take(56,counts["parent"],counts["select"],counts["recover"],counts["face"])

    def roster(stage,point):
        n=take(57,stage,point,None,0)[4]
        require(0<n<=64,"rows")
        result=[]
        for j in range(n):
            x=take(stage,j,point)
            require(x[4] in records and 0<x[5]<=64,"species")
            result.append(x[4:6])
        return result

    def reads(point,site,level_site,ptr=None):
        nonlocal player
        value=take(39,ptr,point,expected[point],site)[0]
        require(value,"point")
        take(41,None,point,None,site)
        player=take(40,player,20,parent,level_site)[0]
        require(player,"no player")
        take(42,None,20,None,level_site)
        take(44,None,0,None,level_site)
        return value

    def decision(phase,point,members):
        before=counts["picks"]
        allowed=all(species in supported for _,species in members)
        timing(phase,point,0 if allowed else 1)
        if allowed:
            take(53,phase,point,parent,len(members))
            for uid,species in members:
                face=80 if uid%2 else 99
                level=(parent*face+79)//80
                take(54 if phase==51 else 55,uid,point,species,(face<<16)|level)
                info,picks=member_data(species,level,records,high["originals"] if high else None)
                for stage,*fields in info:
                    take(stage,uid,*fields)
                if phase==51:
                    if high:
                        hp=info[0][1:]
                        skills=info[1][1:]
                        raw=[min(v,65535) for v in hp]+[v%256 for v in skills]
                        parts=[(av,v-b) for av,v,b in zip((8,9,10,12,19,26),hp+skills,raw,strict=True) if v!=b]
                        timing(77,point,len(parts))
                        take(75,uid,*raw[:3])
                        take(76,uid,*raw[3:])
                        for n,(av,amount) in enumerate(parts):
                            take(78,uid,av,amount,n)
                        counts["parts"]+=len(parts)
                    counts["picks"]+=picks
                    counts["ready"]+=1
        else:
            take(74,phase,point,0,0)
            if phase==51:
                counts["refused"]+=len(members)
        totals(phase,point,before)

    def factory(species,cell):
        take(31,0,0,species,0x693E842)
        ctor=10 if records[species][0]==b"CREA" else 12
        ptr=take(ctor,None,0,0,0)[0]
        key=take(22,ptr,None,0,0)[3]
        require(ptr and key and key not in refs and ptr not in storage,"actor lifetime")
        refs.add(key)
        storage.add(ptr)
        take(23,ptr,key,0,0)
        take(62,ptr,key,key,1)
        take(24,ptr,key,0,0)
        take(25,ptr,key,0,0)
        take(63,high["list"] if high else 0x7ff73d1d4130,key,1,0)
        take(64,ptr,key,0,0)
        take(ctor+1,ptr,key,0,0)
        take(33,ptr,key,1,0)
        while rows[i][2]==28:
            take(28,None,None,None,0x6641D3F)
        take(34,ptr,key,1,0)
        take(35,ptr,key,1,cell)
        take(32,ptr,key,species,0)
        returned[key]=(species,cell)
        later_scripts[ptr]=(i,key)

    for index,row in enumerate(rows):
        point=row[3]
        if row[2]==50:
            require(point in expected and point not in prepared,"duplicate")
            i=index-6
            ptr=reads(point,0x6656981,0x665698F)
            level=parent-(3 if point<0x91E24 else 2 if point<=0x91E26 else 0)
            component=take(28,None,level,1,0x6656A94)[0]
            require(component and sources.setdefault(expected[point],component)==component and
                    len(set(sources.values()))==len(sources),"list component")
            timing(50,point,5)
            counts["parent"]+=1
            counts["select"]+=1
            totals(50,point,counts["picks"])
            # Counts and nested return sites are specific to this capture.
            nested={0x37F54:[1,1],0x91E24:[1],0x91E25:[2],0x91E26:[1],0x91E27:[2],
                    0x91E28:[1],0x91E54:[1,1,2],0x91E65:[1,1,2],0x91F82:[1,1],
                    0x91F83:[2],0x91FB4:[1]}
            for n,amount in enumerate((high["nested"] if high else nested).get(point,[])):
                site=0x68B5FE9 if point==0x37F54 and n==1 else 0x68B60AC
                require(take(61,None,level,amount,site)[0],"null nested list")
            require(rows[i][2]!=61,"extra nested selection")
            source=roster(58,point)
            members=[]
            for species,n in source:
                for _ in range(n):
                    counts["face"]+=1
                    members.append((counts["face"],species))
            counts["recover"]+=1
            decision(51,point,members)
            require(roster(59,point)==source[::-1],"first copy")
            prepared[point]=(ptr,source,members,i)
        if row[2]==52:
            require(point in prepared and point not in consumed,"consumption")
            consumed.add(point)
            ptr,source,members,finish=prepared[point]
            i=index-1
            require(i>=finish,"early return")
            take(29,ptr,point,expected[point],1)
            decision(52,point,members)
            reads(point,0x693E65D,0x693E66B,ptr)
            take(43,None,point,1,0x693E758)
            require(roster(60,point)==source,"second copy")
            for _,species in members:
                factory(species,0x2EE57 if point<0x91E24 else 0x1663F)
            take(30,ptr)
    require(set(prepared)==consumed==set(expected) and len(refs)==sum(coverage[:2]) and
            (counts["ready"],counts["refused"],counts["picks"])==coverage,"coverage")
    points={value[0] for value in prepared.values()}
    require(len(points)==24,"point storage")
    script_counts=Counter()
    for j,r in enumerate(rows):
        if j in seen:
            continue
        ptr,_,stage,key,_,site,_=r
        if stage==34 and ptr in later_scripts:
            end,ref=later_scripts[ptr]
            require(j>=end and r==(ptr,tid,34,ref,1,0,1),"unexpected script")
            script_counts[ptr]+=1
        # A later script callback is legitimate outside the factory. A load
        # can also reuse the provisional key of the first new member.
        if (39<=stage<=44 or 50<=stage<=61 or 65<=stage<=78 or
                (stage==28 and site in (0x6656A94,0x693E781)) or
                (stage==31 and site==0x693E842) or
                (stage in (29,30) and ptr in points) or (stage==29 and key in expected) or
                ((10<=stage<=25 or stage in (31,32,33,35,62,64)) and ptr in storage) or
                (stage==32 and key in refs) or (stage==63 and j>=start_at and key in refs)):
            raise ValueError(("orphan",j,stage))
    require(script_counts==Counter(storage),"script count")
    require(Counter(r[2] for r in rows if r[2] in (10,11,12,13))==
            (high["ctors"] if high else {10:57,11:57,12:3,13:3}),"constructor count")
    return counts,times,returned


def remote(returned):
    observed={}
    for name in ("impden","zombieden"):
        text=(TRACE.parent/(name+".txt")).read_text("utf8")
        for ref,base,cell,lvl in re.findall(
                r"actor ([\da-f]+) base ([\da-f]+) cell ([\da-f]+) loaded 1 lvl (\d+)",text):
            key=int(ref,16)
            if key not in returned or not int(cell,16):
                continue
            require(returned[key]==(int(base,16),int(cell,16)) and key not in observed,"remote join")
            observed[key]=(int(base,16),int(lvl))
    require(Counter(observed.values())=={(0x1E649,3):12,(0x25314,1):1},"remote coverage")
    return len(observed)


if __name__=="__main__":
    rows=trace()
    reader=runpy.run_path(str(HERE.parent/"actor229/source.py"))
    reader["ROOTS"].update(dict.fromkeys(r[4] for r in rows if r[2]==58))
    records,_=reader["read_records"]()
    counts,times,returned=check(rows,records)
    print("remote level confirmation",remote(returned),"of",len(returned))
    print(counts)
    for k,v in times.items():
        print(k,len(v),"median/sum/max us",median(v),round(sum(v),2),max(v))
    print("refused",[(hex(s),dict(records[s][1])[b"EDID"]) for s in sorted(
        {r[4] for r in rows if r[2]==58}-SUPPORTED)])
    for stage,field in [(54,0),(55,4),(65,3),(66,4),(67,5),(68,3),(69,5),(70,3),(71,3),
                        (72,4),(73,5),(74,3),(58,1),(60,4),(62,0),(64,4),(32,3)]:
        first=next(i for i,r in enumerate(rows) if r[2]==50)
        k=next(i for i,r in enumerate(rows) if i>=first and r[2]==stage)
        copy=rows.copy()
        changed=list(copy[k])
        changed[field]^=1
        copy[k]=tuple(changed)
        try:
            check(copy,records)
        except ValueError as exc:
            require(exc.args[0]==(k,stage) or (stage==60 and exc.args[0] in ("species","second copy")),exc)
        else:
            raise ValueError(("accepted change",k,stage))
    print("17 targeted mutations rejected")
    for stage in (32,29,62,64,35,11,30,39):
        extra=next(r for r in rows[first:] if r[2]==stage)
        copy=rows.copy()
        copy.insert(first-6,extra)
        try:
            check(copy,records)
        except ValueError as exc:
            require(exc.args[0]==("orphan",first-6,stage),exc)
        else:
            raise ValueError(("accepted duplicate",stage))
    print("8 orphan mutations rejected")
    for label,stage,replace in [("no player",40,True),("list component",28,True),
                                ("extra nested selection",61,False),("unexpected script",34,False),
                                ("constructor count",10,False)]:
        k=next(i for i in range(first-6,len(rows)) if rows[i][2]==stage)
        copy=rows.copy()
        if replace:
            copy[k]=(0,*copy[k][1:])
        elif stage==61:
            # Duplicate the last nested call of the first recursive point.
            copy.insert(k+1,copy[k+1])
        elif stage==34:
            copy.insert(first-6,copy[k])
        else:
            copy.insert(first-6,(1,*copy[k][1:]))
        try:
            check(copy,records)
        except ValueError as exc:
            require(exc.args[0]==label,exc)
        else:
            raise ValueError(("accepted change",label))
    print("5 identity and multiplicity mutations rejected")
