"""255. Test fixed TES base readers with prepared numbers on the isolated 244 stand."""
from collections import Counter
from hashlib import file_digest
import pefile
import runpy
import struct
import subprocess
from level_read import Personal, CREATURE
from ownership import EXE, DIGEST, B, ROOT, require
from spells import tables, LIB

DOMAIN = runpy.run_path(str(ROOT/"testcases/tools/komp-scene/actor252/catalogue.py"))
LEVELS = (1,15,19,115,116,124,255,256,372,32767)
GET, ATTACK = 0x6841390, 0x6841490
MAXIMA = [255]*8+[65535]*3+[255]*3+[65535]


class Reader(Personal):
    def __init__(self,image,admitted):
        super().__init__(image)
        self.verified_species=admitted
        for page in [0x6841000,0x66B2000,0x692A000,0x6920000,0xE64000]:
            self.vm.mem_map(page,4096)
            self.vm.mem_write(page,image.get_data(page,4096))
        self.vm.mem_map(0x864F000,4096)
        for offset,table in [(0,0x864F580),(0x48,0x864F830),(0xE8,0x864F9A8),(0x1A8,0x864FAD0)]:
            self.vm.mem_write(B+offset,struct.pack("<Q",table))
        for table,offset,fn in [(0x864F830,0x90,0x6841A60),(0x864F830,0x98,0x68417E0),
                                (0x864F9A8,0x20,0x6841860)]:
            self.vm.mem_write(table+offset,struct.pack("<Q",fn))

    def put(self,values):
        if len(values)!=15 or any(not 0<=v<=limit for v,limit in zip(values,MAXIMA)):
            return False
        for offset,fmt,fields in [(0x100,"<8B",values[:8]),(0xF0,"<H",values[8:9]),
                                  (0x54,"<HH",values[9:11]),(0x1E9,"<3B",values[11:14]),
                                  (0x1B0,"<H",values[14:])]:
            self.vm.mem_write(self.template+offset,struct.pack(fmt,*fields))
        return True

    def values(self):
        return [self.call(GET,self.template,i) for i in [*range(11),*range(12,33)]]+[self.call(ATTACK,self.template+0x1A8)]

    def read(self,obj,species,level):
        super().read(obj,species,level)
        require(self.values()==self.expected,"changed first state")


def expanded(values):
    return values[:11]+[v for v in values[11:14] for _ in range(7)]+values[14:]


def verify_layout(image):
    tables(image)
    addresses=LIB.read_bytes()
    for index,table,slot,expected in [(1045011,0x864F580,0x278,GET),
            (1045013,0x864F830,0x90,0x6841A60),(1045013,0x864F830,0x98,0x68417E0),
            (1045021,0x864F9A8,0x20,0x6841860),(1045033,0x864FAD0,0x20,ATTACK)]:
        require(struct.unpack_from("<I",addresses,96+4*index)[0]==table and
                struct.unpack("<Q",image.get_data(table+slot,8))[0]==expected+image.OPTIONAL_HEADER.ImageBase,
                "getter identity")


def oracle(fid,records,originals):
    fields=dict(records[fid][1])
    flags,mp,ft,_,anchor,_,_=struct.unpack("<IHHHhHH",fields[b"ACBS"])
    _,combat,magic,stealth,_,hp,_,attack,*attrs=struct.unpack("<4B4H8B",fields[b"DATA"])
    automatic=bool(flags&128) or fid==0x6E912
    if automatic:
        anchor=1
    elif anchor<=0:
        anchor=struct.unpack_from("<h",dict(originals[fid][1])[b"ACBS"],10)[0]
    require(anchor>0,"invalid source anchor")

    def at(level):
        diff=level-anchor
        skills=[max(0,v+2*(level if automatic else diff)) for v in (combat,magic,stealth)]
        return (flags & ~128,attrs+[max(1,hp+2*diff*hp//(2*anchor+3)),
                mp+diff*mp//anchor,ft+3*diff*ft//(3*anchor+17),*skills,
                max(1,attack+(level if automatic else diff)) if attack else 0])
    return at


def samples():
    records,bad,originals=DOMAIN["domain"]["read"]()
    compiled,_=DOMAIN["checked"](records,bad,originals)
    admitted=frozenset(compiled[0])
    expected={fid:oracle(fid,records,originals) for fid in admitted}
    levels=set(LEVELS)
    edges=[]
    for fid,at in expected.items():
        last=at(32767)[1]
        for field,limit in enumerate(MAXIMA):
            if last[field]<=limit:
                continue
            lo,hi=1,32767
            while hi-lo>1:
                mid=(lo+hi)//2
                if at(mid)[1][field]>limit:
                    hi=mid
                else:
                    lo=mid
            levels.update((lo,hi))
            edges.append((fid,field,lo,hi))
    path=ROOT/".work/komp112/actor253/values.exe"
    output=subprocess.run([str(path),*map(str,sorted(levels))],check=True,text=True,capture_output=True)
    result={}
    for line in output.stdout.splitlines():
        fid,level,flags,*values=map(int,line.split())
        require(fid in admitted and level in levels and (fid,level) not in result and
                (flags,values)==expected[fid](level),"invalid source input")
        result[fid,level]=(flags,values)
    require(len(result)==len(admitted)*len(levels),"missing source rows")
    for fid,field,lo,hi in edges:
        require(result[fid,lo][1][field]<=MAXIMA[field]<result[fid,hi][1][field],"wrong threshold")
    require((0x1E649,12,97,98) in edges and (0x6E912,11,115,116) in edges,"known crossings")
    print(len(result),"source rows,",len(edges),"overflow transitions")
    return admitted,result


def run(image):
    verify_layout(image)
    admitted,result=samples()
    tested=set()
    counts=Counter()
    for (fid,level),(flags,values) in result.items():
        if level not in LEVELS:
            continue
        tested.add((fid,level))
        reader=Reader(image,admitted)
        if not reader.put(values):
            require(not reader.starts and not reader.lookup(),"published on refusal")
            counts["refused"]+=1
            if (fid,level)==(0x6E912,116):
                require(values[11]==257,"wolf boundary")
                narrowed=[n & mask for n,mask in zip(values,MAXIMA)]
                require(reader.put(narrowed) and reader.call(GET,B,14)==1,"narrowing control")
            continue
        reader.expected=expanded(values)
        require(reader.construct(CREATURE,fid,flags,level),"construction")
        reader.handoff(CREATURE,fid,level)
        counts["matched"]+=1
        if (fid,level)==(0x6E912,115):
            require(reader.call(GET,B,14)==255,"last unwrapped wolf")
        if (fid,level)==(0x1E649,15):
            require([reader.call(GET,B,k) for k in (14,22,28)]==[50,90,45],"skill groups")
    require(tested=={(fid,level) for fid in admitted for level in LEVELS} and
            counts=={"matched":127,"refused":293},"coverage")
    probe=Reader(image,admitted)
    for i,limit in enumerate(MAXIMA):
        for v in (limit-1,limit):
            test=[1]*15
            test[i]=v
            require(probe.put(test) and probe.values()==expanded(test),"positive boundary")
        test[i]=limit+1
        require(not probe.put(test) and not probe.starts,"overflow")
        test[i]=-1
        require(not probe.put(test) and not probe.starts,"negative")
    print("420 inputs",counts,"15 field boundaries, raw AV28=45 on L15 imp")
    print("wolf L115: 255, L116: 257 rejected, deliberate narrowing returns 1")


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        run(image)
