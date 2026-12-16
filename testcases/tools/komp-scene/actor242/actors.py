"""Case 243: synthetic memory only. Compare the stock calls with split registration."""
from hashlib import file_digest
import struct
import pefile
from numbers import Numbers, CURSOR
from ownership import (EXE, DIGEST, A, B, KEY, require, FORMS, INSERT, UC_HOOK_CODE,
                       UC_X86_REG_RSP, UC_X86_REG_RAX, UC_X86_REG_RCX, UC_X86_REG_RDX,
                       UC_X86_REG_R8, UC_X86_REG_RIP)
from unicorn import UC_HOOK_MEM_WRITE, UC_HOOK_MEM_INVALID

PROCESS = 0x27000
LOW = PROCESS+0x30
ALLOC, ZERO = 0x4702CB0, 0x4597B10
CREATURE, CHARACTER = 0x666C670, 0x6807990
OVERLOAD = {CREATURE:0x666C6D0, CHARACTER:0x6807A00}
KIND = {CREATURE:0x33, CHARACTER:0x32}


class Actors(Numbers):
    # Active constructor input in the isolated VM. The default tests use one slot.
    actor, template, form_key = A, B, KEY

    def __init__(self, image, defer):
        super().__init__(image)
        self.defer = defer
        self.deferred = []
        self.head = []
        self.first_clear = []
        self.first_map = []
        self.heap = 0x30000
        vm = self.vm
        vm.mem_map(PROCESS,0x1000)
        vm.mem_map(self.heap,0x10000)
        for page in [0x666C000,0x6807000,0x659D000,0x659E000,0x65E5000,0x6578000,
                     0x6614000,0x6615000,0x67DD000,0x6650000,0x673C000,0x6883000,
                     0x4720000,0x680E000,0x6953000,0x5D1E000,0x674B000,0x673F000,
                     0x65E6000,0xDF7000,0x1172000,0x4702000,0x4597000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        # Read-only virtual calls on a newly allocated low process.
        vtable = 0x864A570
        vm.mem_map(vtable & ~4095,4096)
        for offset in (0x10,0x50):
            target, = struct.unpack("<Q",image.get_data(vtable+offset,8))
            vm.mem_write(vtable+offset,struct.pack("<Q",target-image.OPTIONAL_HEADER.ImageBase))
        for page in (0x9483000,0x941F000,0x8FAF000):
            vm.mem_map(page,4096)
        vm.mem_write(0x8FAFCB0,struct.pack("<Q",PROCESS))
        vm.mem_write(LOW+16,struct.pack("<Q",LOW))
        vm.mem_write(A+0x50,struct.pack("<Q",B))
        for func in (ALLOC, ZERO, INSERT):
            vm.hook_add(UC_HOOK_CODE,self.external,begin=func,end=func)
        vm.hook_add(UC_HOOK_MEM_WRITE,self.write,begin=LOW,end=LOW+7)
        vm.hook_add(UC_HOOK_MEM_INVALID,self.invalid)

    def pointer(self, address):
        return int.from_bytes(self.vm.mem_read(address,8),"little")

    def snapshot(self):
        return self.number(self.actor+16), self.number(self.actor+8) & 255, self.pointer(self.actor+0x50)

    def invalid(self, vm, access, addr, size, value, data):
        print("unmapped",hex(addr),"at",hex(vm.reg_read(UC_X86_REG_RIP)))
        return False

    def publish(self, vm, access, addr, size, node, data):
        super().publish(vm,access,addr,size,node,data)
        self.first_map.append(self.snapshot())

    def write(self, vm, access, addr, size, value, data):
        self.head.append((value,self.snapshot()))

    def external(self, vm, pc, size, data):
        rsp = vm.reg_read(UC_X86_REG_RSP)
        caller = self.pointer(rsp)
        arg, second, third = (vm.reg_read(reg) for reg in
                              (UC_X86_REG_RCX,UC_X86_REG_RDX,UC_X86_REG_R8))
        if pc == ALLOC:
            require(0 < arg <= 4096 and self.heap+arg < 0x40000,"allocation")
            vm.reg_write(UC_X86_REG_RAX,self.heap)
            self.heap += (arg+15) & ~15
        elif pc == ZERO:
            require(second==0 and self.actor <= arg < self.actor+0x338 and 0 < third <= self.actor+0x338-arg,"clear")
            if arg==self.actor+0x50:
                self.first_clear.append((caller,third,self.pointer(arg)))
            vm.mem_write(arg,bytes(third))
            vm.reg_write(UC_X86_REG_RAX,arg)
        else:
            if not self.defer:
                return
            require(not self.deferred and (caller,arg,second,third)==(0x6610262,FORMS,self.form_key,self.actor),
                    "unrelated insertion")
            self.deferred.append((second,third))
        vm.reg_write(UC_X86_REG_RSP,rsp+8)
        vm.reg_write(UC_X86_REG_RIP,caller)


def experiment(image):
    for ctor, kind in KIND.items():
        for add in (None,True,False):
            for defer in (False,True):
                trial = Actors(image,defer)
                entry = ctor if add is None else OVERLOAD[ctor]
                require(trial.call(entry,A,int(bool(add)))==A,"return pointer")
                require(trial.first_clear==[(0x65783FA,32,B)],"reference initialization")
                require(trial.snapshot()==(KEY,kind,0) and trial.number(CURSOR)==KEY+1,"final state")
                require(trial.deferred==([(KEY,A)] if defer else []),"deferred count")
                require(trial.lookup()==(0 if defer else A),"form lookup")
                require(trial.visible==([] if defer else [(KEY,A,KEY)]),"form registration")
                require(trial.first_map==([] if defer else [(KEY,0,B)]),"first map state")
                listed = add is not False
                require(trial.pointer(LOW)==(A if listed else 0),"process head")
                require(trial.head==([(A,(KEY,0x31,0))] if listed else []),"first process state")
                print(hex(kind), "add",add,"defer",defer,"map",bool(trial.lookup()),
                      "process",listed,"final base",trial.pointer(A+0x50))


if __name__ == "__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        experiment(image)
