"""245. Does the original inventory walk still request a choice for concrete leaves?"""
from hashlib import file_digest
import pefile
import struct
import subprocess
from level_read import Personal, CREATURE
from ownership import (EXE, DIGEST, ROOT, A, B, C, require, FORMS, INSERT, LOOKUP,
                       UC_HOOK_CODE, UC_X86_REG_RSP, UC_X86_REG_RAX, UC_X86_REG_RCX,
                       UC_X86_REG_RDX, UC_X86_REG_R8, UC_X86_REG_RIP, STACK, STOP)

CHANGES = 0x41000
CONTAINER = B+0x78
INIT, GET_CONTAINER, CAST, SELECT = 0x6641AC0, 0x6580A20, 0x6BFC4D6, 0x68B5ED0
INSPECT = 0x6641C9A
TYPES = {b"CLOT":0x16,b"INGR":0x19,b"MISC":0x1B,b"SLGM":0x26}
EXPECTED = [
    (0x25314,6,[(0x3368F,1,0x19),(15,2,0x1B),(0x5000083C,1,0x19)]),
    (0x25314,9,[(0x3368F,1,0x19),(88972,1,0x26),(0x5000083C,1,0x19)]),
    (0x25314,1,[(0x3368F,1,0x19),(0x5000083C,1,0x19)]),
    (0x6E912,37,[(0x228E2,1,0x1B),(0x50000840,1,0x19)]),
    (0x1E649,19,[(0x2EE72,1,0x19)]),
    (0x25314,9,[(0x3368F,1,0x19),(0x38011,1,0x16),(0x5000083C,1,0x19)])]


class Inventory(Personal):
    def __init__(self, image, items, hero):
        super().__init__(image)
        vm = self.vm
        for page in [0x6641000,0x6580000,0x6BFC000,0x68B5000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        vm.mem_map(CHANGES,0x3000)
        vm.mem_write(CHANGES+8,struct.pack("<Q",A))
        vm.mem_write(B+8,b"\x24")
        vm.mem_write(C+8,b"\x23")
        vm.mem_write(C+16,struct.pack("<I",7))
        vm.mem_write(C+0x5A,struct.pack("<h",hero))
        self.defer = False
        self.call(INSERT,FORMS,7,C)
        self.defer = True
        require(self.lookup(7)==C and self.visible==[(7,C,7)],"hero registration")
        # The following observation window starts after the hero fixture exists.
        self.visible.clear()
        self.first_map.clear()
        self.reads = 0
        self.inspections = []
        self.casts = []
        self.selected = []
        for n,(fid,count,kind) in enumerate(items):
            entry = CHANGES+0x100+n*0x100
            form = entry+0x20
            node = CONTAINER+0x10 if n==0 else entry-0x20
            following = entry+0xE0 if n+1<len(items) else 0
            vm.mem_write(node,struct.pack("<QQ",entry,following))
            vm.mem_write(entry,struct.pack("<i4xQ",count,form))
            vm.mem_write(form+8,struct.pack("<B7xI",kind,fid))
        for site in [CAST,INSPECT,LOOKUP,SELECT]:
            vm.hook_add(UC_HOOK_CODE,self.event,begin=site,end=site)

    def event(self, vm, pc, size, data):
        from unicorn.x86_const import UC_X86_REG_RBP, UC_X86_REG_R13
        arg = vm.reg_read(UC_X86_REG_RCX)
        if pc == LOOKUP:
            self.reads += int(arg==7)
        elif pc == INSPECT:
            form = vm.reg_read(UC_X86_REG_RBP)
            entry = vm.reg_read(UC_X86_REG_R13)
            self.inspections.append((self.number(form+16),self.number(entry),self.number(form+8)&255))
        elif pc == CAST:
            # The only simulated RTTI answers: form 7 to TESNPC, and the
            # actor's embedded TESContainer back to its owning TESActorBase.
            rsp = vm.reg_read(UC_X86_REG_RSP)
            ret = self.pointer(rsp)
            require((ret,arg) in [(0x6641B1E,C),(0x6641C47,CONTAINER)],"cast source")
            self.casts.append(arg)
            vm.reg_write(UC_X86_REG_RAX,C if arg==C else B)
            vm.reg_write(UC_X86_REG_RSP,rsp+8)
            vm.reg_write(UC_X86_REG_RIP,ret)
        else:
            require(self.pointer(vm.reg_read(UC_X86_REG_RSP))==0x6641D3F,"unexpected selection")
            self.selected.append((self.number(arg-0x48+16),vm.reg_read(UC_X86_REG_RDX),
                                  vm.reg_read(UC_X86_REG_R8)))
            vm.emu_stop()

    def contents(self, expected):
        require(self.call(GET_CONTAINER,A)==CONTAINER,"container")
        node = CONTAINER+0x10
        for item in expected:
            require(node,"missing item")
            entry = self.pointer(node)
            form = self.pointer(entry+8)
            require((self.number(form+16),self.number(entry),self.number(form+8)&255)==item,
                    "changed inventory")
            node = self.pointer(node+8)
        require(not node,"extra items")

    def walk(self, expected, hero, level, control):
        self.inspections.clear()
        self.casts.clear()
        self.reads=0
        vm = self.vm
        vm.reg_write(UC_X86_REG_RSP,STACK)
        vm.mem_write(STACK,struct.pack("<Q",STOP))
        vm.reg_write(UC_X86_REG_RCX,CHANGES)
        vm.emu_start(INIT,STOP,count=3500)
        require(self.reads==1 and self.casts==[C,CONTAINER],"level sources")
        require(self.inspections==expected,"order/count")
        if control:
            require(self.selected==[(0x3FAEE,min(hero,level),1)] and
                    vm.reg_read(UC_X86_REG_RIP)==SELECT,"lost selection")
        else:
            require(not self.selected and vm.reg_read(UC_X86_REG_RIP)==STOP and
                    vm.reg_read(UC_X86_REG_RSP)==STACK+8,"incomplete walk")


def run(image):
    path = ROOT/".work/komp112/actor241/levels.exe"
    out = subprocess.run([str(path),"inventory"],capture_output=True,check=True,text=True)
    records = out.stdout.splitlines()
    require(len(records)==len(EXPECTED),"fixtures")
    for record,expected in zip(records,EXPECTED):
        species,flags,level,*values = map(int,record.split())
        leaves = [(fid,count,TYPES[tag.to_bytes(4,"little")]) for fid,count,tag in
                  zip(*[iter(values)]*3,strict=True)]
        require((species,level,leaves)==expected,"personal inventory")
        for hero in (1,level,300):
            for control in (False,True):
                items = list(leaves)
                if control:
                    items[1:2]=[(0x3FAEE,1,0x2B)]
                trial = Inventory(image,items,hero)
                require(trial.construct(CREATURE,species,flags,level),"construction")
                trial.contents(items)
                trial.handoff(CREATURE,species,level)
                trial.contents(items)
                before = bytes(trial.vm.mem_read(CHANGES,0x3000))+bytes(trial.vm.mem_read(B,0x100))
                if control:
                    trial.walk(items[:2],hero,level,True)
                else:
                    for _ in range(2):
                        trial.walk(items,hero,level,False)
                        require(before==bytes(trial.vm.mem_read(CHANGES,0x3000))+
                                bytes(trial.vm.mem_read(B,0x100)),"inventory mutated")
    print("36 complete concrete inventory walks, 0 selections, 36 reads of form 7")
    print("18 controls reached selection with the lesser level, including equal levels")


if __name__ == "__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        run(image)
