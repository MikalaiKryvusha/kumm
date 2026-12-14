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


if __name__=="__main__":
    label=sys.argv[1]
    require(re.fullmatch('gate120[a-z0-9]+',label),"Unknown fixture")
    print(verify(Path(__file__).resolve().parents[2]/'.work/komp112'/label))
