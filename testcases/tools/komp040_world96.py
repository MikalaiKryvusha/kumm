"""Verify actual candidate payloads, cooked RU and conflict resolution, not just filenames."""
from collections import Counter
import hashlib
from io import BytesIO
import json
from pathlib import Path
import runpy
import struct
import subprocess as sp
import tempfile
import zlib

K = Path(__file__).resolve().parents[2]
O = K.parent/"OblivionRemastered"
stem = "Krinik_Oblivion_Mod_Pack_0_4_0"
folder = O/"_work/plan96"/stem
tools = O/"tools/pack040"
world = runpy.run_path(str(tools/"world96.py"))
load = lambda f: json.loads(f.read_bytes())
candidate = load(folder/"catalog.json")
base = load(O/"releases/0.4.0"/stem/"catalog.json")


def edition(cat, target, lang):
    profile, = [p for p in cat["profiles"] if p["id"]==target and p["language"]==lang]
    arts = [cat["artifacts"][k] for k in profile["artifacts"]]
    assert len({a["path"].casefold() for a in arts}) == len(arts)
    return profile,{a["path"]:a["sha256"] for a in arts}


def check_payloads():
    for sha in {x["sha256"] for x in candidate["artifacts"].values()}:
        with (folder/"payload"/sha).open("rb") as f:
            assert hashlib.file_digest(f,"sha256").hexdigest()==sha,sha
    print("Payload checksums OK")


def parts(lang):
    assert edition(base,"fixed",lang)==edition(candidate,"fixed",lang)
    new,arts=edition(candidate,"full",lang)
    old,previous=edition(base,"full",lang)
    added=world["EARLY"]+world["LATE"]
    assert [n for n in new["plugins"] if n not in added]==old["plugins"]
    assert [n for n in new["plugins"] if n in added]==added
    paths={Path(p).name:folder/"payload"/h for p,h in arts.items()}
    for key in previous:
        if Path(key).name not in {"Plugins.txt","MagicLoader_P.pak","MagicLoader_P.ucas","MagicLoader_P.utoc","ML_LocRes_P.pak"}:
            assert arts[key]==previous[key],key
    assert paths["Plugins.txt"].read_text("utf8").splitlines()==new["plugins"]
    print(lang,len(arts),"files",len(new["plugins"]),"plugins")
    return paths


def fields(body):
    pos=0
    while pos<len(body):
        k,n=struct.unpack_from("<4sH",body,pos)
        pos+=6
        if k==b"XXXX":
            n=struct.unpack_from("<I",body,pos)[0]
            k=body[pos+4:pos+8]
            pos+=10
        assert pos+n<=len(body)
        yield k,body[pos:pos+n]
        pos+=n


def records(path):
    raw=path.read_bytes()
    pos=0
    result={}
    while pos<len(raw):
        t,n,fl,i,_=struct.unpack_from("<4sIIII",raw,pos)
        pos+=20
        if t==b"GRUP":
            continue
        v=raw[pos:pos+n]
        pos+=n
        if fl & 0x40000:
            v=zlib.decompress(v[4:])
        result[i]=list(fields(v))
    assert pos==len(raw)
    return result


def verify_mods(f):
    r=lambda k:records(f[world[k]])
    wild,water,compat=r("WILD"),r("WATER"),r("PATCH")
    assert [v for k,v in water[0] if k==b"MAST"]==[b"Oblivion.esm\0",b"ORWOUnleveled.esp\0"]
    assert len(water)==12
    for i,fs in water.items():
        if not 0<i<0x1000000:
            continue
        assert dict(fs)[b"LVLD"]==dict(wild[i])[b"LVLD"]
        ids=[int.from_bytes(v[4:8],"little") for k,v in fs if k==b"LVLO"]
        assert sum(x>>24==2 for x in ids)*4==len(ids)
        assert any(x>>24==1 for x in ids)
        assert all(x in water if x>>24==2 else (x+0x1000000 in wild if x>>24==1 else x>>24==0) for x in ids)
    lodge=r("LODGE")
    assert 0x1e904 not in lodge and dict(lodge[0xd00f8ca])[b"NAME"]==struct.pack("<I",0xd011502)
    assert 0x1e904 in wild and 0xd011502 in lodge
    assert 0x1540d not in lodge and 0x600f173 not in lodge
    assert dict(lodge[0x0d000805])[b"EDID"]==b"KrinikWitherHome\0" and 0x0d000806 in lodge
    assert load(f["WithersLodge.json"])["CellMap"]["0805"].endswith("/L_FrostcragSpire01")
    assert sum(dict(fs).get(b"XACN",b"").rstrip(b"\0")==b"L_KrinikWitherHome" for fs in lodge.values())==1963
    lamps=r("LAMPS")
    assert not ({i|0x1000000 for i in world["LIGHTS"]} & lamps.keys())
    assert sum(dict(fs).get(b"NAME")==struct.pack("<I",0x11f9) for fs in lamps.values())==223-len(world["LIGHTS"])
    assert struct.unpack_from("<3f",dict(lamps[0x0100162b])[b"DATA"])==(111834.,91761.,7258.)
    for plugin, expected in (("WithersLodge",1),("ORWOUnleveled",18),("Dangerous Waters",3)):
        names={i & 0xFFFFFF for i in records(f[plugin+".esp"]) if i>>24}
        table=f[plugin+".ini"].read_text("ascii").splitlines()
        assert table[0]=="[Meshes]" and len(table)==expected+1
        mapped={int(row.split("=")[0],16) for row in table[1:]}
        assert len(mapped)==expected and mapped<=names
        assert all("=/Game/Forms/" in row for row in table[1:])
    uorp=r("UORP")
    for i in world["TRAP_IDS"]:
        before,after=dict(uorp[i]),dict(r("TRAPS")[i])
        assert len(after[b"SCDA"])==len(before[b"SCDA"])+6
        assert after[b"SCTX"].replace(b" * fTrapDamageMultHex",b"")==before[b"SCTX"]
        assert struct.unpack_from("<I",after[b"SCHR"],8)[0]==len(after[b"SCDA"])
    for i in (0x3154f,0x31550):
        assert dict(compat[i])[b"SCRI"]==dict(uorp[i])[b"SCRI"][:3]+b"\x03"
    for i in (0x9ac1,0x24616):
        assert dict(compat[i])[b"PKID"][-1]==2
    robes=records(f["RobesUnlocker.esp"])
    clothes=r("PRICES")
    for i in clothes.keys() & (robes.keys()|uorp.keys())-{0}:
        other=robes.get(i) or uorp[i]
        clean=lambda rows:[(t,v[4:] if t==b"DATA" else v) for t,v in rows]
        assert clean(clothes[i])==clean(other),hex(i)
    print("Compatibility checks OK")


