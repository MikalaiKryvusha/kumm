from pathlib import Path
import runpy, re

lib=runpy.run_path(str(Path(__file__).with_name("komp040_growth200.py")))
root, actors, require = (lib[k] for k in ("ROOT","actors","require"))
BASE={"wolf":(25,5,25),"ogre":(33,0,0),"imp":(20,60,15),"xivilai":(45,45,10),"armed":(45,45,10)}


def verify(role, level, values, control=False):
    require(len(values)==24, (role, level, "missing skills"))
    for av,actual in enumerate(values[3:],12):
        category=0 if av<=18 or av==28 else 1 if av<=25 else 2
        expected=BASE[role][category]+2*level
        if control:
            expected%=256
        require(actual==expected,(role,level,av,expected,actual))


def persistence():
    d=root/"skills202b"
    before,after=actors(d,"active"),actors(d,"loaded")
    require(before==after and len(before)==15,"RefID, form or level changed")
    log=(d/"weather.log").read_text("utf8")
    runtime=(d/"runtime.log").read_text("utf8",errors="replace")
    first,last=re.findall(r"^([\d:]+) [\d.]+ allskills  (OK [^\n]+)$",log,re.M)
    start,end=first[0],last[0]
    saved,=re.findall(r"^([\d:]+) [\d.]+ quicksave  OK ",log,re.M)
    loads=re.findall(r"^\[2026-12-15 ([\d:]+)\.\d+\].*?StatusEffectFix\] after load:",runtime,re.M)
    require(any(start<saved<load<end for load in loads),"missing reload")
    for step,(_,response) in (("before",first),("after",last)):
        seen=set()
        sample=(d/(step+".txt")).read_text("utf8").strip()
        require(sample==response,step)
        for obj,raw in re.findall(r"BP_(Wolf|Ogre)_C_\d+:([0-9,-]+)",sample):
            values=list(map(int,raw.split(",")))
            role=obj.lower()
            hp=20 if role=="wolf" else 26
            level,=[l for l in (9,111,115,116,124,255,256,372) if hp*(2*l+3)//5==values[0]]
            slot={255:120,256:121,372:122}.get(level,level)
            base=(0x6400670c if role=="wolf" else 0x64006c52)+slot-1
            require(before[f"{base:08x}"][1]==level,(role,level))
            verify(role,level,values,control=level==124)
            seen.add((role,level))
        require(len(seen)==14,step)
    print("14 actors x 21 modified skills before and after reload, including two uncorrected controls")


def delivered():
    d=root/"skills203"
    log=(d/"weather.log").read_text("utf8")
    samples=lib["samples"](log)
    snapshots=actors(d,"final")
    keys=re.findall(r" comparison (\w+) OK (64[0-9a-f]{6})$",log,re.M)
    expected={"wolf115":"6400677e","wolf116":"6400677f","wolf124":"64006787",
              "ogre124":"64006ccd","imp124":"64006403","xivilai124":"640048ad",
              "armed124":"6400498f","wolf9":"64006714","wolf37":"64006730",
              "ogre9":"64006c5a","ogre37":"64006c76"}
    require(len(keys)==len(expected) and dict(keys)==expected and samples.keys()==expected.keys(),
            "unexpected test subject")
    require(len({snapshots[base][0] for base in expected.values()})==len(expected)
            and len({obj for obj,_ in samples.values()})==len(expected),"duplicate actor")
    bases={"wolf":(20,0,100),"ogre":(26,0,56),"imp":(15,20,21),"xivilai":(18,8,56),"armed":(18,8,56)}
    for label,base in keys:
        role,num=re.fullmatch(r"([a-z]+)(\d+)",label).groups()
        level=int(num)
        require(snapshots[base][1]==level,(label,base))
        values=samples[label][1]
        hp,mp,ft=bases[role]
        require(values[:3]==[hp*(2*level+3)//5,mp*level,ft*(3*level+17)//20],label)
        verify(role,level,values)
    print("Installed: 11 actors, 231 skill values and 33 resource values")


if __name__=="__main__":
    persistence()
    delivered()
