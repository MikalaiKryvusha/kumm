"""247. A bounded two-member oracle, never a runtime list traversal."""
from hashlib import file_digest
import struct
import pefile
from ownership import EXE, DIGEST, require, A, B, C, KEY, FORMS, INSERT, STACK
from level_read import Personal, CREATURE, CHARACTER, PROCESS, LOW, ADD_PROCESS, UC_X86_REG_R9

NEIGHBOR = KEY+7
PROCESS_C = C+0x500
TOKEN = (50,1,1)  # synthetic campaign, life, attempt


def members(trial):
    result = []
    node = LOW
    while node:
        require(len(result)<3,"unexpected chain or cycle")
        result.append(trial.pointer(node))
        if not trial.pointer(node+8):
            require(node==trial.pointer(LOW+16),"tail")
        node = trial.pointer(node+8)
    return result


def add(trial, actor):
    trial.vm.reg_write(UC_X86_REG_R9,0)
    trial.vm.mem_write(STACK+0x28,bytes(16))
    trial.call(ADD_PROCESS,PROCESS,actor,3)


class Attempt:
    def __init__(self, image, ctor, level):
        t = self.trial = Personal(image)
        self.token = TOKEN
        self.species = 0x25314 if ctor==CREATURE else 42
        self.level = level
        # The synthetic neighbor has a separate native low process and a
        # different form number in the same seven-bucket test map.
        require(t.call(0x680E3E0,PROCESS_C)==PROCESS_C,"neighbor process")
        t.form(C,NEIGHBOR)
        t.vm.mem_write(C+0x138,struct.pack("<Q",PROCESS_C))
        t.defer=False
        t.call(INSERT,FORMS,NEIGHBOR,C)
        add(t,C)
        require(t.lookup(NEIGHBOR)==C and members(t)==[C],"neighbor")
        # Observe only the subsequent construction, keep both registries.
        t.head.clear()
        t.first_map.clear()
        t.visible.clear()
        t.defer=True
        require(t.construct(ctor,self.species,0,level),"construction")
        require(not t.first_map and not t.head and not t.lookup() and
                t.lookup(NEIGHBOR)==C and members(t)==[C],"early membership")
        t.defer=False
        self.before=t.heap

    def reconcile(self, token, stop=None):
        t=self.trial
        if token!=self.token or t.number(A+16)!=KEY or t.pointer(A+0x50)!=B:
            return "conflict"
        t.read(A,self.species,self.level)
        owner, chain = t.lookup(),members(t)
        if t.lookup(NEIGHBOR)!=C or owner not in (0,A) or chain not in ([C],[A,C]):
            return "conflict"
        if not owner:
            if chain!=[C]:
                return "conflict"
            if stop=="before":
                return "unknown"
            t.call(INSERT,FORMS,KEY,A)
            t.read(t.lookup(),self.species,self.level)
            if stop=="map":
                return "unknown"
        if chain==[C]:
            add(t,A)
            if stop=="process":
                return "unknown"
        require(t.lookup()==A and t.lookup(NEIGHBOR)==C and members(t)==[A,C],"final identities")
        t.read(t.pointer(LOW),self.species,self.level)
        return "confirmed"


def cases(image):
    for ctor in [CREATURE, CHARACTER]:
        for level in [1,372]:
            for stop in ["before","map","process"]:
                a = Attempt(image,ctor,level)
                t = a.trial
                require(a.reconcile(TOKEN,stop)=="unknown","lost response")
                expected = ([C] if stop!="process" else [A,C], 0 if stop=="before" else A)
                require((members(t),t.lookup())==expected,"unexpected partial state")
                for bad in [(51,1,1),(50,2,1),(50,1,2)]:
                    require(a.reconcile(bad)=="conflict" and (members(t),t.lookup())==expected,
                            "unrelated request")
                require(a.reconcile(TOKEN)=="confirmed" and a.reconcile(TOKEN)=="confirmed","retry")
                require(t.starts==1 and t.visible==[(KEY,A,KEY)] and len(t.head)==1 and
                        t.heap-a.before==16 and len(t.live)==2,"duplicate or allocation")
    print("12 interrupted calls, 36 mismatched tokens, one new process node per completion")
    a=Attempt(image,CREATURE,9)
    t=a.trial
    t.call(INSERT,FORMS,KEY,0x13800)
    require(a.reconcile(TOKEN)=="conflict" and t.lookup()==0x13800 and
            members(t)==[C] and t.lookup(NEIGHBOR)==C,"foreign owner")
    a=Attempt(image,CREATURE,9)
    t=a.trial
    require(a.reconcile(TOKEN)=="confirmed","first insertion")
    add(t,A)
    require(members(t)==[A,A,C] and t.heap-a.before==32,"unguarded duplicate")
    require(a.reconcile(TOKEN)=="conflict" and members(t)==[A,A,C],"masked duplicate")
    print("foreign entry preserved, unguarded duplicate [A,A,C] detected")
    print("map-only state after interruption still blocks integration")


if __name__=="__main__":
    with EXE.open("rb") as stream:
        require(file_digest(stream,"sha256").hexdigest()==DIGEST,"unrecognized executable")
    with pefile.PE(str(EXE),fast_load=True) as image:
        cases(image)
