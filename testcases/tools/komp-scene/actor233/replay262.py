"""Verify the high-level live run separately from the L15 evidence."""
from hashlib import sha256
from pathlib import Path
from statistics import median
from struct import iter_unpack, unpack_from
import re
import runpy

HERE=Path(__file__).resolve().parent
legacy=runpy.run_path(str(HERE/"replay251.py"))
catalogue=runpy.run_path(str(HERE.parent/"actor252/expanded.py"))
require=legacy["require"]
TRACE=HERE.parents[3]/".work/komp112/actor262/events_35764.bin"
DIGEST="590206a7d8a1fbf5fbb21807c90ac7bba7cbee598c7ff59bb97fe0386a53a495"


def trace():
    b=TRACE.read_bytes()
    require(sha256(b).hexdigest()==DIGEST,"digest")
    n,pid,case,hooks=unpack_from("<4I",b)
    require((n,pid,case,hooks)==(91791,35764,262,18),"trace")
    raw=list(iter_unpack("<Q6I",b[16:16+32*n]))
    pairing=[r for r in raw if r[2]==36]
    require(len(pairing)==123 and all(r[1]==25808 and r[6]==1 for r in pairing),"asynchronous pairing")
    return [r for r in raw if r[2]!=36]


def check(rows,records,config):
    counts,times,returned=legacy["check"](rows,records,high=config)
    require(counts["parts"]==75 and len(times[77])==25,"projection count")
    ids=[(e[0],e[3],e[4],e[5]&65535) for e in rows if e[2]==54]
    require([r for r in ids if r[1]==0x91E26]==[(16,0x91E26,0x2AAC3,372),
             (17,0x91E26,0x2AAC3,300),(18,0x91E26,0x2AAC3,372)],"triple")
    require([r for r in ids if r[2]==0x411AF]==[(24,0x91E65,0x411AF,372),
             (25,0x91E65,0x411AF,300)],"stalker")
    # The last new actor was summoned separately after the selected groups.
    starts=[i for i,r in enumerate(rows) if r[2]==31 and not r[0] and r[5]!=0x693E842]
    require(len(starts)==1,"additional source")
    i=starts[0]
    require(i>max(j for j,r in enumerate(rows) if r[2]==52) and
            rows[i][3:6]==(0,0xC8BD1,0x660E79A),"summon")
    key=0xFF00084A
    require(key not in returned and dict(records[0xC8BD1][1])[b"EDID"]==b"SummonSkeleton3Hero\0",
            "summon source")
    # The file is pinned to one process. A pathfinding copy shares the
    # provisional number but is a different object, never a new participant.
    temporary,ptr=0x2543B07BA00,0x25534B05800
    expected=[
        (0,38,0,0x32,0x68B1E07),(temporary,20,0,0,0),(temporary,22,key,0,0),
        (temporary,23,key,0,0),(temporary,62,key,key,1),(temporary,21,key,0,0),
        (0,31,0,0xC8BD1,0x660E79A),(ptr,10,0,0,0),(ptr,22,key,0,0),(ptr,23,key,0,0),
        (ptr,62,key,key,1),(ptr,24,key,0,0),(ptr,25,key,0,0),(config["list"],63,key,1,0),
        (ptr,64,key,0,0),(ptr,11,key,0,0),(ptr,33,key,1,0),(0x253CB99CDC8,28,10,1,0x6641D3F),
        (ptr,34,key,1,0),(ptr,35,key,1,0x1663F),(ptr,32,key,0xC8BD1,0),(ptr,34,key,1,0)]
    for j,(obj,stage,ref,base,detail) in enumerate(expected,i-6):
        require(rows[j]==(obj,16684,stage,ref,base,detail,1),("summon",j,stage))
    return counts,times,returned


