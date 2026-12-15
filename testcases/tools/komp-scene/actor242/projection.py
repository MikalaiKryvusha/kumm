"""257. Verify C++ prepared fields before passing them to the isolated consumer."""
from collections import Counter
from hashlib import file_digest
import subprocess
import pefile
from ownership import EXE, DIGEST, ROOT, require
from level_read import CREATURE
from values import LEVELS, samples, verify_layout
from wide import Wide, representation


def verify(lines,inputs):
    result={}
    for line in lines:
        fid,level,*fields=map(int,line.split())
        key=fid,level
        require(key in inputs and key not in result and len(fields)>=16,"key")
        require(0<=fields[15]<=6 and len(fields)==16+2*fields[15],"shape")
        raw,parts=fields[:15],list(zip(fields[16::2],fields[17::2],strict=True))
        require((raw,parts)==representation(inputs[key][1]),"numeric mismatch")
        result[key]=(raw,parts)
    require(result.keys()==inputs.keys(),"coverage")
    return result


def test(image):
    verify_layout(image)
    admitted,inputs=samples()
    levels=sorted({level for _,level in inputs})
    path=ROOT/".work/komp112/actor253/values.exe"
    lines=subprocess.run([str(path),"--native",*map(str,levels)],check=True,
                         capture_output=True,text=True).stdout.splitlines()
    native=verify(lines,inputs)
    k=next(i for i,row in enumerate(lines) if len(row.split())>=20)
    for index,label in [(2,"numeric mismatch"),(17,"shape"),(18,"numeric mismatch"),(19,"numeric mismatch")]:
        values=lines[k].split()
        values[index]=str(int(values[index])+1)
        damaged=lines.copy()
        damaged[k]=" ".join(values)
        try:
            verify(damaged,inputs)
        except ValueError as exc:
            require(exc.args[0]==label,exc)
        else:
            raise ValueError("unverified change")
    counts=Counter()
    for (fid,level),plan in native.items():
        if level not in LEVELS:
            continue
        flags,values=inputs[fid,level]
        t=Wide(image,admitted,values,native=plan)
        require(t.construct(CREATURE,fid,flags,level),"constructor")
        t.handoff(CREATURE,fid,level)
        counts[t.writes]+=1
    require(sum(counts.values())==420 and counts[0]==127,"matrix")
    print("C++ input plans",len(native),"4 damaged plans rejected, native setters",counts)


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        test(image)
