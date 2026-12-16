"""256. Simulated private actor construction and original integer creature readers."""
from collections import Counter
from hashlib import file_digest
import struct
import pefile
from ownership import (EXE,DIGEST,A,B,STOP,require,UC_X86_REG_RCX,UC_X86_REG_RDX,
                       UC_X86_REG_RSP,UC_X86_REG_RIP)
from level_read import Personal, CREATURE, AFTER_CLEAR, LOW
from values import LEVELS, Reader, samples, expanded, verify_layout
from unicorn.x86_const import UC_X86_REG_XMM2

ACTOR_RETURN = 0x659E085
SET = 0x68858B0
READ = 0x666D180
FIELDS = [*range(11),*range(12,33)]


def representation(values):
    require(len(values)==15 and all(0<=v<=0xFFFFFF for v in values),"range")
    base = values.copy()
    changes = []
    for field,key in enumerate((8,9,10,12,19,26),8):
        v=values[field]
        base[field] = min(v,65535) if field<11 else v%256
        if base[field]!=v:
            changes.append((key,v-base[field]))
    return base,changes


class Wide(Reader):
    def __init__(self,image,admitted,values,*,native=None):
        super().__init__(image,admitted)
        base,self.changes=representation(values) if native is None else native
        require(self.put(base),"other field overflow")
        self.base=expanded(base)
        self.expected=expanded(values)
        # Creature remaps Marksman to combat even though the direct raw
        # TESCreature getter maps AV28 to its third group.
        self.expected[FIELDS.index(28)]=values[11]
        self.writes=0
        self.interrupt=None
        vm=self.vm
        for page in [0x666D000,0x65AE000,0x6811000,0x6884000,0x6885000,0x870F000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        for table,offset,fn in [(0x8624380,0x578,READ),(0x8624380,0x580,0x666D140),
                               (0x864A570,0x4F8,0x6811340),(0x864A570,0x500,0x6811290),
                               (0x864F580,0x278,0x6841390),(0x864F580,0x280,0x6841370)]:
            actual,=struct.unpack("<Q",image.get_data(table+offset,8))
            require(actual-image.OPTIONAL_HEADER.ImageBase==fn,"reader identity")
            vm.mem_write(table+offset,struct.pack("<Q",fn))

    def finish_reference(self):
        vm=self.vm
        vm.emu_start(AFTER_CLEAR,ACTOR_RETURN,count=1500)
        require(vm.reg_read(UC_X86_REG_RIP)==ACTOR_RETURN and self.pointer(self.actor+0x138) and
                self.pointer(self.actor+0x50)==self.template and not self.live and not self.pointer(LOW),"private state")
        registers=vm.context_save()
        scratch=0x1A008
        for key,amount in self.changes:
            if self.interrupt==self.writes:
                raise InterruptedError("unavailable modifier")
            vm.mem_write(scratch,struct.pack("<Q",STOP))
            vm.reg_write(UC_X86_REG_RSP,scratch)
            vm.reg_write(UC_X86_REG_RCX,self.actor+0x200)
            vm.reg_write(UC_X86_REG_RDX,key)
            vm.reg_write(UC_X86_REG_XMM2,int.from_bytes(struct.pack("<f",amount),"little"))
            vm.emu_start(SET,STOP,count=1500)
            require(vm.reg_read(UC_X86_REG_RIP)==STOP and vm.reg_read(UC_X86_REG_RSP)==scratch+8,
                    "setter completion")
            self.writes+=1
        vm.context_restore(registers)
        vm.emu_start(ACTOR_RETURN,STOP,count=1500)

    def read(self,obj,species,level):
        Personal.read(self,obj,species,level)
        require(self.values()==self.base,"raw change")
        actual=[self.call(READ,obj,k) for k in FIELDS]
        require(actual==self.expected[:-1],("actor value mismatch",species,level,
                [(k,v,w) for k,v,w in zip(FIELDS,actual,self.expected[:-1],strict=True) if v!=w]))


def test(image):
    verify_layout(image)
    admitted,result=samples()
    writes=Counter()
    for (fid,level),(flags,values) in result.items():
        if level not in LEVELS:
            continue
        t=Wide(image,admitted,values)
        require(t.construct(CREATURE,fid,flags,level),"construction")
        t.handoff(CREATURE,fid,level)
        writes[t.writes]+=1
    print("setter counts",writes)
    require(sum(writes.values())==420 and writes[0]==127,"matrix")
    for mode in ("missing","repeat","interrupted"):
        fid,level=0x1E649,32767
        flags,values=result[fid,level]
        t=Wide(image,admitted,values)
        if mode=="missing":
            t.changes.pop()
        if mode=="repeat":
            t.changes+=t.changes.copy()
        if mode=="interrupted":
            t.interrupt=1
        try:
            require(t.construct(CREATURE,fid,flags,level),"control")
            t.handoff(CREATURE,fid,level)
        except InterruptedError:
            require(mode=="interrupted" and t.writes==1,"unexpected interruption")
        except ValueError as error:
            require(mode=="missing" and error.args[0][0]=="actor value mismatch",error)
        else:
            require(mode=="repeat","negative control escaped")
            continue
        require(not t.first_map and not t.head and not t.lookup(),"partial publication")
    try:
        representation([0]*8+[0x1000001]+[0]*6)
    except ValueError as exc:
        require(exc.args[0]=="range",exc)
    else:
        raise ValueError("precision")
    print("PASS 420 profiles and levels, omission, interruption, repeated setter, range")


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        test(image)
