"""Read back and solve all reachable encounter probabilities without a random sample."""
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import runpy
import struct
import subprocess as sp
import shutil

ROOT = Path(__file__).resolve().parents[3] / "OblivionRemastered"
MOD = ROOT / "github/mods/KrinikOblivionNPCManager"
M = runpy.run_path(str(MOD/"build.py"))
W = runpy.run_path(str(ROOT/"tools/pack040/world96.py"))
STEM = "Krinik_Oblivion_Mod_Pack_0_4_0"
load = lambda f: json.loads(f.read_bytes())
settings = load(MOD/"settings.json")


def bundle(variant, lang):
    root = ROOT/"_work"/variant/STEM
    cat = load(root/"catalog.json")
    profile, = [p for p in cat["profiles"] if p["id"]=="full" and p["language"]==lang]
    arts = {Path(a["path"]).name: a for k in profile["artifacts"] if (a:=cat["artifacts"][k])}
    def read(name):
        a = arts[name]
        data = (root/a["source"]).read_bytes()
        assert hashlib.sha256(data).hexdigest()==a["sha256"]
        return data
    assert read("Plugins.txt").decode().splitlines()==profile["plugins"]
    return cat, profile["plugins"], read


def rows(fields):
    return [struct.unpack("<H2xIH2x",v) for t,v in fields if t==b"LVLO"]


def test():
    baseline,_,read=bundle("plan96","en")
    wild,water=read(W["WILD"]),read(W["WATER"])
    raw=next((ROOT/"source").glob("309-937986a9f6aeac93.7z"))
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==M["CRISIS"]
    crisis=sp.check_output([shutil.which("7z") or r"C:\Program Files\7-Zip\7z.exe","x","-so",str(raw),"*.esp","-r"])
    orig=W["index"](wild,b"LVLC")
    source=W["index"](crisis,b"LVLC")
    habitats={i for i in source if i<0x1000000}
    waters=set(W["index"](water,b"LVLC"))
    assert len(habitats)==11 and len(waters)==8 and not habitats & waters
    for phase,p in zip(("before","heir","shrine","paradise","finale"),(1,4,8,4,2),strict=True):
        body=M["compile_lists"](W,wild,water,crisis,settings,phase)
        cat=W["index"](body,b"LVLC")
        assert {k for k in cat if k<0x1000000}==habitats|waters
        assert [v.decode().rstrip("\0") for t,v in W["index"](body,b"TES4")[0] if t==b"MAST"]==[
            "Oblivion.esm","Knights.esp",W["WILD"],W["WATER"]]
        for k,r in cat.items():
            n=dict(r)[b"EDID"].decode()
            if k>>24==4:
                for species,max_count in dict(wolves=8,boars=5,deer=10,bears=3,strong=3,daedra=3).items():
                    if n.startswith("KrinikNPC"+species+"_"):
                        assert {c for _,_,c in rows(r)}==set(range(1,max_count+1))
                        assert len({i for _,i,_ in rows(r)})==1
            for _,i,c in rows(r):
                if i>>24==4:
                    assert i in cat and c==1
                if i>>24==2:
                    assert i in orig
            assert len(rows(r))<=200
        for level in (1,9,10,14,17,18,25):
            @lru_cache(None)
            def probability(i, managed):
                if i>>24==3:
                    return (1,0,1)
                r=cat.get(i) if managed else None
                if r is None:
                    r=orig.get(i)
                if r is None:
                    return (1,0,0)
                if dict(r)[b"EDID"].startswith(b"KrinikNPCdaedra_"):
                    return (1,1,0)
                choices=[a for a in rows(r) if a[0]<=level]
                if not dict(r)[b"LVLF"][0]&1:
                    choices=[x for x in choices if x[0]==max(y[0] for y in choices)]
                assert choices
                result=[probability(child,managed) for _,child,_ in choices]
                return tuple(sum(values)*(100-dict(r)[b"LVLD"][0])/100/len(result)
                             for values in zip(*result))
            for k in habitats|waters:
                occupied,daedra,new_water=probability(k,True)
                assert abs(occupied-probability(k,False)[0])<1e-8,(k,level,occupied)
                assert abs(daedra/occupied-(p/100 if k in habitats else 0))<1e-8
                assert abs(new_water/occupied-(1/8 if k in waters else 0))<1e-8
                if k in habitats:
                    assert [a[0] for a in rows(cat[k])]==[a[0] for a in rows(orig[k])]
        print(phase,p,"%",len(cat),"lists",len(body),"bytes")
        if phase=="shrine":
            for lang in ("en","ru"):
                recipe,plugins,get=bundle("npc_shrine_lived",lang)
                assert plugins[-1]==M["NAME"] and get(M["NAME"])==body
                # The only ESP allowed to override the global world rate is the chosen one.
                writers={}
                for plugin in plugins:
                    if plugin in recipe["stockPlugins"]:
                        continue
                    glob=W["index"](get(plugin),b"GLOB").get(0x3a)
                    if glob:
                        writers[plugin]=struct.unpack("<f",dict(glob)[b"FLTV"])[0]
                assert writers=={"AdjustedTimescale_10.esp":10.0}, writers
                print(lang, "TimeScale", writers)
                for item in baseline["profiles"]:
                    if item["id"]=="fixed":
                        assert item in recipe["profiles"]
                        for key in item["artifacts"]:
                            assert baseline["artifacts"][key]==recipe["artifacts"][key]
    for phase,cfg in [("bad",settings),("before",dict(settings,waterFraction=[8,1])),
                      ("before",dict(settings,daedraPercent=dict(settings["daedraPercent"],heir=-1)))]:
        try:
            M["compile_lists"](W,wild,water,crisis,cfg,phase)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")


if __name__=="__main__":
    test()
