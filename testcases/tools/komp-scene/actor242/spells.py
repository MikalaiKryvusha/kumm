"""254. Only spell-list membership in isolated emulator state, never active magic."""
from hashlib import file_digest,sha256
import struct
from ownership import (EXE,DIGEST,GAME,A,B,C,require,UC_HOOK_CODE,STACK,STOP,
                       UC_X86_REG_RCX,UC_X86_REG_RDX,UC_X86_REG_RSP,UC_X86_REG_RIP)
from level_read import Personal
import pefile

ADD, REMOVE, HAS, MARK, FREE = 0x659F1D0, 0x65C5350, 0x68869A0, 0x6610450, 0xD989C0
D,PLAYER,PLAYER_BASE=0x42000,0x43000,0x44000
OLD, FIRST, SECOND=0x45000,0x46000,0x47000
LIB=GAME/"OBSE/Plugins/versionlib-1-512-105-0.bin"


def tables(image):
    data=LIB.read_bytes()
    require(sha256(data).hexdigest()=="15ed36e9c64310c8dd4b82c38c38332924e96c718206f1e4760a03b47a1320f4",
            "version library")
    values=[]
    for index in (1039474,1044400):
        vtable,=struct.unpack_from("<I",data,96+4*index)
        for slot,target in ((0xC7,ADD),(0xC8,REMOVE),(0x62,0x1297FC0),(0x6A,0xD81BE0)):
            fn,=struct.unpack("<Q",image.get_data(vtable+slot*8,8))
            require(fn-image.OPTIONAL_HEADER.ImageBase==target,"method identity")
        values.append(vtable)
    require(image.get_data(0x659F221,5)==bytes.fromhex("e8ca6f2e00") and
            image.get_data(0x65C53DE,5)==bytes.fromhex("e8cd1c2c00"),"list calls")
    return values


class Pair(Personal):
    def __init__(self,image,vtable,shared):
        super().__init__(image)
        vm=self.vm
        vm.mem_map(D,0x6000)
        for page in [0x659F000,0x65C5000,0x6886000,0x6887000,0x65AE000,0xD98000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        self.freed=set()
        self.marked=[]
        for actor,base in [(A,B),(C,B if shared else D),(PLAYER,PLAYER_BASE)]:
            vm.mem_write(actor,struct.pack("<Q",vtable))
            vm.mem_write(actor+0x50,struct.pack("<Q",base))
            vm.mem_write(base+0xA0,struct.pack("<Q",OLD))
        vm.mem_write(0x941F708,struct.pack("<Q",PLAYER))
        for site in [MARK,FREE]:
            vm.hook_add(UC_HOOK_CODE,self.service,begin=site,end=site)

    def service(self,vm,pc,size,user):
        arg=vm.reg_read(UC_X86_REG_RCX)
        if pc==MARK:
            require(vm.reg_read(UC_X86_REG_RDX)==0x20,"change mask")
            self.marked.append(arg)
            vm.emu_stop()
            return
        require(0x30000<=arg<self.heap and arg not in self.freed and
                vm.reg_read(UC_X86_REG_RDX)==16,"unexpected free")
        self.freed.add(arg)
        vm.mem_write(arg,bytes(16))
        rsp=vm.reg_read(UC_X86_REG_RSP)
        vm.reg_write(UC_X86_REG_RIP,self.pointer(rsp))
        vm.reg_write(UC_X86_REG_RSP,rsp+8)

    def change(self,operation,actor,spell,expected):
        vm=self.vm
        vm.mem_write(STACK,struct.pack("<Q",STOP))
        vm.reg_write(UC_X86_REG_RSP,STACK)
        vm.reg_write(UC_X86_REG_RCX,actor)
        vm.reg_write(UC_X86_REG_RDX,spell)
        before=len(self.marked)
        boundary=0x659F263 if operation==ADD else 0x65C541B
        vm.emu_start(operation,boundary,count=1000)
        require(vm.reg_read(UC_X86_REG_RIP)==(MARK if expected else boundary),"exit edge")
        require(self.marked[before:]==([self.pointer(actor+0x50)] if expected else []),"changed owner")

    def contains(self,actor,spell):
        base=self.call(0x65AE140,actor,0)
        require(base==self.pointer(actor+0x50),"base lookup")
        return bool(self.call(HAS,base+0x98,spell)&255)


def exercise(image):
    for table in tables(image):
        for shared in (False,True):
            for actor,other in [(A,C),(C,A)]:
                t=Pair(image,table,shared)
                t.change(REMOVE,actor,FIRST,False)
                t.change(ADD,actor,FIRST,True)
                require(t.contains(actor,FIRST) and t.contains(other,FIRST)==shared,"cross-life insertion")
                t.change(ADD,actor,FIRST,False)
                t.change(ADD,other,SECOND,True)
                require(t.contains(other,SECOND) and t.contains(actor,SECOND)==shared,"reverse insertion")
                t.change(REMOVE,other,FIRST,shared)
                require(t.contains(actor,FIRST)!=shared and not t.contains(other,FIRST),"cross-life removal")
                if not shared:
                    t.change(REMOVE,actor,FIRST,True)
                t.change(REMOVE,other,SECOND,True)
                for owner in (A,C,PLAYER):
                    require(t.contains(owner,OLD) and not t.contains(owner,FIRST) and
                            not t.contains(owner,SECOND),"residue")
                require(t.heap==0x30020 and len(t.freed)==2 and len(t.marked)==4,"lifecycle")
    print("Both virtual tables, both insertion orders: shared list bleeds, private lists isolated")
    print("8 trials: duplicate and missing operations skipped, 16 allocated nodes released")


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        exercise(image)
