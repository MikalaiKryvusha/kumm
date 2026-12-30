"""Shared, read-only Full RU inputs. A new approved catalogue gets a data file, no new controller."""
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from replay import HERE, need, decode
from quest47 import PIN


def revision(run, mode):
    suffix = {"pair":"pair47[a-z0-9]{1,14}", "solo":"ru[a-z0-9]{2,20}", "build":""}[mode]
    match = re.fullmatch(r"d([1-9][0-9]{1,3})"+suffix,run)
    need(match is not None, "invalid build or run label")
    n = int(match[1])
    need(n>=20 or (n==19 and mode=="build"),"archived build only")
    return "d"+str(n)


def inputs(run, mode):
    label = revision(run,mode)
    path = HERE/(label+".json")
    need(path.resolve()==path and path.is_file(), "missing reviewed inputs "+label)
    spec = decode(path.read_bytes())
    # Releases and game binaries have independent compatibility requirements.
    need(spec["pack"]=="komp051/"+label and spec["game_sha"]==PIN and spec["files"]>0,
         "wrong pack or executable")
    for field in ("catalog","receipt","previous_recipe","heart"):
        need(re.fullmatch("[0-9a-f]{64}",spec[field]),"bad pin "+field)
    return spec


def inspect(a,spec):
    old = decode((HERE/"d19.json").read_bytes())
    catalog = a.obj(spec["pack"]+"/catalog.json",spec["catalog"])
    names = ("installation.json","installation.copy.json")
    paths = [a.work/spec["receipts"]/name for name in names]
    need(not paths[0].samefile(paths[1]),"aliased receipt copies")
    doc,twin = [a.obj(spec["receipts"]+"/"+k,spec["receipt"]) for k in names]
    need(doc==twin and (doc["recipeId"],doc["version"],doc["profile"],doc["language"],doc["voice"],
         doc["targetGame"]) == (spec["catalog"],old["release"],"full","ru","SynthVoiceRu",old["game"])
         and catalog["executableSha256"]==old["game_sha"]==spec["game_sha"]==PIN
         and (catalog["release"],catalog["gameVersion"])==(old["release"],old["game"]), "wrong target")
    p, = [v for v in catalog["profiles"] if (v["id"],v["language"],v["voice"])==("full","ru","SynthVoiceRu")]
    items = [catalog["artifacts"][k] for k in p["artifacts"]]
    expected = replay.unique((item["path"].replace("\\","/").casefold(),(item["sha256"],item["size"]))
                             for item in items)
    actual = replay.unique((item["path"].replace("\\","/").casefold(),(item["sha256"],item["bytes"]))
                           for item in doc["files"])
    order = p["plugins"]
    need(expected==actual and len(expected)==spec["files"] and order[0]=="Oblivion.esm"
         and len(order)==len(set(k.casefold() for k in order)) and len(order)<=255
         and order.index("LI_EmpireHeart.esp")==spec["slot"]==0x6F
         and order.index("OuterSuburbs_AIO.esp")==0x6E,"wrong profile inventory")
    for filename,pin in (("plugins.txt",old["order"]),("li_empireheart.esp",spec["heart"]),
                         ("outersuburbs_aio.esp",spec["outer"])):
        entry, = [h for k,h in expected.items() if k.endswith("/"+filename)]
        need(entry[0]==pin,filename)
        payload = a.raw(spec["pack"]+"/payload/"+pin,pin)
        need(len(payload)==entry[1],filename+" size")
        if filename=="plugins.txt":
            need(payload.decode("utf-8-sig").splitlines()==order,"order")
    return order


if __name__=="__main__":
    for label in sys.argv[1:] or ["d19","d20"]:
        b = inputs(label,"build")
        order = inspect(replay.Archive(Path(".work")),b)
        print(label,b["receipt"],b["files"],"Full RU order",len(order),"offline")
