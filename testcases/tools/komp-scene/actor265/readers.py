"""Case 265. Isolated native level/stat readers, no live game or shared TES memory."""
from hashlib import file_digest
from pathlib import Path
import subprocess
import sys
from threading import Timer
import pefile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"actor242"))
from ownership import EXE, DIGEST, ROOT, require, A
from level_read import CREATURE
from values import verify_layout
from wide import Wide, representation

# Independent raw numeric anchors of the frozen actor263 inputs (all L1).
# The private trial differs from the 0.4.0 release on the owner's machine.
BASES = {
    0x6E912:(592,[30,25,35,40,25,35,10,45],20,0,100,25,5,25,5),
    0x84B1A:(4676,[25,30,30,35,12,40,10,40],18,0,28,40,5,20,5),
    0x1E649:(624,[50,20,70,40,30,55,10,60],15,20,21,20,60,15,4),
}
EXPECTED = [(0x6E912,9),(0x6E912,37),(0x84B1A,40)] + [
    (0x1E649,n) for n in (255,255,256,256,372,300)]


def receive(image, stream, oracle=None):
    entries = {}
    seen = []
    inputs = []
    restored = 0
    for line in stream.stdout:
        action,*fields=line.split()
        campaign,uid,attempt,*args=map(int,fields)
        key=campaign,uid,attempt
        if action=="create":
            species,flags,level,*encoded=args
            require(key==(50,len(entries)+1,1) and key not in entries,"duplicate creation")
            require((species,level)==EXPECTED[len(entries)],"wrong source or level")
            if oracle is None:
                initial,attrs,hp,mp,ft,combat,magic,stealth,attack=BASES[species]
                values=attrs+[hp+2*(level-1)*hp//5,mp*level,ft+3*(level-1)*ft//20,
                              combat+2*level,magic+2*level,stealth+2*level,attack+level]
            else:
                initial,values=oracle[species](level)
            require(flags==initial,"flags")
            require(len(encoded)==16+2*encoded[15],"shape")
            plan=encoded[:15],list(zip(encoded[16::2],encoded[17::2],strict=True))
            require(plan==representation(values),"narrowed value")
            inputs.append((species,flags,level,values,plan))
            guest=Wide(image,BASES.keys(),values,native=plan)
            require(guest.construct(CREATURE,species,flags,level),"construct")
            guest.handoff(CREATURE,species,level)
            require(guest.lookup()==A and guest.starts==1,"native ownership")
            # Each independent emulator uses the same synthetic native address
            # and key. Distinct test handles identify the separate VMs only.
            entries[key]=(guest,species,level,0xF000+uid,key)
            seen.append((level,values[8]))
        else:
            require(action=="recover" and key==(50,2,1) and not args and restored<3,"unexpected lookup")
            restored+=1
        guest,species,level,handle,owner=entries[key]
        guest.read(guest.lookup(),species,level)
        require(guest.starts==1 and len(guest.head)==1,"repeat publication")
        if action=="recover":
            if restored==1:
                handle=0xF099
            elif restored==2:
                owner=(owner[0],owner[1],owner[2]+1)
        print(*owner,handle,file=stream.stdin,flush=True)
    require(stream.wait(timeout=10)==0 and len(entries)==len(EXPECTED) and restored==3,"handoff")
    require(seen[:2]==[(9,84),(37,308)],"wolf health")
    print("PASS isolated native reads (level,health)",seen,"lost reply recovered once")
    return inputs


def run(image,exe=ROOT/".work/komp112/actor265/handoff.exe",oracle=None):
    with subprocess.Popen([str(exe),"--readers"],
                          stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        deadline=Timer(30,proc.kill)
        deadline.start()
        try:
            return receive(image,proc,oracle)
        finally:
            deadline.cancel()
            deadline.join()
            if proc.poll() is None:
                proc.kill()


if __name__=="__main__":
    with EXE.open("rb") as f:
        require(file_digest(f,"sha256").hexdigest()==DIGEST,"wrong executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        verify_layout(image)
        run(image)
