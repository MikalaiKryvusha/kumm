"""Verify the recorded weak/strong, camera, clothing and cold-load transitions."""
from pathlib import Path
import re

RUN = Path(__file__).resolve().parents[2]/".work/komp112/prequip130"


def verify(text):
    samples = re.findall(r"^OK value=(\d+) effect=(\S+) all=(\d+) meshes=(\d+) overlay=(\d+) other=(\d+)",text,re.M)
    if "ERROR " in text or not samples:
        raise ValueError("Invalid trace")
    previous=0
    removals=0
    for level, effect, parts, meshes, owned, other in samples:
        value=int(level)
        if not (0<=int(owned)<=int(meshes)<=int(parts)<=128) or int(other):
            raise ValueError("Mesh coverage")
        if not value:
            if int(owned) or effect!="none": raise ValueError("Residual effect")
            removals+=int(previous>0)
        elif not int(owned) or effect!="Default__BP_effectChameleon_C":
            raise ValueError("No visible overlay")
        previous=value
    if removals<4 or previous or not {s[0] for s in samples}>={"0","1","100"}:
        raise ValueError("Incomplete activation or removal")
    for marker in ("pov0","pov1","shirt131","quicksave","0.994499","0.449999"):
        if marker not in text: raise ValueError(marker)
    after=text.split("OK quicksave",1)[1]
    if "value=100" not in after or "no KOMP material" not in after:
        raise ValueError("No reload and cleanup")
    return len(samples),removals


if __name__=="__main__":
    text=(RUN/"camera131.log").read_text("utf-8-sig")
    print("Samples and clean removals",verify(text))
    for path in ["status131.log","status-reload.log"]:
        log=(RUN/path).read_text("utf8",errors="replace")
        if "30afe5ff" not in log or "[StatusEffectFix] ERR" in log or "Error: [Lua::" in log:
            raise ValueError(path)
    for bad in [text.replace("overlay=0","overlay=6"),text.split("OK quicksave")[0]]:
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError("Accepted invalid evidence")
