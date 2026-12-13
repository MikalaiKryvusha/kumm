"""Temporary stand only. Exact hashes and matching recipe guard both attach and restore."""
import hashlib
import json
from pathlib import Path
import subprocess as sp
import sys

K=Path(__file__).resolve().parents[2]
O=K.parent/"OblivionRemastered"
game=Path("D:/Games/Oblivion/Oblivion_Remastered")
work=K/".work/komp_research/plan96"
work.mkdir(parents=True,exist_ok=True)
data=game/"OblivionRemastered/Content/Dev/ObvData/Data"
source=O/"_work/plan96_sheep"
plugins=data/"Plugins.txt"
bak=work/"pre_sheep96.bin"
marker=work/"sheep-active.json"

def sha(blob):
    return hashlib.sha256(blob).hexdigest()

def stage(mode):
    if b"oblivionremastered" in sp.check_output(["tasklist","/NH","/FO","CSV"]).lower():
        raise RuntimeError("Close the game first")
    receipt=json.loads((game/".komp/installation.json").read_bytes())
    catalogue=O/"_work/plan96/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json"
    if receipt["recipeId"].lower()!=sha(catalogue.read_bytes()) or receipt["language"]!="ru" or receipt["profile"]!="full":
        raise RuntimeError("Unexpected installation")
    order,=[x for x in receipt["files"] if x["path"].endswith("/Plugins.txt")]
    expected=order["sha256"].lower()
    raw=plugins.read_bytes()
    if mode=="restore":
        state=json.loads(marker.read_bytes())
        mode=state["mode"]
        prior=bak.read_bytes()
    else:
        state=None
        prior=raw
        if marker.exists():
            raise RuntimeError("Unfinished trial")
    if mode not in ("normal","compact") or sha(prior)!=expected or b"Sheep.esp" in prior:
        raise RuntimeError("Unsafe load order")
    trial=prior.rstrip(b"\r\n")+b"\r\nSheep.esp\r\n"
    pairs={data/"Sheep.esp":(source/mode/"Sheep.esp").read_bytes(),
           data/"SyncMap/Sheep.ini":(source/mode/"Sheep.ini").read_bytes()}
    if not all(p.resolve().is_relative_to(data.resolve()) and not p.is_symlink() for p in [plugins,*pairs]):
        raise RuntimeError("Unexpected path")
    hashes={p.name:sha(payload) for p,payload in pairs.items()}
    if state is None:
        if any(f.exists() for f in pairs):
            raise FileExistsError("A sheep plugin is already present")
        bak.write_bytes(prior)
        marker.write_text(json.dumps({"mode":mode,"files":hashes}),"utf8")
        for p,body in pairs.items():
            with p.open("xb") as f:f.write(body)
        plugins.write_bytes(trial)
        if plugins.read_bytes()!=trial or any(p.read_bytes()!=body for p,body in pairs.items()):
            raise RuntimeError("Incomplete trial")
        print("Attached",mode,hashes)
    else:
        if raw not in (trial,prior) or state["files"]!=hashes or any(p.exists() and p.read_bytes()!=body for p,body in pairs.items()):
            raise RuntimeError("Unexpected changes, keeping evidence")
        plugins.write_bytes(prior)
        if sha(plugins.read_bytes())!=expected:
            raise RuntimeError("Order restore failed")
        for p in pairs:
            p.unlink(missing_ok=True)
        marker.unlink()
        print("Restored",expected)

if __name__=="__main__":
    stage(sys.argv[1])
