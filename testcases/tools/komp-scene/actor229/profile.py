"""Read the installed, winning rat template and all eligible dependencies.
Output plain data for the constructor contract, outside the installed game."""
from pathlib import Path
import runpy,struct,sys
ROOT=Path(__file__).resolve().parents[4]
PACK=ROOT.parent/"OblivionRemastered"
W=runpy.run_path(str(PACK/"tools/pack040/world96.py"))
data=Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
order=(data/"Plugins.txt").read_text("utf-8-sig").splitlines()
slots={name.lower():i for i,name in enumerate(order)}
rat=0x25314
records={}
catalog={}
item_types={b"INGR",b"MISC",b"KEYM",b"BOOK",b"SLGM",b"ALCH",b"APPA",b"SGST",b"LIGH",b"CLOT"}
tags=item_types|{b"CREA",b"LVLI",b"LVSP",b"SPEL",b"PACK",b"FACT",b"SCPT",b"CSTY"}
u=W["u32"]
def scan(plugin):
    with (data/plugin).open("rb") as f:
        n=u(f.read(20),4)
        masters=[v[:-1].decode() for k,v in W["fields"](f.read(n)) if k==b"MAST"]+[plugin]
        mapping=[slots[v.lower()]<<24 for v in masters]
        while h:=f.read(20):
            count=u(h,4)-20
            if count<0 or h[:4]!=b"GRUP":raise ValueError(plugin)
            kind=h[8:12]
            if kind not in tags:
                f.seek(count,1)
                continue
            for fid,rows in W["index"](h+f.read(count),kind).items():
                if fid>>24>=len(mapping):continue
                idx=mapping[fid>>24]|(fid&0xffffff)
                if kind==b"CREA" and idx!=rat:continue
                records[idx]=kind,rows,mapping
def ref(mapping,v,offset=0):
    n=u(v,offset)
    return mapping[n>>24]|(n&0xffffff)
def resolve(idx,kind,count=1,seen=()):
    if idx in seen:raise ValueError("recursive list")
    tag,rows,mapping=records[idx]
    if tag==(b"LVSP" if kind=="spell" else b"LVLI"):
        info=dict(rows)
        if count!=1 or info[b"LVLF"]!=b"\x03":raise ValueError((idx,info))
        choices=[]
        for k,v in rows:
            if k!=b"LVLO":continue
            minimum,_,_,amount,_=struct.unpack("<HHIHH",v)
            choices.append(dict(minimum=minimum,value=resolve(ref(mapping,v,4),kind,amount,seen+(idx,))))
        return dict(kind=kind+"List",tag=tag.decode(),id=idx,count=count,flags=info[b"LVLF"][0],
                    none=info[b"LVLD"][0],allEligible=True,choices=choices)
    if (kind=="spell" and tag!=b"SPEL") or (kind=="item" and tag not in item_types):
        raise ValueError((idx,kind,tag))
    catalog[idx]=kind
    return dict(kind=kind,tag=tag.decode(),id=idx,count=count)
def literal(v):
    if isinstance(v,dict):return "{"+",".join((f"[{k}]" if isinstance(k,int) else k)+"="+literal(n) for k,n in v.items())+"}"
    if isinstance(v,list):return "{"+",".join(map(literal,v))+"}"
    if isinstance(v,str):return '"'+v+'"'
    return str(v).lower()
def compile_rat():
    catalog.clear()
    records.clear()
    for plugin in order:scan(plugin)
    tag,rows,mapping=records[rat]
    r=dict(rows)
    assert tag==b"CREA" and r[b"EDID"]==b"CreatureRat\0"
    flags,mp,ft,_,anchor,_,_=struct.unpack("<IHHHhHH",r[b"ACBS"])
    assert anchor==1 and not flags&128 and b"INAM" not in r
    d=r[b"DATA"]
    assert len(d)==20
    def links(k,expected):
        result=[ref(mapping,v) for t,v in rows if t==k]
        for x in result:
            if records[x][0]!=expected:raise ValueError((x,expected))
            catalog[x]=expected.decode()
        return result
    script,=links(b"SCRI",b"SCPT")
    style,=links(b"ZNAM",b"CSTY")
    catalog[rat]="CREA"
    if len(r[b"AIDT"])!=12:raise ValueError("unexpected AI fields")
    return dict(id=rat,anchor=anchor,health=int.from_bytes(d[6:8],"little"),magicka=mp,fatigue=ft,
                combat=d[1],magic=d[2],stealth=d[3],automatic=False,
                attributes=list(d[12:20]),attack=int.from_bytes(d[10:12],"little"),
                soul=int.from_bytes(d[4:6],"little"),packages=links(b"PKID",b"PACK"),
                factions=links(b"SNAM",b"FACT"),ranks=[struct.unpack_from("<b",v,4)[0] for k,v in rows if k==b"SNAM"],
                behavior=list(r[b"AIDT"]),combatStyle=style,script=script,equipment="none",death=[],
                inventory=[resolve(ref(mapping,v),"item",u(v,4)) for t,v in rows if t==b"CNTO"],
                spells=[resolve(ref(mapping,v),"spell") for t,v in rows if t==b"SPLO"],catalog=dict(catalog))
if __name__=="__main__":
    profile=compile_rat()
    dest=Path(sys.argv[1])
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text("return "+literal(profile)+"\n","ascii")
    print(dest,profile["health"],profile["fatigue"],len(profile["inventory"]),len(profile["spells"]))
