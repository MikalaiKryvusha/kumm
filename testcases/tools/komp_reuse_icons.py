"""Build an isolated Full trial for reviewed existing textures. No installed files are touched."""
import copy
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile

import komp_shared_icons as a

build = runpy.run_path(str(a.SRC/"build.py"))


def stored(pack, entry):
    raw = (pack/entry["source"]).read_bytes()
    a.require(hashlib.sha256(raw).hexdigest() == entry["sha256"], entry["path"])
    return raw


def check_pictures(pack, cat, keys):
    codec = a.RINGS["ICONS"]
    paths = {v["path"]: v for v in cat["artifacts"].values()}
    with tempfile.TemporaryDirectory(dir=a.WORK/"tmp") as tmp:
        base = Path(tmp)
        for end in (".ucas",".utoc"):
            file = "KrinikOblivionIcons_P"+end
            (base/file).write_bytes(stored(pack,paths[codec["PAKS"]+"~mods/"+file]))
        archive = base/"KrinikOblivionIcons_P.utoc"
        codec["retoc"]("verify",archive)
        inventory = {p.split("dynamic_icons/")[-1] for p in codec["numbers"](archive).values()}
        a.require(keys <= inventory, f"unpacked icon missing {sorted(keys-inventory)[:2]}")


def compose(pack, analysis):
    orig = a.load(pack/"catalog.json")
    cat = copy.deepcopy(orig)
    shared = a.load(analysis/"reuse.json")
    overrides = {(owner,n,key):(edid,shared[short])
                 for owner,n,key,edid,short in a.load(analysis/"routes.json") if short in shared}
    bodies = {lang: (analysis/f"reuse-{lang}.esp.bin").read_bytes() for lang in ("ru", "en")}
    a.require(a.nontext(bodies["ru"]) == a.nontext(bodies["en"]), "localized plugins differ outside text")
    check_pictures(pack,cat,set(shared.values()))
    assets, made, lists = cat["artifacts"], {}, set()
    name = a.DATA+a.NAME
    a.require(not any(v["path"].casefold()==name.casefold() for v in assets.values()),"already installed")

    def add(path,data,original=None):
        sha = hashlib.sha256(data).hexdigest()
        made[sha] = data
        return dict(path=path,source="payload/"+sha,size=len(data),sha256=sha,original=original)

    for profile in build["variants"](cat):
        if profile["id"]!="full":
            continue
        a.require(a.NAME not in profile["plugins"],"duplicate plugin")
        lang = profile["language"]
        body = bodies[lang]
        key = "full-"+lang+"/"+name
        order = list(a.read_order(pack,cat,profile))
        found = a.S["last"](order,{kind.encode() for kind in a.TYPES})
        changed, blocked = a.selections(found,overrides)
        a.require(not blocked and changed, "unresolved texture reuse")
        a.verify(body,changed)
        a.require(a.compile_records([n for n,_ in order],changed)==body,"stale load order or data")
        for identity,(_,record,edits) in changed.items():
            for slot,new in edits.items():
                source, = [v for tag,v,_ in a.FILE["fields"](record.body) if tag==slot]
                a.require(source.lower()!=new.lower(),"redundant override")
        order_key, = [k for k in profile["artifacts"] if assets[k]["path"]==a.DATA+"Plugins.txt"]
        lists.add(order_key)
        profile["artifacts"].append(key)
        profile["plugins"].append(a.NAME)
    for lang,body in bodies.items():
        key = "full-"+lang+"/"+name
        a.require(key not in assets,"occupied plugin key")
        assets[key] = add(name,body)
    for k in lists:
        row = assets[k]
        data = stored(pack,row)
        newline = b"\r\n" if b"\r\n" in data else b"\n"
        data = data.rstrip(b"\r\n")+newline+a.NAME.encode()+newline*data.endswith(b"\n")
        assets[k] = add(row["path"],data,row["original"])
    for before, after in zip(build["variants"](orig),build["variants"](cat),strict=True):
        if before["id"]=="fixed":
            a.require(before==after and build["items"](orig,before)==build["items"](cat,after),"Fixed changed")
        else:
            a.require(after["plugins"]==before["plugins"]+[a.NAME],"load order")
    build["EDITIONS"]["together"](cat)
    return cat,made


def trial(pack, analysis, target):
    a.require(not target.exists(), "use a fresh trial directory")
    cat,made=compose(pack,analysis)
    a.require((cat,made)==compose(pack,analysis),"nonrepeatable")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        out=Path(tmp)/"trial"
        (out/"payload").mkdir(parents=True)
        for sha,row in {r["sha256"]:r for r in cat["artifacts"].values()}.items():
            dest=out/row["source"]
            if sha in made:
                dest.write_bytes(made[sha])
            else:
                os.link(pack/row["source"],dest)
        (out/"catalog.json").write_bytes(json.dumps(cat,ensure_ascii=False,indent=1).encode())
        print(build["COMPARE"]["audit"](out)[2])
        out.rename(target)


if __name__=="__main__":
    trial(*(Path(arg).resolve() for arg in sys.argv[1:]))
