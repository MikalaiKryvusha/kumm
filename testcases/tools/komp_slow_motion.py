"""KOMP Full test main. Rehearse the two-file migration on copies before writing. Bug 203."""
from pathlib import Path
import copy
import hashlib
import json
import os
import runpy
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[2]
GAME=Path("D:/Games/Oblivion/Oblivion_Remastered")
PACK="Krinik_Oblivion_Mod_Pack_0_4_0"
CAT=PACK+"/catalog.json"
REC=".komp/installation.json"
BIN="OblivionRemastered/Binaries/Win64/"
MOD="KrinikOblivionSlowMotion"
OLD=BIN+"ue4ss/Mods/KillSlowMotion/"
NEW=BIN+"MSPR/mods/"+MOD
LEGACY=(OLD+"enabled.txt",OLD+"Scripts/main.lua")
FILES=(NEW+".dll",NEW+"/version.json")
TARGETS=LEGACY+FILES+(CAT,REC)
DIAGNOSTIC="1102c3102378f12fb50cb48121ca12fb9f7babb2717a240e79a0b3fd1995c2da"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(ok,reason):
    if not ok: raise ValueError(reason)

def paths(cat,p):
    return {cat["artifacts"][k]["path"]:k for k in p["artifacts"]}

def updated(cat,bodies):
    result=copy.deepcopy(cat)
    removed=set()
    langs=[]
    for p in result["profiles"]:
        view=paths(result,p)
        require(len(view)==len(p["artifacts"]),"duplicate path")
        owned={k for k in view if k.startswith((OLD,NEW))}
        if p["id"]=="fixed":
            require(not owned,"Fixed must stay clean")
            continue
        require(p["id"]=="full" and BIN+"hid.dll" in view,"missing Full Mainspring")
        require(owned in (set(LEGACY),set(FILES)),"unexpected mod inventory")
        langs.append(p["language"])
        for path in sorted(owned):
            key=view[path]
            require(result["artifacts"][key].get("original") is None,"vanilla file")
            p["artifacts"].remove(key)
            removed.add(key)
    require(sorted(langs)==["en","ru"],"Full languages")
    for key in removed:
        require(all(key not in p["artifacts"] for p in result["profiles"]),"shared with Fixed")
        del result["artifacts"][key]
    for path in FILES:
        sha=digest(bodies[path])
        key="full/"+path
        require(key not in result["artifacts"],"foreign key")
        result["artifacts"][key]=dict(path=path,source="payload/"+sha,size=len(bodies[path]),sha256=sha,original=None)
        for p in result["profiles"]:
            if p["id"]=="full":p["artifacts"].append(key)
    for old,new in zip(cat["profiles"],result["profiles"]):
        before,after=paths(cat,old),paths(result,new)
        if old["id"]=="fixed":require(old==new,"fixed profile changed")
        require({k:v for k,v in before.items() if k not in TARGETS}==
                {k:v for k,v in after.items() if k not in TARGETS},"unrelated change")
    return result

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as tmp:
        tmp.write(data)
    try:os.replace(tmp.name,path)
    finally:Path(tmp.name).unlink(missing_ok=True)

def recover(game,backup):
    """A pending journal precedes the first installed write. Keep foreign edits intact."""
    plan=json.loads((backup/"pending.json").read_bytes())
    old={x:(backup/x).read_bytes() for x in TARGETS if x in plan["before"]}
    require({x:digest(v) for x,v in old.items()}==plan["before"],"backup corrupt")
    for x in TARGETS:
        path=game/x
        sha=digest(path.read_bytes()) if path.exists() else None
        require(sha in (plan["before"].get(x),plan["after"].get(x)),"foreign edit "+x)
    for x in TARGETS:
        if x in old:
            write(game/x,old[x])
            ns=plan["timestamps"][x]
            os.utime(game/x,ns=(ns,ns))
        else:(game/x).unlink(missing_ok=True)
    require({x:(game/x).read_bytes() for x in TARGETS if (game/x).is_file()}==old,"rollback failed")
    (backup/"pending.json").rename(backup/"recovered.json")

