"""Verify the assembled towns trial and cooked localization in both Full languages."""
import hashlib
import json
from pathlib import Path
import re
import runpy
import struct
import subprocess
import tempfile

lib = runpy.run_path(str(Path(__file__).with_name("komp040_world96.py")),run_name="testlib")
K,O,w = lib["K"],lib["O"],lib["world"]
root = O / "_work/settlements112" / lib["stem"]
cat = lib["load"](root/"catalog.json")
base = lib["load"](O/"_work/balance111"/lib["stem"]/"catalog.json")
pin = lib["load"](O/"tools/pack040/settlements112_sources.json")
u32 = w["u32"]
game = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
stage_key = bytes.fromhex("1c00010002100a000200720c006e01000000")


def doors(records, count):
    pairs = {fid:u32(dict(r)[b"XTEL"]) for fid,r in records.items() if b"XTEL" in dict(r)}
    assert len(pairs) == 2*count and all(dest!=src and pairs.get(dest)==src for src,dest in pairs.items())
    expected = {6: {(0x1001e24,0x1001e25),(0x1000f69,0x1000f6a),(0x1000f65,0x1000f6e),
                    (0x1000ed3,0x1000ef1),(0x1002d9c,0x1002d9f),(0x10016bc,0x10016ee)},
                2: {(0xc00621e,0xc00623a),(0xc01202b,0xc012e2b)}}[count]
    assert {(i,j) for i,j in pairs.items() if i<j} == expected


def script_text(rows, expected, translations):
    fields = dict(rows)
    source = re.findall(rb'LOC_SC_KR[A-F0-9]{18}',fields[b"SCTX"])
    code = fields[b"SCDA"]
    assert u32(fields[b"SCHR"],8)==len(code)
    pos, compiled = 4, []
    while pos < len(code):
        op,n = struct.unpack_from("<HH",code,pos)
        assert op == 16
        end = pos+4+n+u32(code,pos+6)
        assert end<=len(code) and code[end-4:end]==b"\x11\0\0\0"
        pos += 4+n
        while pos<end:
            op,size = struct.unpack_from("<HH",code,pos)
            if op==28:size=0
            if op in (4096,4185):
                body = code[pos+4:pos+4+size]
                compiled += re.findall(rb"\x01\x00\x1b\x00(LOC_SC_KR[A-F0-9]{18})",body)
            pos+=4+size
        assert pos==end
    assert compiled==source and len(source)==expected
    assert all(k.decode() in translations for k in compiled)


def verify_tower(tower, original, travel, guild):
    assert 0x16487 not in tower and 0x1000d50 not in tower
    for i in [0x6f664,0x1003ef3]:
        lock = dict(tower[i])[b"XLOC"]
        assert lock[0]==100 and u32(lock,4)==0x1000d50
    assert b"XAAG" in dict(tower[0x1003ef3])
    initial = dict(tower[0x1000d54])
    assert b"FrostcragSpireKey" not in initial[b"SCTX"]
    assert bytes.fromhex("1c00020002100a0002007209006e01000000") not in initial[b"SCDA"]
    assert initial[b"SCDA"][18:20] == b"\x03\0"
    assert u32(initial[b"SCHR"],8)==len(initial[b"SCDA"])
    lib["script_shape"](initial[b"SCDA"])
    assert 0xc03c not in tower
    quest = guild[0xc03c]
    origin = original[0xc03c]
    at = origin.index((b"INDX",b"d\0"))
    assert quest[:at]==origin[:at]
    start = next(j for j in range(at,len(origin)) if origin[j][0]==b"SCHR")
    assert quest[:start]==origin[:start]
    assert quest[start+3:start+14]==origin[start+3:start+14]
    masters = [v for k,v in guild[0] if k==b"MAST"]
    slot = masters.index(b"DLCFrostcrag.esp\0")
    assert quest[start+14]==(b"SCRO",w["number"](slot<<24|0xd50))
    assert quest[start+15:]==origin[start+14:]
    assert quest[start+1][1]==origin[start+1][1]+stage_key
    assert u32(quest[start][1],4)==12 and u32(quest[start][1],8)==len(quest[start+1][1])
    script = travel[0x5005341]
    refs = [u32(v) for k,v in script if k==b"SCRO"]
    cond = b" X\x3a\x10\x05\0\x01\0r"+struct.pack("<H",refs.index(0xc03c)+1)+b" 100 >= &&"
    assert dict(script)[b"SCDA"].count(cond)==2


def check_pasture(f):
    b = f.read_bytes()
    pos, count, parents = 0, 0, []
    while pos < len(b):
        tag,size,flags,fid,_=struct.unpack_from("<4sIIII",b,pos)
        if tag==b"GRUP" and flags==0x0c000876:
            parents.append(fid)
        if tag==b"ACRE" and 0xc000f40<=fid<=0xc000f54 and not flags&0x800:
            count+=1
        pos+=20+(0 if tag==b"GRUP" else size)
    assert count==6 and sorted(parents)==[6,8,9], (count,parents)
    refs=w["index"](b,b"REFR")
    assert sum(dict(r).get(b"XACN",b"").rstrip(b"\0")==b"L_KrinikShepherdHome" for r in refs.values())==142
    doors(refs,2)


def negative(call):
    try:
        call()
    except AssertionError:
        return
    raise AssertionError("Corruption accepted")


