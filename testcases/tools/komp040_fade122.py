"""Compare the active KOMP title and feedback fades to native UMG samples."""
import argparse
import csv
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify(path):
    with path.open(encoding="utf-8-sig") as file:
        rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(file)]
    check(rows and all(a["sec"]<=b["sec"] for a,b in zip(rows,rows[1:])),"Frame clock went backwards")
    title=[r for r in rows if r["titleAlpha"]>=0 and not r["nativeVisible"]]
    menu=[r for r in rows if r["nativeVisible"] and r["stage"]==1]
    first=next(r["sec"] for r in rows if r["logo"]>=0)
    for r in rows:
        if r["sec"]<first:
            check(r["titleAlpha"]<=.025,"Logo missing during visible title")
            continue
        if "logos" in r:
            check(r["logos"]==r["feedbacks"]==1,"Incorrect number of branding widgets")
        check(r["logo"]>=0 and r["button"]>=0,"Missing logo or feedback button")
        if not r["stage"] and r["titleAlpha"]<0:
            check(r["logo"]==0 and r["button"]==0,"Branding leaked into intro")
    for group,native,custom in ((title,"titleAlpha","logo"),(menu,"row","button")):
        ramp=[r for r in group if 0.001<r[native]<0.999]
        check(len(ramp)>=10,f"{native} transition missing")
        check(min(r[native] for r in group)<.05 and max(r[native] for r in group)>.99,"Partial native ramp")
        drift=max(abs(r[native]-r[custom]) for r in group)
        print(f"{custom}: {len(ramp)} ramp samples, maximum difference {drift:.6f}")
        check(drift<.025,f"{custom} does not follow {native}")
    click=next(r["sec"] for r in rows if r["stage"]==1)
    check(any(r["logo"]>.99 and r["row"]==0 and r["sec"]<click for r in title),"Logo hidden on title")
    check(all(r["logo"]>.98 for r in rows if r["sec"]>=click),"Logo blinked at handoff")
    check(any(0<r["promptParent"]<1 and r["stage"]==1 for r in rows),"Prompt exit missing")
    check(rows[-1]["logo"]>.99 and rows[-1]["button"]>.99,"Incomplete final frame")
    print("PASS title, prompt exit, logo continuity and native menu row")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("trace",type=Path)
    verify(parser.parse_args().trace)
