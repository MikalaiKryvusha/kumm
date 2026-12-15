"""261. Expanded offline diagnostic catalogue. Keep recorded rosters out of the mod."""
from pathlib import Path
import runpy
import sys

mapped=runpy.run_path(str(Path(__file__).with_name("mapped.py")))
catalogue=mapped["catalogue"]
require=mapped["require"]
VERIFIED=frozenset({0x4C90A})
PIN="3412c40d09972658e14abed3610609ea71f7b363c5d6f941ed504c7f0c4a97f9"


def checked(records,bad,originals):
    return catalogue["checked"](records,bad,originals,manifest=PIN,school_lists=VERIFIED)


def write(dest,records,bad,tables,*,high=False):
    emit=catalogue["compiler"]["emit"]
    saved=catalogue["captures"](records,bad,high=high)
    dest.mkdir(exist_ok=True,parents=True)
    (dest/"catalogue.inc").write_text("namespace komp::birth { const Catalogue& compiledProfiles(){\n"
        "static const Catalogue data{\n"+",\n".join(emit(t.items()) for t in tables)
        +"};\nreturn data;\n}}\n","ascii")
    (dest/"captures.inc").write_text("const std::vector<Capture> captures="+emit(saved)+";\n","ascii")


def main(dest):
    records,bad,originals=mapped["read"](effect_settings=True)
    tables,excluded=checked(records,bad,originals)
    previous,_=catalogue["checked"](records,bad,originals,manifest=mapped["MAPPED"])
    for before,after in zip(previous,tables,strict=True):
        require(all(after.get(k)==v for k,v in before.items()),"changed old input")
    require(set(tables[0])-set(previous[0])=={0x411AF},"unverified role")
    require(len(excluded)==14,"domain coverage")
    for fid,field,label in [(0x186E,b"DATA","school mismatch"),(0x84B14,b"EFID","profile source manifest")]:
        tag,rows,slots=records[fid]
        changed=[]
        for k,v in rows:
            if k==field:
                v=v[:12]+bytes(4)+v[16:] if k==b"DATA" else b"SHDG"
            changed.append((k,v))
        try:
            checked({**records,fid:(tag,changed,slots)},bad,originals)
        except ValueError as exc:
            require(exc.args[0]==label,exc)
        else:
            raise ValueError(("changed school accepted",fid))
    write(dest,records,bad,tables)
    print("catalogue",*(len(t) for t in tables),"14 excluded, 2 mutations rejected")


if __name__=="__main__":
    main(Path(sys.argv[1]))