def migrate(game,bodies,backup,fail=False):
    old={x:(game/x).read_bytes() for x in TARGETS if (game/x).is_file()}
    cat=json.loads(old[CAT]); rec=json.loads(old[REC])
    require((rec["profile"],rec["language"])==("full","ru") and rec["recipeId"].lower()==digest(old[CAT]),"unexpected receipt")
    view=paths(cat,next(p for p in cat["profiles"] if p["id"]=="full" and p["language"]=="ru"))
    prior=LEGACY if LEGACY[0] in view else FILES
    require(set(old)==set(prior+(CAT,REC)),"unexpected installed files")
    entries=[f for f in rec["files"] if f["path"] in TARGETS]
    require(len(entries)==2 and {f["path"] for f in entries}==set(prior),"receipt inventory")
    for f in entries:
        x=f["path"]
        require(f.get("original") is None and f["sha256"].lower()==cat["artifacts"][view[x]]["sha256"].lower(),"receipt hash")
        require(digest(old[x])==f["sha256"].lower() or (x==LEGACY[1] and digest(old[x])==DIAGNOSTIC),"foreign edit "+x)
    new=updated(cat,bodies)
    # Content-addressed payloads are immutable and may be shared by multiple profiles.
    for data in bodies.values():
        dest=game/PACK/"payload"/digest(data)
        if not dest.exists():write(dest,data)
        require(dest.read_bytes()==data,"bad payload")
    if new==cat and all(old.get(x)==v for x,v in bodies.items()):
        print("unchanged",rec["recipeId"][:12])
        return
    backup.mkdir(parents=True,exist_ok=False)
    for x,data in old.items():
        write(backup/x,data)
        require((backup/x).read_bytes()==data,"backup")
    raw=json.dumps(new,ensure_ascii=False,indent=1).replace("\n","\r\n").encode()
    plan=dict(before={x:digest(v) for x,v in old.items()},after={x:digest(v) for x,v in bodies.items()},
              timestamps={x:(game/x).stat().st_mtime_ns for x in old})
    plan["after"][CAT]=digest(raw)
    write(backup/"pending.json",json.dumps(plan).encode())
    try:
        for x,data in bodies.items():write(game/x,data)
        if prior==LEGACY:
            for x in prior:(game/x).unlink()
        if fail:raise RuntimeError("interruption")
        rec["files"]=[f for f in rec["files"] if f["path"] not in prior]
        for x,data in bodies.items():
            stamp=621355968000000000+(game/x).stat().st_mtime_ns//100
            rec["files"].append(dict(path=x,sha256=digest(data),original=None,bytes=len(data),writeTime=stamp))
        rec["recipeId"]=digest(raw)
        receipt=json.dumps(rec,ensure_ascii=False,separators=(",",":")).encode()
        plan["after"][REC]=digest(receipt)
        write(backup/"pending.json",json.dumps(plan).encode())
        write(game/CAT,raw)
        write(game/REC,receipt)
        require(json.loads((game/REC).read_bytes())==rec and digest((game/CAT).read_bytes())==rec["recipeId"],"readback")
        require(all((game/x).read_bytes()==data for x,data in bodies.items()) and not any((game/x).exists() for x in LEGACY),"installed files")
        (backup/"pending.json").rename(backup/"complete.json")
    except BaseException:
        recover(game,backup)
        raise
    print("migrated",rec["recipeId"][:12],"Full en/ru, Fixed identical, old absent",len(rec["files"]))

def no_game():
    listing=subprocess.check_output(["tasklist.exe","/fo","csv","/nh"]).lower()
    require(b"oblivionremastered" not in listing and b"krinikoblivionlauncher" not in listing,"close game and launcher first")

def main():
    if len(sys.argv)==3 and sys.argv[1]=="--recover":
        no_game()
        recover(GAME,Path(sys.argv[2]))
        return
    project=Path(sys.argv[1]).resolve()
    spec=json.loads((project/"tools/pack030/additions_030.json").read_bytes())
    rows=[f for f in spec["files"] if f.get("path","").startswith((NEW,OLD))]
    require(len(rows)==2 and all(sorted(f['profiles'])==['full/en','full/ru'] for f in rows),"source profiles")
    bodies={f["path"]:(project/f["file"]).read_bytes() for f in rows}
    meta=json.loads(bodies[FILES[1]])
    require(meta["name"]==MOD and meta["sha256"]==digest(bodies[FILES[0]]),"build mismatch")
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        d=Path(tmp)
        cook=runpy.run_path(str(project/"tools/pack030/cook_and_catalog.py"))
        pack=cook["Pack"](str(d/"source"))
        Path(pack.payload).mkdir(parents=True)
        sample=dict(artifacts={},profiles=[dict(id=i,language=l,artifacts=[]) for i in ("full","fixed") for l in ("en","ru")])
        cook["apply_additions"](sample,pack,project,dict(files=rows))
        for prof in sample["profiles"]:
            require(set(paths(sample,prof))==(set(FILES) if prof["id"]=="full" else set()),"cooker profiles")
        for entry in sample["artifacts"].values():
            require(pack.read(entry["sha256"])==bodies[entry["path"]],"cooked bytes")
        for x in TARGETS:
            if (GAME/x).is_file():write(d/x,(GAME/x).read_bytes())
        initial={x:(d/x).read_bytes() for x in TARGETS if (d/x).is_file()}
        if initial.get(FILES[0])!=bodies[FILES[0]]:
            try:migrate(d,bodies,d/"fail",True)
            except RuntimeError as err:require(str(err)=="interruption","wrong failure")
            else:raise ValueError("missed failure")
            require(initial=={x:(d/x).read_bytes() for x in TARGETS if (d/x).is_file()},"rollback")
            print("rollback OK")
        migrate(d,bodies,d/"first")
        migrate(d,bodies,d/"again")
        payload=d/PACK/"payload"/meta["sha256"]
        payload.unlink()
        migrate(d,bodies,d/"missing")
        require(payload.read_bytes()==bodies[FILES[0]],"missing payload recovery")
        # A foreign edit must cause a stop with the file intact.
        write(d/FILES[0],b"foreign")
        try:migrate(d,bodies,d/"invalid")
        except ValueError as err:require("foreign edit" in str(err),"wrong precondition")
        else:raise ValueError("accepted foreign file")
        print("foreign edit rejected")
    if len(sys.argv)>2:
        require(len(sys.argv)==4 and sys.argv[2]=="--install","usage: project [--install new_backup_dir]")
        no_game()
        migrate(GAME,bodies,Path(sys.argv[3]))

if __name__=="__main__":main()
