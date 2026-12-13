"""Reproduce the CPU and image comparison from three completed game sessions."""
from pathlib import Path
import json
import re
import shutil
import statistics
import struct

K=Path(__file__).resolve().parents[2]
O=K.parent/"OblivionRemastered"
work=K/".work/komp_research"
out=O/"releases/0.4.0/comparison/plan96"
runs=work/"quest_actions/captures/bench"
ids=["meadow","pasture","hill","return"]
labels={"base":"План 96","normal":"Sheep","compact":"Малые стада"}
target=json.loads((K/"testcases/tools/komp-scene/sheep96.json").read_bytes())
data=[]
for mode,title in labels.items():
    label="sheep"+mode+"96"
    path,=runs.glob("*-"+label)
    results=json.loads((path/"result.json").read_text("utf-8-sig"))
    session,=results["sessions"]
    assert session["completed"]==ids and not results["restarts"]
    assert results["profile"]["name"]=="vram-1080q-nort" and session["frameCapture"]=="cpu-only"
    log=(work/(label+".log")).read_text("utf8",errors="replace")
    assert "BENCH-RESULT ok "+label+" " in log
    rows=[]
    for scene,entry in zip(session["scenes"],target["scenes"],strict=True):
        pose=target["places"][entry["at"]]
        name=scene["id"]
        coords=','.join(map(str,pose['pos']+[pose['heading'],pose['pitch']]))
        assert ("KOMP photo "+name+" "+coords+" 1920x1080") in log
        cond=scene["cond"]
        assert cond["atEnd"].startswith("hour=13.000 wx=Clear:1.00") and cond["pinned"]
        assert scene["seconds"]>=17.9 and int(scene["frozen"])==int(scene["menu"])==0
        source=path/scene["shot"]
        assert struct.unpack_from(">II",source.read_bytes(),16)==(1920,1080)
        shutil.copyfile(source,out/f"sheep-{mode}-{name}.png")
        rows.append(dict(scene=name,fps=scene["fps"],low=scene["low1"],game=scene["threads"]["GameThread"]["msPerFrame"],
                          cores=scene["processCores"],other=scene["otherCores"],active=cond["atEnd"]))
    avg={k:round(statistics.mean(r[k] for r in rows),2) for k in ["fps","low","game","cores","other"]}
    observed=None
    if mode!="base":
        trace=(work/"plan96"/(label+"-actors.txt")).read_text("utf-16")
        observed=int(re.search(r"sheep=(\d+)",trace)[1])
    data.append(dict(title=title,mode=mode,run=path.name,mean=avg,scenes=rows,observed=observed))
    print(mode,observed,avg)
(out/"sheep.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n","utf8")
