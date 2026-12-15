"""Case 242: original TES form routines on isolated synthetic records, no live process."""
from hashlib import file_digest
from pathlib import Path
import struct
import sys
import pefile

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/".work/komp112/actor242/lib"))
from unicorn import Uc, UC_ARCH_X86, UC_MODE_64, UC_HOOK_CODE
from unicorn.x86_const import (UC_X86_REG_RIP, UC_X86_REG_RSP, UC_X86_REG_RAX,
                               UC_X86_REG_RCX, UC_X86_REG_RDX, UC_X86_REG_R8)

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
EXE = GAME/"OblivionRemastered-Win64-Shipping.exe"
DIGEST = "bb14a12bc70888904c026126efa143b97411f064e04577157a13c12e4110b8a0"
FORMS, VTABLE = 0x8FAB540, 0x861EA18
LOOKUP, INSERT, CLEAN, SET_ID = 0x66114B0, 0x66121E0, 0x6611BB0, 0x6612680
# Synthetic addresses, never game pointers.
A, B, C = 0x11000, 0x12000, 0x13000
BUCKETS, STACK, STOP = 0x14000, 0x1F008, 0x10000
KEY = 0xFF000829


def require(ok, label):
    if not ok:
        raise ValueError(label)


class Trial:
    def __init__(self, image):
        self.vm = vm = Uc(UC_ARCH_X86, UC_MODE_64)
        self.live = set()
        self.next_node = 0x15000
        self.at_insert_return = []
        vm.mem_map(STOP, 0x10000)
        # Game globals are empty except the test map. No data handler,
        # secondary arrays or save system participate in this exercise.
        for page in [FORMS & ~4095, 0x947F000, 0x9480000, VTABLE & ~4095]:
            vm.mem_map(page,4096)
        for page in [0x6611000,0x6612000,0x65FE000,0x660F000,0x6585000,
                     0x657B000,0xD4A000,0x6579000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        # Use the original relative target addresses for the map's virtuals.
        # Only the node pool is simulated, at the entry of alloc and free.
        table = struct.unpack("<7Q",image.get_data(VTABLE,56))
        targets = [x-image.OPTIONAL_HEADER.ImageBase for x in table]
        require(targets[1:] == [0x65FEF70,0x65FE1A0,0x660FC40,0xD4A910,0x6585E20,0x657BF70],
                "unexpected table")
        vm.mem_write(VTABLE,struct.pack("<7Q",*targets))
        vm.mem_write(FORMS,struct.pack("<QI4xQI",VTABLE,7,BUCKETS,0))
        for site in [targets[5], targets[6], 0x66126E6]:
            vm.hook_add(UC_HOOK_CODE,self.observe,begin=site,end=site)

    def number(self, addr):
        return int.from_bytes(self.vm.mem_read(addr,4),"little")

    def form(self, addr, key, temporary=False):
        self.vm.mem_write(addr+12,struct.pack("<II",0x4000 if temporary else 0,key))

    def observe(self, vm, pc, size, data):
        if pc == 0x66126E6:
            # First instruction after SetAt, before the store to the form.
            # Read the actual bucket, independently of the object.
            node = int.from_bytes(vm.mem_read(BUCKETS+(KEY%7)*8,8),"little")
            require(node in self.live and self.number(node+8) == KEY, "missing inserted node")
            obj = int.from_bytes(vm.mem_read(node+16,8),"little")
            self.at_insert_return.append((obj,self.number(obj+16)))
            return
        if pc == 0x6585E20:
            node = self.next_node
            self.next_node += 32
            self.live.add(node)
            vm.reg_write(UC_X86_REG_RAX,node)
        else:
            node = vm.reg_read(UC_X86_REG_RDX)
            self.live.remove(node)
            vm.mem_write(node,b"\x00"*24)
        rsp = vm.reg_read(UC_X86_REG_RSP)
        vm.reg_write(UC_X86_REG_RSP,rsp+8)
        vm.reg_write(UC_X86_REG_RIP,int.from_bytes(vm.mem_read(rsp,8),"little"))

    def call(self, routine, arg, key=0, value=0):
        vm = self.vm
        vm.mem_write(STACK,struct.pack("<Q",STOP))
        for reg, data in [(UC_X86_REG_RSP,STACK),(UC_X86_REG_RCX,arg),
                          (UC_X86_REG_RDX,key),(UC_X86_REG_R8,value)]:
            vm.reg_write(reg,data)
        vm.emu_start(routine,STOP,count=1500)
        require(vm.reg_read(UC_X86_REG_RIP)==STOP and vm.reg_read(UC_X86_REG_RSP)==STACK+8,
                "incomplete emulation")
        require(self.number(FORMS+24)==len(self.live),"node count")
        return vm.reg_read(UC_X86_REG_RAX)

    def lookup(self, key=KEY):
        return self.call(LOOKUP,key)


def check(image):
    case = Trial(image)
    case.form(A,KEY)
    case.call(SET_ID,A,KEY)
    require(not case.lookup() and not case.live,"same ID unexpectedly published")
    case.call(CLEAN,A)
    require(not case.live,"empty cleanup")
    print("same ID: no publication, absent cleanup empty")

    case = Trial(image)
    case.form(A,0)
    case.call(SET_ID,A,KEY)
    require(case.at_insert_return == [(A,0)] and case.lookup()==A and
            case.number(A+16)==KEY,"assignment order")
    case.call(CLEAN,A)
    require(not case.lookup() and not case.live,"owned cleanup")
    print("new ID: bucket already points to A while A.id is zero, own cleanup removes A")

    for collision in [False, True]:
        case = Trial(image)
        case.form(A,KEY)
        case.form(B,KEY)
        case.call(INSERT,FORMS,KEY,A)
        require(case.lookup()==A and case.number(A+16)==KEY,"direct publication")
        case.call(INSERT,FORMS,KEY,B)
        require(case.lookup()==B and len(case.live)==1,"replacement")
        if collision:
            case.form(C,KEY+7)
            case.call(INSERT,FORMS,KEY+7,C)
            require(case.lookup()==B and case.lookup(KEY+7)==C,"collision")
        case.form(A,KEY,temporary=True)
        case.call(CLEAN,A)
        require(case.lookup()==B,"temporary cleanup removed B")
        case.form(A,KEY)
        case.call(CLEAN,A)
        require(not case.lookup() and case.number(B+16)==KEY,"stale removal")
        if collision:
            require(case.lookup(KEY+7)==C,"neighbor lost")
            case.call(CLEAN,C)
        require(not case.live,"leak")
        print("collision",collision,"temporary cleanup leaves B, ordinary stale cleanup removes B")


if __name__ == "__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        check(image)
