"""267. Recover native two-registry transfers with a second constructed life."""
from hashlib import file_digest
from threading import Timer
import subprocess
import pefile
from paired import Pair, members_if_any
from readers import run
from ownership import CLEAN, EXE, DIGEST, INSERT, FORMS, ROOT, require
from numbers import NEXT, HANDLER
from repeat import add
from values import verify_layout


def ask(worker,*args):
    print(*args,file=worker.stdin,flush=True)
    reply=worker.stdout.readline().strip()
    require(reply,"registration process stopped")
    return reply


class Link:
    def __init__(self,worker,world,slot):
        self.worker,self.world,self.i=worker,world,slot
        self.key=world.keys[slot]
        self.actor=world.bodies[slot]
        # Identity belongs to the allocation. Reuse changes the binding
        # independently of the ticket retained by the C++ controller.
        self.owner=(71,slot+1,1,self.key)
        self.bindings={self.actor:self.owner}
        require(ask(worker,"start",*self.owner)=="started","begin")

    def snapshot(self):
        w=self.world
        key=w.number(self.actor+16)
        actual=self.bindings[self.actor]
        if key!=actual[3] or w.pointer(self.actor+0x50)!=w.bases[self.i]:
            return (*actual,"X","?")
        # Bounded two-body oracle only; no scanning algorithm for the live game.
        forms=w.lookup(key)
        count=members_if_any(w).count(self.actor)
        return (*actual, "N" if not forms else "Y" if forms==self.actor else "X",
                "N" if not count else "Y" if count==1 else "X")

    def advance(self,expected,*,cancel=False,settled=True,suppress=False):
        w=self.world
        before=self.snapshot()
        reply=ask(self.worker,"see",*before,int(settled),int(cancel))
        require(reply==expected,(reply,expected,before))
        if not suppress and reply in ("insert","withdraw","add"):
            # No yield after this second read until the single registry write.
            require(self.snapshot()==before and before[:4]==self.owner,"ownership changed")
            w.verify(self.i)
            if reply=="insert":
                w.call(INSERT,FORMS,self.key,self.actor)
            elif reply=="withdraw":
                w.call(CLEAN,self.actor)
            else:
                add(w,self.actor)
        if reply=="registered":
            require(before[-2:]==("Y","Y"),"registration mismatch")
        if reply=="detached":
            require(before[-2:]==("N","N"),"not detached")
        neighbor=1-self.i
        w.verify(neighbor)
        require(w.lookup(w.keys[neighbor])==w.bodies[neighbor] and
                members_if_any(w).count(w.bodies[neighbor])==1,"neighbor")
        require(w.starts==2,"reconstructed actor")


def cases(worker,image,rows):
    for i in (0,1):
        for interrupt in ("before","map","process","cancel","reuse","collision",
                          "duplicate","no-insert","no-add","no-withdraw","cancel-add"):
            w=Pair(image,rows)
            w.transfer(1-i)
            link=Link(worker,w,i)
            if interrupt=="before":
                link.advance("detached",cancel=True)
                link.advance("detached")
                continue
            if interrupt=="no-insert":
                link.advance("insert",suppress=True)
                link.advance("hold",settled=False)
                require(link.snapshot()[-2:]==("N","N"),"interrupted insertion changed state")
            link.advance("insert")
            require(link.snapshot()[-2:]==("Y","N"),"gap")
            if interrupt in ("cancel","reuse","no-withdraw","cancel-add"):
                if interrupt=="cancel-add":
                    link.advance("add",suppress=True)
                link.advance("hold",settled=False,cancel=True)
                if interrupt=="no-withdraw":
                    link.advance("withdraw",suppress=True)
                    link.advance("hold",settled=False)
                    require(link.snapshot()[-2:]==("Y","N"),"interrupted removal changed state")
                link.advance("withdraw")
                link.advance("detached")
                link.advance("detached")
                require(not w.lookup(link.key) and len(w.live)==1,"map cleanup")
                if interrupt=="reuse":
                    # The last reservation is recycled immediately. For
                    # the earlier slot, model later reuse at the same ID.
                    next_key=w.call(NEXT,HANDLER)
                    require((next_key==link.key)==(i==1),"unexpected recycling order")
                    chain=members_if_any(w)
                    link.bindings[link.actor]=(71,42,1,link.key)
                    w.call(INSERT,FORMS,link.key,link.actor)
                    link.advance("hold",cancel=True)
                    require(w.lookup(link.key)==link.actor and members_if_any(w)==chain,
                            "removed a new owner")
                continue
            if interrupt=="collision":
                # A different pointer owns the original form number.
                foreign=0x42000
                w.vm.mem_map(foreign,4096)
                w.form(foreign,link.key)
                w.call(INSERT,FORMS,link.key,foreign)
                link.advance("hold",cancel=True)
                require(w.lookup(link.key)==foreign,"overwrote a foreign mapping")
                continue
            if interrupt=="map":
                link.advance("hold",settled=False)
                chain=members_if_any(w)
                for stale in ((71,i+1,2,link.key),(71,42,1,link.key),(72,i+1,1,link.key)):
                    link.bindings[link.actor]=stale
                    link.advance("hold",cancel=True)
                    require(w.lookup(link.key)==link.actor and members_if_any(w)==chain,
                            "stale cancellation removed an in-flight owner")
                link.bindings[link.actor]=link.owner
            if interrupt=="no-add":
                link.advance("add",suppress=True)
                link.advance("hold",settled=False)
                require(link.snapshot()[-2:]==("Y","N"),"interrupted process add changed state")
            link.advance("add")
            if interrupt=="duplicate":
                add(w,link.actor)
                chain=members_if_any(w)
                require(chain.count(link.actor)==2,"failed to construct duplicate")
                for cancel in (False,True):
                    link.advance("hold",cancel=cancel)
                    require(w.lookup(link.key)==link.actor and members_if_any(w)==chain and
                            len(w.live)==2 and len(w.head)==3,"duplicate changed during refusal")
                continue
            link.advance("registered",cancel=interrupt=="process")
            link.advance("registered")
            require(len(w.live)==2 and len(w.head)==2,"duplicate publication")
            w.verify(i)
    print("PASS 22 registry interruptions and owner conflicts, both orders",rows[0][0])


if __name__=="__main__":
    with EXE.open("rb") as f:
        require(file_digest(f,"sha256").hexdigest()==DIGEST,"image")
    with pefile.PE(str(EXE),fast_load=True) as image:
        verify_layout(image)
        rows=run(image)
        with subprocess.Popen([str(ROOT/".work/komp112/actor265/registry.exe"),"--pipe"],
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
            deadline=Timer(45,proc.kill)
            deadline.start()
            try:
                cases(proc,image,rows[:2])
                cases(proc,image,rows[-2:])
                proc.stdin.close()
                require(proc.wait(timeout=5)==0,"registration exit")
            finally:
                deadline.cancel()
                deadline.join()
                if proc.poll() is None:
                    proc.kill()
