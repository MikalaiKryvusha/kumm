"""Build the three-species trial beside the game. Do not edit the game here."""
from pathlib import Path
import runpy
import hashlib
import struct
import re

root=Path(__file__).resolve().parents[4]
pack=root.parent/"OblivionRemastered"
game=Path("D:/Games/Oblivion/Oblivion_Remastered")
data=game/"OblivionRemastered/Content/Dev/ObvData/Data"
W=runpy.run_path(str(pack/"tools/pack040/world96.py"))
M=runpy.run_path(str(pack/"github/mods/KrinikOblivionLevelingSystem/build.py"))
species={0xc20d:"CreatureOgre",0x1e649:"CreatureImp",0x6e912:"CreatureWolf"}
name=M["NAME"]
files=[name,"SyncMap/"+name.replace(".esp",".ini")]
order=(data/"Plugins.txt").read_text("utf-8-sig").splitlines()
order=order[:order.index(name)]
assert len(order)==100
def build(roles):
    return M["build"](W,game,order,lambda _:None,managed=roles)
def sha(b):
    return hashlib.sha256(b).hexdigest()
dest=root/".work/komp112"/"actor224"
dest.mkdir(exist_ok=True)
original=build(())
def gameplay(blob):
    def omit(tag,i,rows):
        if any(t==b"FULL" for t,v in rows):
            return i,[(t,v) for t,v in rows if t!=b"FULL"]
    return W["rewrite"](blob,omit,{b"CREA",b"NPC_"})
for filename,blob in zip(files,original,strict=True):
    live=(data/filename).read_bytes()
    print(filename,sha(live),sha(blob))
    assert live==blob or (filename==name and gameplay(live)==gameplay(blob)),filename
    (dest/("before_"+Path(filename).name)).write_bytes(live)
trial=build(tuple(species))
seen=set()
def check(tag,i,rows):
    fields=dict(rows)
    key=fields[b"EDID"].rstrip(b"\0").decode()
    if i in species:
        assert key==species[i]
        assert not fields[b"ACBS"][0]&128
        assert struct.unpack_from("<hHH",fields[b"ACBS"],10)==(1,0,0)
        seen.add(i)
        print(hex(i),key,fields[b"ACBS"].hex(),fields[b"DATA"].hex())
    assert not re.fullmatch(r"KOLSCreature(?:Imp|Ogre|Wolf)L\d+",key)
W["rewrite"](trial[0],check,{b"CREA"})
assert seen==set(species)
for filename,blob in zip(files,trial,strict=True):
    print("trial",filename,len(blob),sha(blob))
    (dest/("trial_"+Path(filename).name)).write_bytes(blob)
