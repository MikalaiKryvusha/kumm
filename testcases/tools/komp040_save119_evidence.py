"""Read only local disposable-stand evidence, with no campaign save access."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def check(ok, label):
    if not ok:
        raise ValueError(label)


def read(path):
    raw = path.read_bytes()
    codec = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    return raw.decode(codec)


def observe(folder, stage, rings, gold):
    data = json.loads(read(folder / (stage + ".json")))
    check("inventory 00000014 " in data["inventory"], "Player inventory not available")
    values = {k:int(v) for k,v in re.findall(r"([a-f0-9]{8}):(-?\d+)", data["inventory"])}
    check(values.get("00038015", 0) == data["rings"] == rings, "Unexpected ring count at " + stage)
    check(values.get("0000000f", 0) == data["gold"] == gold, "Unexpected gold at " + stage)
    state = dict(re.findall(r"(\w+)=([^\s]+)", data["state"]))
    check(state["level"] == "L_Tamriel" and state["pawn"] == "1" and state["travel"] == "0"
          and state["subloaded"] == "1" and state["loadscreen"] == "0", "Scene not settled")
    return [float(state[k]) for k in ("x", "y", "z")]


def verify(root):
    pair = json.loads(read(Path(__file__).resolve().parents[1] / "reports" / "2026-12-14_komp040_transition119.json"))
    locale = root.name[-2:]
    check(locale in {"en", "ru"}, "Missing trial language")
    expected = sorted(read(root/"before.txt").splitlines())
    check(expected and expected == sorted(read(root/"after.txt").splitlines()), "Final snapshot mismatch")
    origin = None
    for phase, gold in (("source",14030), ("target",14030), ("restart",14040)):
        folder = root / phase
        log = read(folder/"probes.log").splitlines()
        bench = read(folder/"runner-result.txt")
        label = root.name
        if label == "migrate119nexten" and phase == "source":
            label = "migrate119en"
            original = root.parent / label / "source"
            for name in ("runner-result.txt", "probes.log", "receipt.txt", "control030.sha256", "after.txt"):
                check((original/name).read_bytes() == (folder/name).read_bytes(), "Reused source mismatch: "+name)
            print("Reused the original English control after a separate failed target startup")
        check(bench.startswith("Exit code [0] BENCH-RESULT ok "+label+"-"+phase+" ")
              and "restarts=0 game=left in the world" in bench, "Wrong run: "+phase)
        check(log[-1]=="SUCCESS "+phase, "Missing end marker: "+phase)
        check(expected==sorted(read(folder/"after.txt").splitlines()), "Restoration mismatch: "+phase)
        name = "кольцо" if locale == "ru" else "ring"
        check(any(re.search(r"\d+:0:[^|]*" + name, s, re.I) for s in log), "No localized ring label")
        requested = root / ("target/copy040.sha256" if phase == "restart" else "source/control030.sha256")
        identity = pair["source" if phase == "source" else "target"] + " full " + locale
        if root.name == "migrate119ru" and phase != "restart":
            print(phase, "runtime validated input but did not log its hash separately")
        else:
            check(f"loading {phase} {read(requested).strip()} {identity}" in log, "Wrong load input or receipt")
        if (folder / "receipt.txt").exists():
            check(read(folder / "receipt.txt").strip() == identity, "Wrong installed profile")
        fresh = observe(folder, "fresh", 0, 0)
        if phase=="source":
            origin=observe(folder,"seeded",2,14030)
            observe(folder,"changed",2,14063)
        if phase != "source" or locale == "en":
            check(abs(fresh[0] - origin[0]) > 20, "Fresh position cannot distinguish a load")
        for stage in ("loaded","checked"):
            loc=observe(folder,stage,2,gold)
            check(max(abs(u-v) for u,v in zip(origin,loc))<20,"Position changed: "+phase)
        if phase=="target":
            observe(folder,"updated",2,14040)
        if phase!="restart":
            name="control030" if phase=="source" else "copy040"
            digest=read(folder/(name+".sha256")).strip()
            check(re.fullmatch(r"[a-f0-9]{64}",digest) and name+" "+digest in log,"Missing test save digest")
            with (folder/(name+".sav")).open("rb") as f:
                check(hashlib.file_digest(f,"sha256").hexdigest()==digest,"Disposable copy changed")
        print(phase, "two gold rings,", gold, "gold, stable position and", len(expected), "original digests")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("label", help="stand directory under .work/komp112")
    args=parser.parse_args()
    check(re.fullmatch(r"migrate119[a-z0-9]+",args.label),"Not a migration stand")
    verify(Path(__file__).resolve().parents[2]/".work"/"komp112"/args.label)