def script_shape(b):
    pos=0
    opcodes=[]
    while pos < len(b):
        tag,n=struct.unpack_from("<HH",b,pos)
        if tag==28:
            n=0
        body=b[pos+4:pos+4+n]
        pos+=4+n
        if tag==16:
            assert struct.unpack_from("<I",body,2)[0]==len(b)-pos
            body=body[:2]+body[6:]
        opcodes.append((tag,None if tag in (4096,4185) else body))
    assert pos==len(b)
    return opcodes


def check_text(en,ru):
    global all_keys
    all_keys={}
    modules=sorted((tools/"KrinikOblivionRussianLocalisation/plan96").glob("*.json"))
    compose=runpy.run_path(str(O/"github/mods/KrinikOblivionRussianLocalisation/build.py"))["compose"]
    for p in modules:
        mod=load(p)
        n=mod["plugin"]
        recipe="KrinikOblivionRussianLocalisation_"+p.name
        assert recipe not in en
        entry=load(ru[recipe])
        assert entry["RequiresActivePlugin"]==[n]
        assert not all_keys.keys() & entry["NewStrings"].keys()
        assert len(entry["NewStrings"])==len(mod["fields"])+len(mod.get("messages",{}))
        all_keys.update(entry["NewStrings"])
        assert compose("en",[n],{},{n:en[n].read_bytes},[mod])==({},{})
        assert compose("ru",[],{},{n:en[n].read_bytes},[mod])==({},{})
    assert len(all_keys)==218
    orig=records(en[world["TRAVEL"]])
    for i,rows in records(ru[world["TRAVEL"]]).items():
        z=dict(rows)
        if b"SCDA" in z and b"SCTX" in z and b"LOC_SC_KR" in z[b"SCTX"]:
            assert script_shape(z[b"SCDA"])==script_shape(dict(orig[i])[b"SCDA"])
            assert struct.unpack_from("<I",z[b"SCHR"],8)[0]==len(z[b"SCDA"])
            for key in all_keys:
                if key.startswith("LOC_SC_KR"):
                    assert z[b"SCTX"].count(key.encode())==z[b"SCDA"].count(key.encode())
    with tempfile.TemporaryDirectory(dir=K/".work/komp_research/plan96") as tmp:
        dst=Path(tmp)/"cooked"
        sp.run([K.parent/"_tools/repak/repak.exe","unpack",ru["ML_LocRes_P.pak"],"-o",dst,"-q"],check=True)
        cooked=strings(next(dst.rglob("ru/Game.locres")))
        assert cooked==all_keys, [k for k in all_keys if cooked.get(k)!=all_keys[k]][:5]
        print("Verified",len(cooked),"RU keys in Game.locres")


def strings(file):
    # MagicLoader 2.9b writes the unversioned UE string table.
    data = BytesIO(file.read_bytes())
    def integer():
        return struct.unpack("<i",data.read(4))[0]
    def string():
        size = integer()
        if size < 0:
            return data.read(-size*2).decode("utf-16le").rstrip("\0")
        return data.read(size).decode("utf8").rstrip("\0")
    result = {}
    for _ in range(integer()):
        namespace = string()
        for _ in range(integer()):
            key = string()
            integer()
            value = string()
            if key in all_keys:
                assert key not in result, (namespace,key)
                result[key] = value
    assert not data.read(1)
    return result


if __name__ == "__main__":
    check_payloads()
    en,ru=parts('en'),parts('ru')
    verify_mods(en)
    verify_mods(ru)
    check_text(en,ru)
