"""258. Use the same ID rules as the verified source loader, including owner fallback."""
from pathlib import Path
import runpy
import struct
import tempfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
catalogue=runpy.run_path(str(HERE/"catalogue.py"))
domain=catalogue["domain"]
source=domain["source"]
require=source["require"]
PluginIDs=runpy.run_path(str(ROOT.parent/"OblivionRemastered/tools/pack040/actor_index.py"))["PluginIDs"]
MAPPED="437a075b075b64b192ca14a12438b2e7bbf88b7b8e5148dac0e5a92187493539"


def read(*,effect_settings=False):
    fallbacks=[]
    originals={}
    kinds=(b"ENCH",b"LVLC",b"GMST")+((b"MGEF",) if effect_settings else ())
    records,bad=source["read_records"](all_actors=True,extra_kinds=kinds,
        originals=originals,resolver=PluginIDs,fallbacks=fallbacks)
    require(not bad and len(fallbacks)==360 and all(
        plugin=="AltarDeluxe.esp" and key>>24==13 and resolved==0xC000000+(key&0xFFFFFF)
        for plugin,key,resolved,_ in fallbacks),"unexpected remapping")
    return records,bad,originals


def fixture(data):
    def group(tag,*rows):
        payload=b"".join(struct.pack("<4sIIII",tag,0,flags,key,0) for key,flags in rows)
        return struct.pack("<4sI4s8x",b"GRUP",20+len(payload),tag)+payload

    def trial(payload):
        master=b"Oblivion.esm\0"
        body=struct.pack("<4sH",b"MAST",len(master))+master
        (data/"Second.esp").write_bytes(struct.pack("<4sI12x",b"TES4",len(body))+body+payload)
        return source["read_records"](resolver=PluginIDs,data=data)[0]

    (data/"Plugins.txt").write_text("Oblivion.esm\nSecond.esp\n","ascii")
    (data/"Oblivion.esm").write_bytes(struct.pack("<4sI12x",b"TES4",0)+group(b"MISC",(0x800,0)))
    # An out-of-range high byte falls back to owner, not to the unrelated master.
    records=trial(group(b"ARMO",(0x3000800,0)))
    require(set(records)=={0x800,0x1000800},"collision")
    mapping=records[0x1000800][2]
    require(mapping.resolve(0x800)==0x800 and mapping.resolve(0x3000800)==0x1000800,"link owner")
    require(0x800 not in trial(group(b"MISC",(0x800,0x20))),"deleted override")
    for payload, reason in [
        (group(b"ARMO",(0x800,0)),"wrong override type"),
        (group(b"ARMO",(0x800,0x20)),"wrong override type"),
        (group(b"ARMO",(0x1000800,0),(0x3000800,0)),"duplicate resolved header"),
        (group(b"ARMO",(0x3000800,0))[:-1],"truncated group")]:
        try:
            trial(payload)
        except ValueError as exc:
            value=exc.args[0]
            require((value[0] if isinstance(value,tuple) else value)==reason,exc)
        else:
            raise ValueError(("accepted",reason))


def test():
    # The first master need not be slot zero. Service link IDs use the
    # whole raw value. A header matches an existing master first.
    owner=PluginIDs(7,(2,4))
    for raw,header,link in [(0,0x2000000,0),(7,0x2000007,7),(0x7FF,0x20007FF,0x7FF),
            (0x800,0x2000800,0x2000800),(0x30007FF,0x7FF,0x70007FF),
            (0x3000800,0x7000800,0x7000800),(0xFF000001,0x7000001,0x7000001)]:
        require((owner.header(raw),owner.link(raw))==(header,link),"ID rule")
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        fixture(Path(tmp))
    records,bad,originals=read()
    for fid,kind,name,alternate in [
            (0x14F89,b"CSTY",b"DefaultSkeletonRanged",b"DEMLightGreavesCataclysm5"),
            (0x14F9E,b"ENCH",b"EnWeapParalyze1",b"DEALightShieldOrder2"),
            (0x14F9F,b"ENCH",b"EnWeapParalyze2",b"DEALightShieldOrder3")]:
        for key,tag,expected in [(fid,kind,name),(0xC000000|fid,b"ARMO",alternate)]:
            actual,rows,_=records[key]
            require(actual==tag and dict(rows)[b"EDID"]==expected+b"\0","lost record")
    for fid in [0x1E5EA,0x84B1C]:
        require(domain["anchor"](fid,records,originals)==(15,False),"changed anchor")
    tables,excluded=catalogue["checked"](records,bad,originals,manifest=MAPPED)
    previous=domain["read"]()
    old,_=catalogue["checked"](*previous)
    for before,after in zip(old,tables,strict=True):
        require(all(after.get(fid)==entry for fid,entry in before.items()),"old profile changed")
    added=set(tables[0])-set(old[0])
    require(added=={0x9851B,0x9F955,0x9F956,0x9F957},"unexpected new roles")
    require(excluded[0x411AF]==("school threshold",),"Stalker")
    missing=records.copy()
    del missing[0x14F9E]
    try:
        catalogue["checked"](missing,bad,originals,manifest=MAPPED)
    except ValueError as exc:
        require(exc.args[0]=="missing auxiliary",exc)
    else:
        raise ValueError("unresolved enchantment")
    print("360 headers, 3 disjoint pairs, all prior profile inputs identical")
    print("catalogue",*(len(t) for t in tables),"excluded",len(excluded))


if __name__=="__main__":
    test()
