"""Verify the live ring guard trace. The native counter is independent of the UI."""
from pathlib import Path
import re
import sys

RUN = Path(__file__).resolve().parents[2]/".work/komp112/prequip130"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify(text, log):
    lines = text.splitlines()
    require("ERROR " not in text and "Error: [Lua::" not in log, "Runtime error")
    require("#5" not in text and "counter=5 " not in text, "Transient fifth")
    counts = [tuple(map(int,m)) for m in re.findall(r"^OK allowed=(\d+) rejected=(\d+)$",text,re.M)]
    require(counts == [(0,0),(0,0),(1,0),(1,1),(1,2),(1,3),(1,8),(1,8),(1,9),(1,10),
                       (2,10),(2,10),(3,11),(3,12),(3,13),(4,13),(5,14),(5,14)], "Equip decisions")
    periods = [line for line in lines if "frames=" in line]
    require(len(periods)==8, "Missing frame windows")
    for i,line in enumerate(periods):
        require(int(line.rsplit("=",1)[-1])>=50, "Too few frames")
        blocks = re.findall(r"((?:[0-9a-f]{8} )+)#(\d+)",line)
        require(len(blocks)==(1 if i<6 else 2), "Unexpected change during rejection")
        expected = {"00038011","00038012","00038013"}
        if i>=6:
            require(set(blocks[0][0].split())==expected and blocks[0][1]=="3", "Three-ring baseline")
        expected.add("00038015" if i in (4,5) else "00038014")
        require(set(blocks[-1][0].split())==expected and blocks[-1][1]=="4", "Original set lost")
    require(re.findall(r"OK IA_Game_QuickKeys_Keyboard_(\d)",text)==list("12112"), "Quick slots")
    require("OK ff000824 00038013 00038012 00038011 #4" in text.split("OK allowed=2 rejected=10")[1],
            "The crafted ring never equipped with a free slot")
    effects = [line for line in log.splitlines() if "[StatusEffectFix] start |" in line
               and "Default__BP_effectLight_C" in line and "00:35" <= line[12:17] <= "00:43"]
    require(len(effects)==1 and "00:40:04" in effects[0], "Unexpected light pulse")
    require("00:35:12" in log and "00:40:10" in log, "Missing light controls")
    return sum(int(line.rsplit("=",1)[-1]) for line in periods),counts[-1]


def reloaded(folder):
    a=(folder/"run-a.log").read_text("utf-8-sig")
    both=(folder/"both.log").read_text("utf-8-sig")
    require(both.startswith(a), "Mixed evidence")
    text=both[len(a):]
    log=(folder/"wheel-b.log").read_text("utf8",errors="replace")
    require("Error: [Lua::" not in log and "ERROR " not in text and "Default__BP_effectLight_C" not in log,
            "Unexpected error or light on reload")
    require(re.findall(r"^OK allowed=(\d+) rejected=(\d+)$",text,re.M)==
            [("0","0"),("0","2"),("0","3"),("0","8"),("1","10")], "Reload decisions")
    require(re.findall(r"OK IA_Game_QuickKeys_Keyboard_(\d)",text)==["1","2"],"Reload hotkeys")
    periods=[line for line in text.splitlines() if "frames=" in line]
    require(len(periods)==4 and all(" | " not in x and "#4 frames=" in x for x in periods), "Fifth on reload")
    for i,line in enumerate(periods):
        require(set(line.split()[1:5])=={"00038011","00038012","00038013","00038014" if i<2 else "00038015"},
                "Unexpected retained set")
    return sum(int(line.rsplit("=",1)[-1]) for line in periods)


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv)>1 else RUN
    print(verify((folder/"run-a.log").read_text("utf-8-sig"), (folder/"wheel-a.log").read_text("utf8",errors="replace")))
    print("Reload", reloaded(folder))