def check(lang):
    edition=lib["edition"]
    assert edition(base,"fixed",lang)==edition(cat,"fixed",lang)
    current,assets=edition(cat,"full",lang)
    assert current["plugins"]==edition(base,"full",lang)[0]["plugins"]+[
        Path(pin[str(n)][3]).name for n in (4400,2727,3876,3967,4497,4043)]+["Sheep.esp",pin["2471"][3]]
    f={Path(p).name:root/"payload"/sha for p,sha in assets.items()}
    assert f["Plugins.txt"].read_text("utf8").splitlines()==current["plugins"]
    read=lambda name: lib["records"](f[name])
    uorp=read(w["UORP"])
    markers=read("No Starting Map Markers.esp")
    homes=read("HouseBasements.esp")
    doors(homes,6)
    negative(lambda: doors({i:r for i,r in homes.items() if i!=0x1001e24},6))
    swapped = dict(homes)
    for x,y in [(0x1001e24,0x1000f6a),(0x1000f69,0x1001e25)]:
        for i,j in [(x,y),(y,x)]:
            swapped[i]=[(k,w["number"](j)+v[4:] if k==b"XTEL" else v) for k,v in homes[i]]
    negative(lambda:doors(swapped,6))
    for i in (0x823,0x2ff48,0x302ea):
        assert dict(homes[i])[b"XCLL"]==dict(uorp[i])[b"XCLL"]
    gardens=read("Miauras Elven Gardens.esp")
    assert gardens[0x2c10b]==markers[0x2c10b]
    assert set(w["index"](f["Miauras Elven Gardens.esp"].read_bytes(),b"CELL"))==set(range(0x1bcf4,0x1bcf8))
    bruma=read("ClutteredBruma.esp")
    assert dict(bruma[0x15da4])[b"XOWN"]==w["number"](0x15d83)
    assert not {0xaa01c,0xaa01d,0x90034a2} & bruma.keys()
    sheep=read("Sheep.esp")
    outer=read("OuterSuburbs_AIO.esp")
    assert 0x812 not in sheep and 0x812 in outer
    assert 0x82de5 not in sheep and 0x82de5 not in outer and 0x3ab7a not in outer and 0x25740 not in sheep
    assert sheep[0x23777]==markers[0x23777]==homes[0x23777]
    assert u32(dict(outer[0x2006000])[b"NAME"])==u32(dict(outer[0x2006002])[b"XOWN"])
    assert u32(dict(sheep[0xc006221])[b"NAME"])==u32(dict(sheep[0xc00621e])[b"XOWN"])
    check_pasture(f["Sheep.esp"])
    def room_check(mapping):
        cell, = [i for i,r in sheep.items() if dict(r).get(b"EDID")==b"KrinikShepherdHome\0"]
        assert mapping == {f"{cell&0xffffff:04X}":"/Game/Maps/Interiors/L_Toddtest"}
    negative(lambda:room_check({"353E":"/Game/Maps/Interiors/L_Toddtest"}))
    keys={}
    for stem,target in (("Sheep",sheep),("OuterSuburbs_AIO",outer),("ClutteredBruma",bruma)):
        ini=f[stem+".ini"].read_text("utf8")
        ids=[int(l.split("=")[0],16) for l in ini.splitlines() if "=" in l and not l.startswith(";")]
        assert len(ids)==len(set(ids)) and set(ids)<={i&0xffffff for i in target if i>>24}
        if stem=="ClutteredBruma":continue
        config=lib["load"](f[stem+"_"+lang+".json"])
        if stem=="Sheep":room_check(config["CellMap"])
        assert config["RequiresActivePlugin"]==[stem+".esp"]
        fields = {v.rstrip(b"\0") for r in target.values() for k,v in r if k==b"FULL"}
        for key,text in config["NewStrings"].items():
            assert key not in keys and (key.startswith("LOC_SC_") or key.encode() in fields)
            keys[key]=text
    assert len(keys)==60
    for i, count in [(0x2004b2d,5),(0x2005e24,4),(0x2005e57,1),(0x2006dd2,5)]:
        script_text(outer[i],count,keys)
        wrong = [(k,v.replace(b"LOC_SC", b"BAD_SC",1) if k==b"SCDA" else v) for k,v in outer[i]]
        negative(lambda:script_text(wrong,count,keys))
    verify_tower(read(pin["2471"][3]),uorp,read("BetterCyrodiilTravel.esp"),read("KrinikMapQuest.esp"))
    with tempfile.TemporaryDirectory(dir=K/".work/tmp") as tmp:
        dst=Path(tmp)/"unpacked"
        subprocess.run([K.parent/"_tools/repak/repak.exe","unpack",f["ML_LocRes_P.pak"],"-o",dst,"-q"],check=True)
        parse=lib["strings"]
        parse.__globals__["all_keys"]=keys
        result=parse(next(dst.rglob(lang+"/Game.locres")))
        assert result==keys, (lang, list(keys.keys()-result.keys())[:5])
    print(lang,len(assets),"files",len(current["plugins"]),"plugins,",len(keys),"cooked strings")


if __name__=="__main__":
    for language in ("ru","en"):
        check(language)
    print("PASS Full settlements",hashlib.sha256((root/"catalog.json").read_bytes()).hexdigest())
