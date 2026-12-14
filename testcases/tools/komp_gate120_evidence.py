"""Accept a guarded post-victory gate passage only from a complete two-way trace."""
import json
import hashlib
from pathlib import Path
import math
import re
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify(folder):
    raw=(folder/'probes.log').read_bytes()
    log=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf8')
    require("check stopped" not in log and "STAGES VERIFIED" in log,"Phase check failed")
    before=re.search(r'crisis=100 end=0 .*clock3a=10\.000000 .*v18=90 ',log)
    after=re.search(r'crisis=100 end=100 .*clock3a=10\.000000 .*v18=30 v19=10 .*v22=1',log)
    require(before and after and before.start()<after.start(),"Missing or reversed cap change")
    site=re.search(r'^OPEN ([a-f0-9]{8})\r?$',log,re.M)
    require(site and after.start()<site.start(),"No live site")
    require("QuestSkillPopup" not in log,"Unexpected journal entry")
    saved=(folder/'stages.sav').read_bytes()
    require(len(saved)>10000 and 'recorded stages.sav '+hashlib.sha256(saved).hexdigest() in log,"Bad stage save")
    returned=(folder/'returned.sav').read_bytes()
    require(len(returned)>10000 and returned!=saved,"No distinct save after return")
    # This particular diagnostic session crashed later, retaining the game's
    # rolling save. It was archived before restoring the original files.
    if folder.name == "gate120b":
        retained = folder/"test-quicksave.sav"
        require(hashlib.sha256(returned).hexdigest() ==
                "711fa2ccc7202f615438fabdbd5dcf1765dc1ed5013e538fc19cde637e8dfb6d"
                and retained.read_bytes() == returned, "Returned save differs from recorded quicksave")
        timeline = (folder/"KrinikOblivionSession.log").read_text("utf8")
        require("20:17:44 VAltarTelemetrySubsystem:OnSaveComplete world=L_Tamriel." in timeline,
                "No post-return save completion")
    first,last=[json.loads((folder/(s+'.json')).read_bytes()) for s in ('in','out')]
    for phase,item in (("in",first),("out",last)):
        trace=(folder/(phase+'.log')).read_bytes()
        text=trace.decode('utf-16' if trace.startswith(b'\xff\xfe') else 'utf8')
        require(text.splitlines()[-1]==f"{phase} {item['origin']['level']} {item['destination']['level']}",
                "Missing transition acknowledgement")
        require("enabled"+site[1].lstrip("0")+"=" in item["quest"],"Original site closed")
        for d in (item['origin'],item['destination']):
            require(d['travel']=='0' and d['pawn']=='1' and d['loadscreen']=='0' and d['subloaded']=='1',"Not settled")
        require('q1e725=0 q2a38f=0' in item['quest'] and 'stand=71 crisis=100 end=100' in item['quest'],"Wrong story stage")
    start,end=first['origin'],last['destination']
    require(start['level']==end['level']=='L_Tamriel',"No Tamriel return")
    destination=first['destination']['level']
    require(destination==last['origin']['level'] and 'oblivion' in destination.lower(),"No Oblivion entry")
    dist=math.dist([float(start[k]) for k in ('x','y')],[float(end[k]) for k in ('x','y')])
    require(dist<1200,"Returned to another site")
    return f"Tamriel -> {destination} -> Tamriel, return distance {dist:.1f}"


def verify_weather(folder):
    """Post-return regression. Passage alone also passed in the aborted run."""
    passage = verify(folder)
    weather = (folder/"weather.log").read_text("utf-8-sig")
    lines = weather.splitlines()
    require(lines and lines[-1] == "WEATHER PASSED", "Incomplete weather run")
    samples = []
    for i, line in enumerate(lines):
        if not line.startswith("sample "):
            continue
        _, index, elapsed = line.split()
        require(int(index) == len(samples) and i > 0, "Missing sample")
        match = re.fullmatch(r"OK hour=[0-9.]+ wx=(.+)", lines[i-1])
        require(match, "Missing weather reply")
        samples.append((float(elapsed), match[1]))
    require(len(samples) >= 120 and samples[-1][0] >= 210, "Too short for the previous abort")
    require(all(0 < b[0]-a[0] <= 10 for a,b in zip(samples,samples[1:])), "Polling interrupted")
    peak = next((i for i,(_,wx) in enumerate(samples) if "ObliviomStormTamriel:1.00" in wx), None)
    require(peak is not None, "Storm did not reach full strength")
    require(any(re.search(r"ObliviomStormTamriel:0\.0[1-9]",wx)
                for _,wx in samples[peak+1:]), "Missed last part of the storm")
    require(all("ObliviomStormTamriel" not in wx and re.search(r":1\.00",wx)
                for _,wx in samples[-5:]), "No stable weather after the storm")
    require("OK pc=1 level=L_Tamriel pawn=1 " in lines[-3]
            and "loadscreen=0" in lines[-3] and "travel=0" in lines[-3]
            and lines[-2].startswith("OK open=0 "), "No final world confirmation")
    returned_hash = hashlib.sha256((folder/"returned.sav").read_bytes()).hexdigest()
    require("recorded returned.sav "+returned_hash in weather, "Return save mismatch")
    require((folder/"before.txt").read_bytes() == (folder/"after.txt").read_bytes(),
            "Settings or save hashes changed")
    return f"{passage}, {len(samples)} samples over {samples[-1][0]} s"


if __name__=="__main__":
    label=sys.argv[1]
    require(re.fullmatch('gate120[a-z0-9]+',label),"Unknown fixture")
    check = verify_weather if sys.argv[2:] == ["--weather"] else verify
    require(sys.argv[2:] in ([], ["--weather"]), "Unexpected arguments")
    print(check(Path(__file__).resolve().parents[2]/'.work/komp112'/label))