def remote(returned):
    observed=set()
    for name,where in [("lake",0x5E3D),("impden",0x2EE57),("zombieden",0x1663F)]:
        text=(TRACE.parent/(name+".txt")).read_text("utf8")
        require(f"actor 00000014 base 00000007 cell {where:08x} loaded 0 lvl 300 " in text,"remote hero")
        for key,base,cell,lvl in re.findall(
                r"actor ([\da-f]+) base ([\da-f]+) cell ([\da-f]+) loaded 1 lvl (\d+)",text):
            ref=int(key,16)
            if ref not in returned or not int(cell,16):
                continue
            require(returned[ref]==(int(base,16),where)==(0x1E649,int(cell,16))
                    and ref not in observed and lvl=="3","loaded reference")
            observed.add(ref)
    require(len(observed)==12 and 0xFF000829 in observed,"remote coverage")


if __name__=="__main__":
    rows=trace()
    records,bad,originals=catalogue["mapped"]["read"](effect_settings=True)
    tables,excluded=catalogue["checked"](records,bad,originals)
    domain=catalogue["catalogue"]["domain"]
    points,roots,_=domain["graph"](records,bad)
    members=domain["captured"](262,35764,DIGEST,points,roots)
    require(sum(members.values())==31 and sum(members[k] for k in excluded)==6,"unsupported members")
    config={"supported":set(tables[0]),"originals":originals,"coverage":(25,6,92),
            "ctors":{10:56,11:56,12:7,13:7},"list":0x7FF73D1D4130,
            "nested":{0x37F54:[1],0x91E24:[1],0x91E25:[1],0x91E26:[3],0x91E28:[2],
                      0x91E54:[1,1],0x91E65:[1,1],0x91E66:[1,1,2],0x91F82:[1,1],
                      0x91F83:[1],0x91FB4:[1]}}
    counts,times,returned=check(rows,records,config)
    remote(returned)
    print(counts)
    for k,v in times.items():
        print(k,len(v),"median/sum/max us",median(v),round(sum(v),2),max(v))
    print("remote 12 stock imps, 1 separate summon")
    print("excluded",[(hex(i),members[i],excluded[i]) for i in sorted(set(members)&set(excluded))])
    first=next(i for i,r in enumerate(rows) if r[2]==50)
    for stage,field in [(54,0),(55,5),(65,3),(66,4),(70,3),(71,4),(72,4),(74,3),
                        (77,5),(75,3),(76,4),(78,3),(78,4),(78,5),(62,0),(64,4),(32,3)]:
        k=next(i for i in range(first,len(rows)) if rows[i][2]==stage)
        copy=rows.copy()
        changed=list(rows[k])
        changed[field]^=1
        copy[k]=tuple(changed)
        try:
            check(copy,records,config)
        except ValueError as exc:
            require(exc.args[0]==(k,stage),exc)
        else:
            raise ValueError(("accepted change",k,stage))
    for stage in (75,76,77,78):
        k=next(i for i,r in enumerate(rows) if r[2]==stage)
        for copy in (rows[:k]+rows[k+1:],rows[:first-6]+[rows[k]]+rows[first-6:]):
            try:
                check(copy,records,config)
            except ValueError as exc:
                require(exc.args[0] in ((k,stage),("orphan",first-6,stage)),exc)
            else:
                raise ValueError(("accepted projection mutation",stage))
    print("17 changed fields and 8 lost or duplicated numeric records rejected")
    source=next(i for i,r in enumerate(rows) if r[2]==31 and r[5]==0x660E79A)
    for offset,field in [(-4,3),(-2,0),(2,3),(7,4),(8,0),(13,5),(14,4)]:
        j=source+offset
        copy=rows.copy()
        changed=list(rows[j])
        changed[field]^=1
        copy[j]=tuple(changed)
        try:
            check(copy,records,config)
        except ValueError as exc:
            require(exc.args[0]==("summon",j,rows[j][2]),exc)
        else:
            raise ValueError(("accepted summon mutation",j))
    print("7 summon mutations rejected")
