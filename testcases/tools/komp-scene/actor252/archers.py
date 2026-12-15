"""263. Exercise only bounded, independently repeated unit leaves."""
from pathlib import Path
import runpy
import sys

earlier=runpy.run_path(str(Path(__file__).with_name("expanded.py")))
catalogue=earlier["catalogue"]
require=earlier["require"]
PIN="5dbd25505263b5c6fe823994d4829bf264735f52eb3459d11f03a2385e80b887"


def checked(records,bad,originals):
    return catalogue["checked"](records,bad,originals,manifest=PIN,
                                school_lists=earlier["VERIFIED"],archers=True)


def main(dest):
    records,bad,originals=earlier["mapped"]["read"](effect_settings=True)
    old,_=earlier["checked"](records,bad,originals)
    tables,excluded=checked(records,bad,originals)
    for past,present in zip(old,tables,strict=True):
        require(all(present[k]==v for k,v in past.items()),"changed old input")
    require(set(tables[0])-set(old[0])=={0x84B19,0x84B1A,0x84B1B,0x84B1C} and
            len(excluded)==10,"domain")
    # Keep the behavior guard independent of the content hash.
    for fid,field in [(0x26870,b"LVLF"),(0x3FAE5,b"LVLO")]:
        tag,rows,slots=records[fid]
        changed=rows.copy()
        p=next(n for n,row in enumerate(rows) if row[0]==field)
        raw=rows[p][1]
        changed[p]=(field,b"\x00" if field==b"LVLF" else raw[:8]+b"\x08\x00"+raw[10:])
        other={**records,fid:(tag,changed,slots)}
        _,pins,_,levels,links=catalogue["select"](other,bad,originals,earlier["VERIFIED"],archers=True)
        try:
            catalogue["compiler"]["compile_profiles"](other,bad,pins=pins,anchors=levels,links=links,
                school_lists=earlier["VERIFIED"],archers=True)
        except ValueError as exc:
            require(exc.args[0]=="unsupported repetition",exc)
        else:
            raise ValueError("unsupported multiplicity")
    earlier["write"](dest,records,bad,tables,high=True)
    print("catalogue",*(len(t) for t in tables),"excluded",len(excluded),"2 invalid modes rejected")


if __name__=="__main__":
    main(Path(sys.argv[1]))
