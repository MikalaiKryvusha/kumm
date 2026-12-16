"""244. Exercise native level reads on a synthetic base during isolated construction."""
from hashlib import file_digest
import struct
import subprocess
import pefile
from actors import Actors, LOW, PROCESS, CREATURE, CHARACTER, OVERLOAD, KIND
from ownership import (EXE, DIGEST, ROOT, A, B, KEY, require, FORMS, INSERT, STACK, STOP,
                       UC_HOOK_CODE, UC_X86_REG_RSP, UC_X86_REG_RAX, UC_X86_REG_RCX,
                       UC_X86_REG_RDX, UC_X86_REG_RIP)
from unicorn.x86_const import UC_X86_REG_R9

SET_BASE, GET_LEVEL, ADD_PROCESS = 0x5EE47B0, 0x65B1630, 0x673FD50
AFTER_CLEAR = 0x65783FA
LEVELS = [1,15,19,255,256,372,32767]
BASES = [0x25314,0x1E649,0x6E912,0x1E5F6]


class Personal(Actors):
    verified_species = frozenset(BASES)

    def __init__(self, image):
        super().__init__(image,True)
        self.vm.mem_write(A+0x50,bytes(8))  # no sentinel in this trial
        for page in [0x5EE4000,0x65B1000,0x1297000,0xD81000,0x683E000]:
            self.vm.mem_map(page,4096)
            self.vm.mem_write(page,image.get_data(page,4096))
        for table in (0x8624380,0x8649520):
            self.vm.mem_map(table & ~4095,4096)
            for offset in (0x310,0x350):
                ptr, = struct.unpack("<Q",image.get_data(table+offset,8))
                self.vm.mem_write(table+offset,struct.pack("<Q",ptr-image.OPTIONAL_HEADER.ImageBase))
        self.starts = 0

    def construct(self, ctor, species, flags, level):
        admitted = (ctor == CREATURE and species in self.verified_species) or (ctor == CHARACTER and species == 42)
        if not admitted or not (1 <= level <= 32767 and not flags & 128):
            return False
        # The isolated base has only the identity and level fields. No shared base.
        vm = self.vm
        vm.mem_write(self.template+16,struct.pack("<I",species))
        vm.mem_write(self.template+0x50,struct.pack("<I",flags))
        vm.mem_write(self.template+0x5A,struct.pack("<h",level))
        self.starts += 1
        previous_nodes = self.live.copy()
        require(not self.lookup(self.form_key),"occupied ID")
        vm.mem_write(STACK,struct.pack("<Q",STOP))
        vm.reg_write(UC_X86_REG_RSP,STACK)
        vm.reg_write(UC_X86_REG_RCX,self.actor)
        vm.reg_write(UC_X86_REG_RDX,0)
        vm.emu_start(OVERLOAD[ctor],AFTER_CLEAR,count=1500)
        require(vm.reg_read(UC_X86_REG_RIP)==AFTER_CLEAR and
                self.first_clear==[(AFTER_CLEAR,32,0)] and self.snapshot()==(self.form_key,0x31,0)
                and self.deferred==[(self.form_key,self.actor)] and previous_nodes==self.live and not self.head,"before assignment")
        # Save the suspended constructor and use a disjoint test stack to run
        # the engine setter. The guest continues with its original registers.
        registers = vm.context_save()
        scratch = 0x1A008
        vm.mem_write(scratch,struct.pack("<Q",STOP))
        vm.reg_write(UC_X86_REG_RSP,scratch)
        vm.reg_write(UC_X86_REG_RCX,self.actor)
        vm.reg_write(UC_X86_REG_RDX,self.template)
        vm.emu_start(SET_BASE,STOP,count=10)
        require(vm.reg_read(UC_X86_REG_RIP)==STOP and self.pointer(self.actor+0x50)==self.template,"setter")
        vm.context_restore(registers)
        self.finish_reference()
        require(vm.reg_read(UC_X86_REG_RIP)==STOP and vm.reg_read(UC_X86_REG_RSP)==STACK+8 and
                vm.reg_read(UC_X86_REG_RAX)==self.actor and self.snapshot()==(self.form_key,KIND[ctor],self.template),"return")
        return True

    def finish_reference(self):
        self.vm.emu_start(AFTER_CLEAR,STOP,count=1500)

    def read(self, obj, species, level):
        require(obj==self.actor and self.pointer(obj+0x50)==self.template and
                self.number(self.template+16)==species,"wrong base")
        require(self.call(GET_LEVEL,obj)==level,"native level")

    def handoff(self, ctor, species, level, *, interrupt=False):
        require(not self.first_map and not self.head and not self.lookup() and
                not self.pointer(LOW),"early publication")
        self.read(A,species,level)
        self.defer = False
        self.call(INSERT,FORMS,KEY,A)
        expected = (KEY,KIND[ctor],B)
        require(self.first_map==[expected] and self.visible==[(KEY,A,KEY)],"first map")
        self.read(self.lookup(),species,level)
        # Deliberately observe the gap. A failure here leaves only one registry.
        require(not self.pointer(LOW) and not self.head,"partial state")
        if interrupt:
            raise InterruptedError("process registration refused")
        self.vm.reg_write(UC_X86_REG_R9,0)
        self.vm.mem_write(STACK+0x28,bytes(16))
        self.call(ADD_PROCESS,PROCESS,A,3)
        require(self.head==[(A,expected)],"first list head")
        self.read(self.pointer(LOW),species,level)
        self.read(self.lookup(),species,level)


def test(image):
    control = Personal(image)
    for args in [(0,0,9),(0xDEADBEEF,0,9),(42,0,9),(BASES[0],128,9),
                 (BASES[0],0,0),(BASES[0],0,32768)]:
        require(not control.construct(CREATURE,*args) and not control.starts,"invalid preparation")
    path = ROOT/".work/komp112/actor241/levels.exe"
    result = subprocess.run([str(path)],check=True,capture_output=True,text=True)
    records = [tuple(map(int,row.split())) for row in result.stdout.splitlines()]
    require(len(records)==28,"missing profiles")
    for n,(uid,species,flags,level) in enumerate(records):
        require((uid,species,level)==(n+1,BASES[n//7],LEVELS[n%7]),"fixture")
        trial = Personal(image)
        require(trial.construct(CREATURE,species,flags,level),"refused")
        trial.handoff(CREATURE,species,level)
    for level in LEVELS:
        trial = Personal(image)
        require(trial.construct(CHARACTER,42,0,level),"synthetic character")
        trial.handoff(CHARACTER,42,level)
    for ctor, species in [(CREATURE,BASES[0]),(CHARACTER,42)]:
        trial = Personal(image)
        require(trial.construct(ctor,species,0,15),"interruption setup")
        try:
            trial.handoff(ctor,species,15,interrupt=True)
        except InterruptedError:
            trial.read(trial.lookup(),species,15)
            require(not trial.head and not trial.pointer(LOW),"unexpected process member")
        else:
            raise ValueError("missed interrupted handoff")
    print("28 creature inputs and 7 synthetic characters, 6 refusals before construction")
    print("2 deliberately interrupted transfers left a map entry with no process member")
    print("Native level retained. Map-only intermediate state in all 35 transfers.")


if __name__ == "__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        test(image)
