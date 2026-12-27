"""Count winning direct actor and leveled-list placements in the actual KOMP load order."""
from collections import Counter
from pathlib import Path
import re,struct,zlib
import runpy

root=Path(__file__).resolve().parents[4]
fields=runpy.run_path(str(root.parent/"OblivionRemastered/tools/pack040/world96.py"))["fields"]
game=Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered")
data=game/"Content/Dev/ObvData/Data"
roles=(game/"Binaries/Win64/ue4ss/Mods/KrinikOblivionNPCManager/Scripts/roles.lua").read_text("ascii")
managed={int(n,16) for n in re.findall(r"\[0x([0-9a-f]+)\]",roles)}
order=(data/"Plugins.txt").read_text("utf-8-sig").splitlines()
slots={v.lower():i for i,v in enumerate(order)}
kinds={}
refs={}
problems=Counter()
records=Counter()
locations={}
cellnames={}
def scan(path,idx):
    blob=path.read_bytes()
    size=struct.unpack_from("<I",blob,4)[0]
    masters=[v[:-1].decode() for k,v in fields(blob[20:20+size]) if k==b"MAST"]+[path.name]
    mapping=[slots[v.lower()]<<24 for v in masters]
    def real(n):
        if n>>24>=len(mapping):
            problems[path.name,n>>24]+=1
            return -1
        return mapping[n>>24]|(n&0xffffff)
    def walk(start,end,zone,cell=0):
        pos=start
        while pos<end:
            tag,n,flags,local,_=struct.unpack_from("<4sIIII",blob,pos)
            stop=pos+n+(0 if tag==b"GRUP" else 20)
            assert pos+20<=stop<=end
            if tag==b"GRUP":
                zone2=blob[pos+8:pos+12] if local==0 else zone
                if zone2 in (b"WRLD",b"CELL",b"CREA",b"NPC_",b"LVLC"):
                    walk(pos+20,stop,zone2,real(flags) if local==6 else cell)
            elif tag in (b"CELL",b"CREA",b"NPC_",b"LVLC",b"ACRE",b"ACHR",b"REFR"):
                fid=real(local)
                if fid<0:
                    pos=stop
                    continue
                if flags&0x20:
                    if tag in (b"CREA",b"NPC_",b"LVLC"):kinds.pop(fid,None)
                    else:refs.pop(fid,None)
                    pos=stop
                    continue
                body=blob[pos+20:stop]
                if flags&0x40000:body=zlib.decompress(body[4:])
                if tag==b"CELL":
                    label=dict(fields(body)).get(b"EDID",b"")[:-1].decode(errors="replace")
                    if label:cellnames[fid]=label
                elif tag in (b"CREA",b"NPC_",b"LVLC"):
                    kinds[fid]=(tag.decode(),dict(fields(body)).get(b"EDID",b"")[:-1].decode(errors="replace"))
                else:
                    records[tag]+=1
                    raw=next((v for k,v in fields(body) if k==b"NAME"),None)
                    if raw and len(raw)==4:
                        base=real(int.from_bytes(raw,"little"))
                        refs[fid]=(base,tag.decode(),flags,zone.decode(),idx)
                        if tag==b"ACRE":locations[fid]=cell
                    elif tag!=b"REFR":problems[path.name,"missing NAME"]+=1
            pos=stop
    walk(20+size,len(blob),None)

def counts(label):
    print(label)
    print("ALL tags",Counter(x[1] for x in refs.values() if x[1]!="REFR"))
    print("direct/unresolved",Counter((x[1],kinds.get(x[0],("?",))[0]) for x in refs.values() if x[1]!="REFR"))
    print("unresolved",[(hex(fid),hex(x[0])) for fid,x in refs.items() if x[1]=="ACRE" and x[0] not in kinds][:14])
    for kind in ("CREA","NPC_","LVLC"):
        row=[(i,x) for i,x in refs.items() if kinds.get(x[0],("",))[0]==kind]
        print(kind,len(row),"disabled",sum(bool(x[2]&0x800) for i,x in row))
    select=[(i,x) for i,x in refs.items() if x[0] in managed and x[1]=="ACRE"]
    print("managed",len(select),"disabled",sum(bool(x[2]&0x800) for i,x in select),Counter(kinds[x[0]][1] for i,x in select))
    if label=="Oblivion.esm":
        for i,x in select:
            if not x[2]&0x800:
                print(hex(i),kinds[x[0]][1],cellnames.get(locations.get(i),"exterior"),x[3])

for idx,plugin in enumerate(order):
    scan(data/plugin,idx)
    if plugin in ("Oblivion.esm","AltarESPMain.esp","AltarDeluxe.esp"):counts(plugin)
def report(label,rows):
    print(label,len(rows),"disabled",sum(bool(flags&0x800) for _,(_,_,flags,_,_) in rows),
          "base",sum(fid>>24==0 for fid,_ in rows),"unique templates",len({x[0] for _,x in rows}),
          "location",Counter(x[3] for _,x in rows),"types",Counter(x[1] for _,x in rows))
    print(Counter(order[fid>>24] for fid,_ in rows).most_common(10))

print("plugins",len(order),"managed",len(managed),"unresolved",problems.most_common(12))
for kind in ("CREA","NPC_","LVLC"):
    group=[(fid,row) for fid,row in refs.items() if kinds.get(row[0],("",))[0]==kind]
    report(kind,group)
    if kind=="CREA":
        controlled=[(fid,row) for fid,row in group if row[0] in managed]
        report("managed",controlled)
        print(Counter(kinds[x[0]][1] for _,x in controlled))
        print("common",Counter(kinds[x[0]][1] for _,x in group).most_common(12))
print("other ACRE/ACHR",Counter(t for base,t,*rest in refs.values() if t in ("ACRE","ACHR") and base not in kinds))
