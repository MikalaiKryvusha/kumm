"""Extract only the relevant measurements from the two guarded local game sessions."""
from pathlib import Path
import re
import sys

here=Path(__file__).resolve().parent
def capture(d):
    pid=int((d/"game.txt").read_text())
    rows=[]
    for line in (d/"mspr.log").read_text(encoding="utf8").splitlines():
        if any(s in line for s in ("rules: placeAtMe","save event: loaded","TES save event: TES loading","KOMP Actor::GetLevel: installed","no file is written for it","keys of mods taken out")):
            rows.append(line[11:23]+" "+re.split(r"(?:INFO|WARN)  ",line)[-1])
    # The client logs whole seconds. Use the actual game callback timestamps
    # to order commands and SDK writes which fall within the same second.
    clock=iter(re.findall(r"^\[.{11}([\d:]{8}\.\d{3})\d*\].*?\[KompScene\] \w+ returned",
                          (d/"runtime.log").read_text(encoding="utf8",errors="replace"),re.M))
    def seconds(stamp):
        h,m,s=map(int,stamp[:8].split(":"))
        return h*3600+m*60+s
    for line in (d/"weather.log").read_text(encoding="utf8").splitlines():
        if re.match(r"\d\d:\d\d:\d\d ",line):
            t=next(clock)
            if abs(seconds(t)-seconds(line))>1:
                raise ValueError(f"unmatched command {line[:45]}")
            if re.search(r" (selftest|events|birth|cast|control|quicksave|freeze|quit|pairview|savedrow|releasebinding|sequence|conflict|deliver) ",line):
                rows.append(t+line[8:])
            if "TextBlock_" in line and " widgets /" in line:
                rows.append(t+" HUD "+line.split("\t")[-1])
        elif line.startswith("actor ") and " base 0006e912 " in line:
            rows.append(t+" "+line)
    if next(clock,None):
        raise ValueError("unmatched replies")
    rows.sort(key=lambda line:line[:12])
    return [f"pid={pid}",*rows,(d/"exit.txt").read_text().strip()]

if __name__=="__main__":
    for name in sys.argv[1:]:
        assert re.fullmatch("actor[0-9]+[a-z]?",name)
        source=here.parents[3]/".work"/"komp112"/name
        (here/(name+".txt")).write_text("\n".join(capture(source))+"\n",encoding="utf8")
