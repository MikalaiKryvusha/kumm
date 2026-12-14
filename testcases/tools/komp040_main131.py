"""Verify the actual owner playtest, all installed digests and Full-only core."""
from pathlib import Path
import hashlib
import json
import os
import runpy

KUMM=Path(__file__).resolve().parents[2]
PACK=KUMM.parent/"OblivionRemastered"
GAME=Path(os.environ.get("OBLIVION_GAME_DIR","D:/Games/Oblivion/Oblivion_Remastered"))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def check(ok,what):
    if not ok:
        raise ValueError(what)


def main():
    receipt=json.loads((GAME/".komp/installation.json").read_bytes())
    pin=receipt["recipeId"].lower()
    check(len(pin)==64 and all(ch in "0123456789abcdef" for ch in pin),"Receipt")
    base=PACK/"_work"/("menu125-"+pin[:12])/"Krinik_Oblivion_Mod_Pack_0_4_0"
    check(digest(base/"catalog.json")==pin,"Wrong private catalogue")
    cat=json.loads((base/"catalog.json").read_bytes())
    check((receipt["profile"],receipt["language"],receipt["version"])==("full","ru",cat["release"]),"Profile")
    original=json.loads((PACK/"_work/inventory116"/base.name/"catalog.json").read_bytes())
    def files(c,p):
        items=[c["artifacts"][k] for k in p["artifacts"]]
        result={a["path"]:a["sha256"] for a in items}
        check(len(result)==len(items),"Non-unique destination")
        return result
    expected={}
    for profile in cat["profiles"]:
        old,=[x for x in original["profiles"] if (x["language"],x["id"])==(profile["language"],profile["id"])]
        targets=files(cat,profile)
        if profile["id"]=="fixed":
            check(old==profile and files(original,old)==targets,"Changed Fixed")
            continue
        check(profile["plugins"]==old["plugins"],"Plugin order")
        check(not any("OblvBench" in name or "KompScene" in name for name in targets),"Developer file in delivery")
        for end in ("KrinikFourRings.dll","KrinikFourRings-MinHook.txt","ue4ss/LICENSE"):
            check(any(x.endswith("/"+end) for x in targets),end)
        if profile["language"]=="ru":
            expected=targets
    installed={x["path"]:x["sha256"] for x in receipt["files"]}
    check(len(installed)==len(receipt["files"]) and expected.items()<=installed.items(),"Journal mismatch")
    for name,value in installed.items():
        path=GAME/name
        check(path.resolve().is_relative_to(GAME.resolve()) and digest(path)==value,name)
    win=GAME/"OblivionRemastered/Binaries/Win64"
    check(digest(win/"ue4ss/UE4SS.dll")=="3843d81a8280096b0de3c750eebf15507e374c250dc551cbf07e7be7acc1e2ba","UE4SS")
    label=runpy.run_path(str(PACK/"github/pack/version_label.py"))["for_release"]
    check((win/"ue4ss/Mods/KrinikOblivionManager/version.png").read_bytes()==label(cat["release"]),"Version label")
    effect="OblivionRemastered/Content/Dev/ObvData/Data/NoMoreEffectOutlines.esp"
    before=original["artifacts"]["full/"+effect]
    src=PACK/"_work/inventory116"/base.name/before["source"]
    localize=runpy.run_path(str(PACK/"tools/pack040/shield127.py"))["localize"]
    check(localize(src.read_bytes())==(GAME/effect).read_bytes(),"Shield bytes")
    print(pin, len(installed), "files verified, fixed profiles unchanged")


if __name__=="__main__":
    main()
