"""Exercise TESForm, the native number cursor and lookup on isolated test state."""
import struct
from hashlib import file_digest
import pefile
from ownership import Trial, EXE, DIGEST, require, A, B, C, KEY, CLEAN, VTABLE, FORMS, BUCKETS, INSERT, UC_X86_REG_RIP
from unicorn import UC_HOOK_MEM_WRITE
from unicorn.x86_const import UC_X86_REG_GS_BASE

HANDLER, SAVE, SAVED_FORMS, SAVED_BUCKETS = 0x20000, 0x22000, 0x22100, 0x22200
THREAD, SLOTS, TLS = 0x23000, 0x23100, 0x24000
NEXT, FORM = 0x662C0B0, 0x6610070
CURSOR = HANDLER+0x1020


class Numbers(Trial):
    def __init__(self, image, first=KEY):
        super().__init__(image)
        vm = self.vm
        for page in [0x6610000,0x662C000,0x662D000,0x670C000,0x670E000]:
            vm.mem_map(page,4096)
            vm.mem_write(page,image.get_data(page,4096))
        vm.mem_map(HANDLER,0x6000)
        vm.mem_map(0x9482000,4096)
        vm.mem_map(0x94E3000,4096)
        vm.mem_write(0x947FD49,b"\1")  # startup checks complete
        vm.mem_write(0x9480018,struct.pack("<Q",HANDLER))
        vm.mem_write(CURSOR,struct.pack("<I",first))
        vm.mem_write(0x9482E80,struct.pack("<Q",SAVE))
        vm.mem_write(SAVE,struct.pack("<Q",SAVED_FORMS))
        vm.mem_write(SAVED_FORMS,struct.pack("<QI4xQI",VTABLE,7,SAVED_BUCKETS,0))
        vm.reg_write(UC_X86_REG_GS_BASE,THREAD)
        vm.mem_write(THREAD+0x58,struct.pack("<Q",SLOTS))
        vm.mem_write(SLOTS,struct.pack("<Q",TLS))
        vm.mem_write(TLS+0x1474,b"\1")  # initialized thread
        self.visible = []
        vm.hook_add(UC_HOOK_MEM_WRITE,self.publish,begin=BUCKETS,end=BUCKETS+55)

    def publish(self, vm, access, addr, size, node, data):
        # A removal can also replace the head with a non-null neighbor.
        if vm.reg_read(UC_X86_REG_RIP) != 0x6612269:
            return
        key = self.number(node+8)
        obj = int.from_bytes(vm.mem_read(node+16,8),"little")
        require(addr == BUCKETS+(key%7)*8 and size == 8,"wrong bucket")
        self.visible.append((key,obj,self.number(obj+16)))

    def reserve_in_save(self, key):
        # Only the read side of the secondary lookup is under test.
        node = 0x22300
        self.vm.mem_write(SAVED_BUCKETS+8*(key%7),struct.pack("<Q",node))
        self.vm.mem_write(node,struct.pack("<QI4xQ",0,key,C))
        self.vm.mem_write(SAVED_FORMS+24,struct.pack("<I",1))


def cases(image):
    case = Numbers(image)
    require(case.call(FORM,A)==A and case.lookup()==A,"ordinary form")
    require(case.visible==[(KEY,A,KEY)] and case.number(CURSOR)==KEY+1,"first visibility")
    case.call(CLEAN,A)
    require(not case.lookup() and case.number(CURSOR)==KEY,"last number reclaimed")
    case.call(FORM,B)
    require(case.lookup()==B and case.visible[-1]==(KEY,B,KEY),"number reused")
    # Deliberately model stale cleanup, not a second destruction in the game.
    case.call(CLEAN,A)
    require(not case.lookup() and case.number(CURSOR)==KEY,"stale cleanup")
    print("base form: A removed, B reused the same ID, late cleanup of A removes B")

    case = Numbers(image)
    first, second = case.call(NEXT,HANDLER),case.call(NEXT,HANDLER)
    require((first,second)==(KEY,KEY+1) and not case.visible and
            not case.lookup(first) and not case.lookup(second),"unpublished allocation")
    case.form(A,first)
    case.form(B,second)
    case.call(CLEAN,A)
    require(case.number(CURSOR)==KEY+2,"older cleanup changed cursor")
    case.call(CLEAN,B)
    require(case.number(CURSOR)==second and case.call(NEXT,HANDLER)==second,"latest ID")
    print("two outstanding numbers: older cleanup kept cursor, latest reclaimed")

    case = Numbers(image)
    case.form(A,KEY)
    case.call(INSERT,FORMS,KEY,A)
    case.reserve_in_save(KEY+1)
    require(case.call(NEXT,HANDLER)==KEY+2 and case.lookup()==A,"occupied or saved")
    require(case.number(CURSOR)==KEY+3,"next after exclusions")
    case = Numbers(image,0xFFFFFFFF)
    require(case.call(NEXT,HANDLER)==0xFFFFFFFF and case.number(CURSOR)==0xFF000800,"wrap")
    require(case.call(NEXT,HANDLER)==0xFF000800,"first dynamic number")
    print("allocator: skipped occupied and save-reserved numbers, wrapped to FF000800")

    case = Numbers(image)
    for obj, key in [(C,KEY+7),(A,KEY)]:
        case.form(obj,key)
        case.call(INSERT,FORMS,key,obj)
    case.call(CLEAN,A)
    require(case.lookup(KEY+7)==C and not case.lookup() and
            case.visible==[(KEY+7,C,KEY+7),(KEY,A,KEY)],"deletion counted as insertion")
    print("collision: removing the head did not count the neighbor twice")


if __name__ == "__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        cases(image)
