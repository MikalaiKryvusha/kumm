"""Recheck the recorded desktop Play route without changing a live campaign."""
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / ".work/komp112/player125"
PACK = ROOT.parent / "OblivionRemastered"
PIN = "10e9198af7900b296dd3681a072f9deb308752c23da8b82a0f2f35947098790c"
SAV = "8f208dc58aa182f4815c5b03a335ec713de6b58ca8e3a10fb8aa68df70acb57c"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def transitions(folder):
    total = intermediate = 0
    for name in ("toMain125", "toSettings125", "fromSettings125", "modsOpen125", "modsReturn125"):
        rows = [list(map(float, s.split())) for s in (folder/(name+".csv")).read_text().splitlines()]
        require(len(rows) > 5, name)
        fading = 0
        for _, parent, _, row, _, _, group, logo, version, feedback in rows:
            require(all(0 <= x <= 1 for x in (parent, row, group, logo, version, feedback)), name)
            require(max(abs(x - parent*row) for x in (logo, version, feedback)) < 0.0002, name)
            fading += 0 < version < 1
        require(fading > 0, "No transition in "+name)
        start, end = rows[0][-1], rows[-1][-1]
        if name in ("toSettings125", "modsOpen125"):
            require(start > .9 and end == 0, "Incomplete fade out")
        else:
            require(start == 0 and end > .9, "Incomplete fade in")
        total += len(rows)
        intermediate += fading
    return total, intermediate


def route(folder):
    for pid in ("26328", "280"):
        log = (folder/f"launch-{pid}.log").read_text("utf8", errors="replace")
        require("UE4SS - v4.0.0 - Git SHA #30afe5ff" in log, "Wrong runtime")
        require("[Error]" not in log and "Main-menu logo, version and feedback ready" in log, "Launch")
        if pid == "26328":
            require(log.count("Character editor ready") == 1, "Character creator")
    world = (folder/"world126.log").read_text("utf8")
    reload = (folder/"reload126.log").read_text("utf8")
    require("OnSaveComplete world=L_PersistentDungeon." in world, "No prison save")
    events = r" world=L_Tamriel\.L_Tamriel xyz_cm=([-\d,]+) hour=([\d.]+)"
    saves = re.findall("OnSaveComplete"+events, world)
    loaded = re.findall("OnFadeToGameEnd"+events, reload)
    require(len(saves) == 2 and len(loaded) == 1, "Need autosave, quicksave and restart")
    pos, time = saves[-1]
    new_pos, new_time = loaded[0]
    require(math.dist(list(map(int, pos.split(","))), list(map(int, new_pos.split(",")))) < 20, "Location")
    require(0 <= float(new_time)-float(time) < .1, "Clock")
    require(hashlib.sha256((folder/"world126.sav").read_bytes()).hexdigest() == SAV, "Quicksave")
    return pos, time, new_time


def catalogue():
    path = PACK/"_work"/("menu125-"+PIN[:12])/"Krinik_Oblivion_Mod_Pack_0_4_0"
    raw = (path/"catalog.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PIN, "Unverified catalogue")
    cat = json.loads(raw)
    for row in cat["profiles"]:
        files = {cat["artifacts"][k]["path"]:cat["artifacts"][k] for k in row["artifacts"]}
        require(len(files) == len(row["artifacts"]), "Duplicate destination")
        if row["id"] == "full":
            for name in ("KrinikOblivionManager/version.png", "KrinikOblivionCharacterSaver/Scripts/main.lua",
                         "KrinikOblivionManager/Scripts/main.lua", "ue4ss/LICENSE", "ue4ss/UE4SS.dll"):
                artifact, = [v for k,v in files.items() if k.endswith("/"+name)]
                with (path/artifact["source"]).open("rb") as stream:
                    require(hashlib.file_digest(stream, "sha256").hexdigest() == artifact["sha256"], name)
            require(not any("OblvBench" in name or "KompScene" in name for name in files), "Developer tool in Full")
        print(row["id"], row["language"], len(files))


if __name__ == "__main__":
    print("Menu measurements", transitions(RUN))
    print("Location and hours before/after restart", route(RUN))
    catalogue()
