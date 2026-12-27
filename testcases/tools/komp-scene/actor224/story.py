"""Compare the Full recipe immediately before creature management with the installed one."""
from pathlib import Path
import runpy,hashlib,json,re
from functools import lru_cache

root=Path(__file__).resolve().parents[4]
pack=root.parent/"OblivionRemastered"
game=Path("D:/Games/Oblivion/Oblivion_Remastered")
W=runpy.run_path(str(pack/"tools/pack040/world96.py"))
M=runpy.run_path(str(pack/"github/mods/KrinikOblivionLevelingSystem/build.py"))
name=M["NAME"]
old="ac7dd6c7c5c5f0337035bf96e8b98163b9583490284a3823b14e40a8db79b2c6"
pin=json.loads((game/".komp/installation.json").read_bytes())["recipeId"].lower()

def require(ok,where):
    if not ok:
        raise ValueError(where)

def load(digest):
    folder=pack/"_work"/("menu125-"+digest[:12])/"Krinik_Oblivion_Mod_Pack_0_4_0"
    raw=(folder/"catalog.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest()==digest,"catalogue")
    cat=json.loads(raw)
    result={}
    for profile in cat["profiles"]:
        files={}
        for key in profile["artifacts"]:
            a=cat["artifacts"][key]
            if a["path"].lower().endswith((".esp",".esm")):
                files[Path(a["path"]).name]=a["sha256"]
        result[profile["id"],profile["language"]]=(profile["plugins"],files)
    return result,folder

def inspect(body):
    records={}
    def collect(tag,i,rows):
        require(tag not in (b"QUST",b"SCPT",b"DIAL",b"INFO",b"ACHR"),(tag,i))
        if tag!=b"TES4":
            require(i not in records,("duplicate",i))
            records[i]=tag,rows
    W["rewrite"](body,collect)
    masters=[v for t,v in W["fields"](body[20:20+W["u32"](body,4)]) if t==b"MAST"]
    @lru_cache(None)
    def normalized(fid):
        if not fid:return None
        slot=fid>>24
        if slot<len(masters):
            return masters[slot],fid&0xffffff
        require(slot==len(masters),("bad master",hex(fid)))
        t,rows=records[fid]
        require(t==b"LVLI",("unexpected local dependency",t))
        return tuple(fields(rows,False))
    def fields(rows,include_name):
        for k,v in rows:
            if k==b"EDID" and not include_name:continue
            if k in M["LINKS"]:
                off=4 if k==b"LVLO" else 0
                yield k,v[:off],normalized(W["u32"](v,off)),v[off+4:]
            else:yield k,v
    npcs={}
    for fid,(tag,rows) in records.items():
        if tag!=b"NPC_":continue
        key=dict(rows)[b"EDID"]
        require(fid>>24==len(masters),("NPC override",key))
        require(key not in npcs,("duplicate actor",key))
        require(re.fullmatch(rb"KOLS(?:Bandit|Dremora)[A-Za-z0-9]+L\d+\0",key),key)
        npcs[key]=tuple(fields(rows,True))
    return npcs

if __name__=="__main__":
    a,prior=load(old)
    b,current=load(pin)
    require(a.keys()==b.keys(),"profiles")
    for profile,(order,files) in a.items():
        order2,files2=b[profile]
        require(order==order2 and files.keys()==files2.keys(),profile)
        require(all(files[key]==files2[key] for key in files if key!=name),profile)
        if profile[0]=="fixed":require(files==files2,"Fixed")
    expected=inspect((prior/"payload"/a["full","ru"][1][name]).read_bytes())
    for lang in ("en","ru"):
        body=(current/"payload"/b["full",lang][1][name]).read_bytes()
        require(hashlib.sha256(body).hexdigest()==b["full",lang][1][name],lang)
        actual=inspect(body)
        require(expected.keys()==actual.keys() and len(actual)==10912,"NPC set")
        for key,rows in expected.items():require(rows==actual[key],key)
        print(lang,len(actual),"unchanged generated bandit/Dremora records including nested inventory, no NPC overrides or quest records")
