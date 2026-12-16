"""266. Two native creature constructors sharing the same isolated TES world.

Use inputs captured from the real manager callback in 265. This exercises the
numeric subset of construction; a controlled modifier is not a combat hit.
"""
import struct
from hashlib import file_digest
import pefile
from readers import BASES
from ownership import (A, B, EXE, DIGEST, INSERT, FORMS, require, UC_HOOK_CODE,
                       UC_X86_REG_RCX, UC_X86_REG_RDX, UC_X86_REG_RSP, UC_X86_REG_RIP)
from actors import ALLOC
from spells import FREE
from level_read import CREATURE, KIND, LOW
from numbers import CURSOR
from repeat import members, add
from values import expanded, verify_layout
from wide import Wide, FIELDS, READ, SET, UC_X86_REG_XMM2


class Pair(Wide):
    def __init__(self,image,rows):
        self.rows=rows
        _,_,_,values,plan=rows[0]
        super().__init__(image,BASES.keys(),values,native=plan)
        self.allocations={}
        self.vm.mem_map(FREE & ~4095,4096)
        self.vm.hook_add(UC_HOOK_CODE,self.free,begin=FREE,end=FREE)
        self.vm.mem_map(0x40000,0x2000)
        self.keys=[]
        self.bodies=[A,0x40000]
        self.bases=[B,0x41000]
        # Only the four virtual-table pointers are shared, never the state.
        for offset in (0,0x48,0xE8,0x1A8):
            self.vm.mem_write(self.bases[1]+offset,bytes(self.vm.mem_read(B+offset,8)))
        for i in range(2):
            self.keys.append(self.number(CURSOR))
            require(len(set(self.keys))==len(self.keys),"duplicate reservation")
            self.select(i)
            species,flags,level,_,plan=rows[i]
            self.deferred.clear()
            self.first_clear.clear()
            self.changes=plan[1]
            self.writes=0
            require(self.put(plan[0]),"input")
            # Unicorn may reuse a translation spanning the stop address
            # from the previous invocation. Keep all guest data intact.
            if i:
                self.vm.ctl_flush_tb()
            require(self.construct(CREATURE,species,flags,level),"constructor")
            require(self.writes==len(self.changes),"setter count")
            self.verify(i)
        require(not self.live and not self.head and not self.visible,"early registration")
        self.verify(0)
        require(self.pointer(A+0x138)!=self.pointer(self.bodies[1]+0x138),"shared process")
        self.defer=False

    def external(self,vm,pc,size,data):
        if pc==ALLOC:
            self.allocations[self.heap]=vm.reg_read(UC_X86_REG_RCX)
        super().external(vm,pc,size,data)

    def free(self,vm,pc,size,data):
        ptr=vm.reg_read(UC_X86_REG_RCX)
        rsp=vm.reg_read(UC_X86_REG_RSP)
        length=vm.reg_read(UC_X86_REG_RDX)
        require((length,self.pointer(rsp)) in ((8,0x6884027),(144,0x6884233))
                and self.allocations.get(ptr)==length,"foreign or repeated modifier free")
        del self.allocations[ptr]
        vm.reg_write(UC_X86_REG_RSP,rsp+8)
        vm.reg_write(UC_X86_REG_RIP,self.pointer(rsp))

    def select(self,i):
        self.actor,self.template,self.form_key=self.bodies[i],self.bases[i],self.keys[i]
        _,_,_,values,plan=self.rows[i]
        self.expected=expanded(values)
        self.expected[FIELDS.index(28)]=values[11]
        self.base=expanded(plan[0])

    def verify(self,i):
        self.select(i)
        species,_,level,_,_=self.rows[i]
        self.read(self.actor,species,level)

    def transfer(self,i):
        self.verify(i)
        key,actor=self.form_key,self.actor
        require(not self.lookup(key) and actor not in members_if_any(self),"unexpected owner")
        self.call(INSERT,FORMS,key,actor)
        require(self.lookup(key)==actor and self.first_map[-1]==(key,KIND[CREATURE],self.template),
                "first map state")
        self.verify(i)
        require(actor not in members_if_any(self),"expected map-only boundary")
        add(self,actor)
        require(self.pointer(LOW)==actor and self.lookup(key)==actor,"incomplete handoff")
        self.verify(i)

    def change(self,i,amount):
        actor=self.lookup(self.keys[i])
        require(actor==self.bodies[i],"wrong target")
        bits=int.from_bytes(struct.pack("<f",amount),"little")
        self.vm.reg_write(UC_X86_REG_XMM2,bits)
        self.call(SET,actor+0x200,8)

    def health(self):
        return [self.call(READ,self.lookup(k),8) for k in self.keys]


def members_if_any(world):
    return members(world) if world.pointer(LOW) else []


def verify_pair(image,rows):
    require(len(rows)==2 and rows[0][0]==rows[1][0],"species")
    for first in (0,1):
        scene=Pair(image,rows)
        scene.transfer(first)
        scene.transfer(1-first)
        require(members(scene)==[scene.bodies[1-first],scene.bodies[first]] and
                len(scene.live)==len(scene.head)==scene.starts==2,"shared registry membership")
        initial=[row[3][8] for row in rows]
        require(scene.health()==initial,"initial health")
        for target in (0,1):
            before=scene.allocations.copy()
            scene.change(target,-6)
            changed=initial.copy()
            changed[target]-=6
            require(scene.health()==changed,"cross-actor write")
            scene.verify(1-target)
            scene.change(target,0)
            require(scene.health()==initial and scene.allocations==before,"restore")
            scene.verify(target)
            scene.verify(1-target)
        print("PASS shared TES",initial,"order",first,1-first,"two independent health changes")


if __name__=="__main__":
    from readers import run
    with EXE.open("rb") as f:
        require(file_digest(f,"sha256").hexdigest()==DIGEST,"wrong executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        verify_layout(image)
        rows=run(image)
        verify_pair(image,rows[0:2])
        verify_pair(image,rows[7:9])
