"""259. Exercise the six-school caller and native list ranking in synthetic memory."""
from hashlib import file_digest
from pathlib import Path
import runpy
import struct
import pefile
from ownership import (EXE,DIGEST,A,require,UC_HOOK_CODE,STACK,STOP,
                       UC_X86_REG_RCX,UC_X86_REG_RDX,UC_X86_REG_RSP,UC_X86_REG_RIP,UC_X86_REG_RAX)
from unicorn.x86_const import UC_X86_REG_R8,UC_X86_REG_XMM0
from wide import Wide
from level_read import CREATURE
from values import verify_layout

MAPPED=runpy.run_path(str(Path(__file__).resolve().parents[1]/"actor252/mapped.py"))
LIST=0x42000
ACTOR_LIST,PER_SCHOOL=0x68B6A90,0x68B6BE0
CAST,COST,RANDOM,FREE=0x6BFC4D6,0x687F1D0,0x681B570,0xD989C0
STALKER=0x411AF
ENTRIES=[(1,0x84B14),(25,0x3C3E7),(25,0x3C3E6),(50,0x3C3E9),(50,0x3C3E8),
         (50,0x3C3EA),(50,0x3C3EB),(75,0x3C3EC),(75,0x3C3ED),(75,0x3C3EE)]


def source():
    records,_=MAPPED["source"]["read_records"](all_actors=True,extra_kinds=(b"MGEF",),
                                               resolver=MAPPED["PluginIDs"])
    tag,actor,mapping=records[STALKER]
    require(tag==b"CREA" and dict(actor)[b"EDID"]==b"Stalker\0" and
            0x4C90A in [mapping.resolve(int.from_bytes(v,"little")) for k,v in actor if k==b"SPLO"],
            "actor source")
    kind,rows,mapping=records[0x4C90A]
    require(kind==b"LVSP" and dict(rows)[b"LVLF"]==b"\x02" and dict(rows)[b"LVLD"]==b"\0","list")
    school=records[0x186E]
    require(school[0]==b"MGEF" and dict(school[1])[b"EDID"]==b"DRSK\0" and
            struct.unpack_from("<I",dict(school[1])[b"DATA"],12)[0]==2,"school")
    result=[]
    for field,v in rows:
        if field!=b"LVLO":
            continue
        level,local,count=struct.unpack("<H2xIH2x",v)
        fid=mapping.resolve(local)
        tag,data,_=records[fid]
        require(count==1 and tag==b"SPEL" and [v for k,v in data if k==b"EFID"]==[b"DRSK"] and
                [v[:4] for k,v in data if k==b"EFIT"]==[b"DRSK"],"effect")
        result.append((level,fid))
    require(result==ENTRIES,"entry order")
    return result


class School(Wide):
    def __init__(self,image,entries,level,skill,random_value):
        # Synthetic independent controls: vary the creature's magic group
        # while holding its other primary statistics and personal level fixed.
        super().__init__(image,{STALKER},[50]*8+[100,50,50,40,skill,30,15])
        vm=self.vm
        for page in [0x68B6000,0x664B000,0x664C000,0x6880000,0x6BFC000,0x687F000,
                     0x681B000,0xD98000,0xF5C000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        vm.mem_map(LIST,0x8000)
        vm.mem_write(LIST+0x60,b"\x00\x02")
        self.spells={}
        for i,(minimum,fid) in enumerate(entries):
            spell=LIST+0x1000+i*0x400
            node=LIST+0x50 if not i else LIST+0x100+0x10*i
            entry=LIST+0x400+i*0x20
            following=LIST+0x100+0x10*(i+1) if i+1<len(entries) else 0
            vm.mem_write(node,struct.pack("<QQ",entry,following))
            vm.mem_write(entry,struct.pack("<H6xQH",minimum,spell,1))
            vm.mem_write(spell+0x10,struct.pack("<I",fid))
            vm.mem_write(spell+0x50,struct.pack("<Q",spell+0x100))
            vm.mem_write(spell+0x128,struct.pack("<Q",spell+0x200))
            vm.mem_write(spell+0x2BC,struct.pack("<I",2))
            self.spells[spell]=fid
        self.roll=random_value
        self.draws=[]
        self.skills=[]
        for site in [CAST,COST,RANDOM,FREE,PER_SCHOOL]:
            vm.hook_add(UC_HOOK_CODE,self.service,begin=site,end=site)
        require(self.construct(CREATURE,STALKER,0,level),"construct")
        self.read(A,STALKER,level)

    def service(self,vm,pc,size,user):
        obj=vm.reg_read(UC_X86_REG_RCX)
        if pc==PER_SCHOOL:
            require(obj==LIST,"unexpected spell source")
            self.skills.append((vm.reg_read(UC_X86_REG_RDX),vm.reg_read(UC_X86_REG_R8)))
            return
        stack=vm.reg_read(UC_X86_REG_RSP)
        caller=self.pointer(stack)
        if pc==CAST:
            require(obj in self.spells and caller in (0x68B68B5,0x68B695D,0x68B6DA7),"RTTI")
            # Direct SpellItem with its MagicItem at +30. No nested lists.
            vm.reg_write(UC_X86_REG_RAX,{0x68B68B5:obj+0x30,0x68B695D:0,0x68B6DA7:obj}[caller])
        elif pc==COST:
            require(obj-0x100 in self.spells,"effect owner")
            vm.reg_write(UC_X86_REG_XMM0,0x3F800000)  # one nonzero cost per effect
        elif pc==RANDOM:
            require(caller==0x68B691A,"unexpected chance roll")
            self.draws.append(self.skills[-1])
            vm.reg_write(UC_X86_REG_RAX,self.roll)
        else:
            require(not obj or 0x30000<=obj<self.heap,"foreign node")
        vm.reg_write(UC_X86_REG_RSP,stack+8)
        vm.reg_write(UC_X86_REG_RIP,caller)

    def choose(self):
        vm=self.vm
        vm.mem_write(STACK,struct.pack("<Q",STOP))
        vm.reg_write(UC_X86_REG_RSP,STACK)
        vm.reg_write(UC_X86_REG_RCX,LIST)
        vm.reg_write(UC_X86_REG_RDX,A)
        vm.emu_start(ACTOR_LIST,STOP,count=30000)
        require(vm.reg_read(UC_X86_REG_RIP)==STOP and vm.reg_read(UC_X86_REG_RSP)==STACK+8,"caller")
        node=vm.reg_read(UC_X86_REG_RAX)
        if not node:
            return None
        require(not self.pointer(node+8),"duplicate school")
        return self.spells[self.pointer(node)]


def test(image):
    verify_layout(image)
    entries=source()
    trials=0
    for level in (1,372):
        for skill in (0,1,24,25,49,50,74,75,100,65535,65536):
            # This oracle describes the bounded native threshold input.
            eligible=[(k,v) for k,v in entries if k<=skill%65536]
            options=[v for k,v in eligible if k==eligible[-1][0]]
            for roll in range(max(1,len(options))):
                t=School(image,entries,level,skill,roll)
                selected=t.choose()
                require(t.skills==[(i,skill) for i in range(6)],("school inputs",t.skills))
                require(t.draws==([(2,skill)] if options else []),("draws",t.draws))
                require(selected==(options[roll] if options else None),("rank",level,skill,selected))
                trials+=1
    print(trials,"calls, six schools per call, DRSK selections at 1/25/50/75")
    print("personal level 1 and 372 agree. Native skill 65536 wraps to 0 at the selector.")


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        test(image)
