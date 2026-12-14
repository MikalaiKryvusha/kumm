"""Read the actual private ring controllers and execute the packaged altar callbacks."""
from pathlib import Path
import runpy
import struct
import subprocess
import tempfile
import hashlib

lib=runpy.run_path(str(Path(__file__).with_name("komp040_world96.py")),run_name="testlib")
O,K,w=lib["O"],lib["K"],lib["world"]
trial=O/"_work/arcana113"/lib["stem"]
cat=lib["load"](trial/"catalog.json")
base=lib["load"](O/"_work/settlements112"/lib["stem"]/"catalog.json")
read=w["index"]
word=lambda i:struct.pack("<H",i)
uint=lambda b:int.from_bytes(b,"little")


def events(code):
    assert code.startswith(b"\x1d\0\0\0")
    pos=4
    result={}
    while pos<len(code):
        tag,length,kind,n=struct.unpack_from("<HHHI",code,pos)
        assert tag==16 and n>3
        pos+=length+4
        block=code[pos:pos+n]
        assert block.endswith(b"\x11\0\0\0") and len(block)==n
        pos+=n
        result[kind]=block[:-4]
    return result


def verify(blob):
    rings=read(blob,b"CLOT")
    scripts=read(blob,b"SCPT")
    quests=read(blob,b"QUST")
    assert len(rings)==263 and len(quests)==2 and b"RingConfigQuest" not in blob
    assert {0x38011,0x7872c,0x97153,0x1005e36,0x30091c6} <= set(rings)
    assert all(not dict(r)[b"BMDT"][0]&192 for r in rings.values())
    assert len(read(blob,b"GLOB"))==264
    removals={}
    for fid in (0x5001b9a,0x5001b9b):
        controller=scripts[fid]
        events_by_mode=events(dict(controller)[b"SCDA"])
        assert events_by_mode[0]==events_by_mode[1]
        refs=[uint(v) for k,v in controller if k==b"SCRO"]
        data=events_by_mode[0]
        pos=13
        while data[pos:pos+2]==word(22):
            assert data[pos:pos+10]==bytes.fromhex("16000d00020009002047")
            mark=uint(data[pos+10:pos+12])
            assert data[pos+12:pos+17]==b" 1 =="
            assert data[pos+17:pos+28]==bytes.fromhex("1500070047")+word(mark)+b"\x02\0 0"
            assert data[pos+28:pos+39]==bytes.fromhex("1c000100ef100500010072")
            target=uint(data[pos+39:pos+41])
            assert data[pos+41:pos+45]==word(25)+word(0)
            assert refs[mark-1] not in removals
            removals[refs[mark-1]]=(refs[target-1],refs[1])
            pos+=45
        assert data[pos:]==bytes.fromhex("371005000100720200")
    assert len(removals)==263
    flags={}
    for fid,r in rings.items():
        script=scripts[uint(dict(r)[b"SCRI"])]
        refs=[uint(v) for k,v in script if k==b"SCRO"]
        d=dict(script)
        assert w["u32"](d[b"SCHR"],8)==len(d[b"SCDA"])
        blocks=events(d[b"SCDA"])
        counter=word(refs.index(0x5000ce7)+1)
        assert b"G"+counter+b" 1 +" in blocks[4] and b"G"+counter+b" 1 -" in blocks[5]
        branch=b" G"+counter+b" 5 >="
        assert blocks[4].count(branch)==1 and b"LOC_SC_KR_RingsLimitFour" in blocks[4]
        flag=refs[-1]
        assert b"G"+word(len(refs))+b"\x02\0 1" in blocks[4]
        assert b"G"+word(len(refs))+b"\x02\0 0" in blocks[5]
        target,quest=removals[flag]
        assert target==fid and quest in quests and b"\x36\x10\x05\0\x01\0r"+word(refs.index(quest)+1) in blocks[4]
        flags[fid]=flag
        if fid in (0xca128,0x9844a,0x92abb,0x92aba,0x92ab9):
            assert 6 in blocks and any(i>>24==4 for i in refs)
    # Two distinct over-limit events before the next menu/game tick.
    items=list(sorted(rings))
    for fifth,sixth in ((items[5],items[6]),(items[18],items[-1]),(items[-4],items[-3])):
        equipped=set(items[:4]+[fifth,sixth])
        for mark in {flags[fifth],flags[sixth]}:
            equipped.remove(removals[mark][0])
        assert equipped==set(items[:4])


for lang in ("en","ru"):
    edition=lib["edition"]
    assert edition(cat,"fixed",lang)==edition(base,"fixed",lang)
    current,a=edition(cat,"full",lang)
    files={Path(k).name:trial/"payload"/v for k,v in a.items()}
    assert current["plugins"]==edition(base,"full",lang)[0]["plugins"]+["UnlimitedRingsRedux.esp"]
    raw=files["UnlimitedRingsRedux.esp"].read_bytes()
    verify(raw)
    for mutation in (raw.replace(b" 5 >=",b" 6 >=",1),raw.replace(b"\x1c\0\x01\0\xef\x10\x05\0",b"\x1c\0\x01\0\xee\x10\x05\0",1)):
        assert mutation!=raw
        try:verify(mutation)
        except AssertionError:pass
        else:raise AssertionError("Corruption accepted")
    directory="OblivionRemastered/Binaries/Win64/ue4ss/Mods/"
    assert (trial/"payload"/a[directory+"mods.txt"]).read_bytes().count(b"DynamicMagicCrafting : 1")==1
    inputs=[trial/"payload"/a[directory+"DynamicMagicCrafting/Scripts/"+file] for file in ("main.lua","config.lua","OBRConsole.lua")]
    subprocess.run(["lua",Path(__file__).with_name("komp040_craft113.lua"),*inputs],check=True)
    with tempfile.TemporaryDirectory(dir=K/".work/tmp") as tmp:
        dst=Path(tmp)/"decoded"
        subprocess.run([K.parent/"_tools/repak/repak.exe","unpack",files["ML_LocRes_P.pak"],"-o",dst,"-q"],check=True)
        parse=lib["strings"]
        keys=lib["load"](files[f"UnlimitedRingsRedux_{lang}.json"])["NewStrings"]
        parse.__globals__["all_keys"]=keys
        assert parse(next(dst.rglob(lang+"/Game.locres")))==keys
    print(lang,len(a),"files",len(current["plugins"]),"plugins")
print("PASS arcana113", hashlib.sha256((trial/"catalog.json").read_bytes()).hexdigest())
