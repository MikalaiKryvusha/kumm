"""The cases of run.py against a camera of numbers, without the game: fake.py . Three sound ways pass, a camera that hears nothing, one that pulls, one that turns under a menu and
a dead button, one that turns under the shortcut wheel are found. A check of the stand itself, no run in the game. On its first day it found a fault of the scenario itself, twelve notches where thirteen are needed."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run
class Fake(run.Camera):
    """The cases against a camera of numbers, without the game: message works / only by hand / nothing works, and a start in the first person."""
    def __init__(self, message, hand, first, bug=""):
        self.failed, self.by_hand, self.bug = [], False, bug
        self.message, self.hand, self.pov, self.arm, self.state, self.menu = message, hand, 0 if first else 2, 310.0, "Standing", False
        self.out=[]
        self.blocked=[]
        self.events = 0
    def say(self,*a): self.out.append(" ".join(map(str,a)))
    def ready(self): pass
    def no_idle_camera(self): pass
    def log(self): return ["[KrinikCameraDistance] build 2, distance 310","x worst 0 ms"]
    def still(self,*a): pass
    def geometry(self, name): return [self.arm, self.arm, 0, 0, 0, 0, 0]
    def turn(self,d):
        if d<0:
            if self.pov==0: self.pov=2
            else: self.arm=min(1000,self.arm*1.15)
        elif self.pov!=0:
            if self.arm<=100: self.pov=0
            else: self.arm=max(100,self.arm/1.15)
    def middle_of_window(self): return 0
    def post(self,m,w,l):
        if m==run.KEY_DOWN and w==run.ESCAPE: self.menu=False
        if m==run.KEY_DOWN and w in (run.CTRL,run.F):
            self.state="Standing" if self.state!="Standing" else "Other"
            if self.bug=="pull": self.arm=310 if self.state=="Other" else 471.47
        if m==run.WHEEL and self.message and (not self.menu or self.bug=="menu"):
            d=(w>>16)&0xFFFF; self.turn(d-0x10000 if d>0x7FFF else d)
        if m == run.MIDDLE_UP and self.message and self.bug != "no_message":
            self.toggle()

    def toggle(self):
        self.events += 1
        if self.bug != "dead":
            self.pov = 0 if self.pov else 1

    def action(self,n,v):
        if self.hand:
            if "Wheel" in n:
                self.turn(v)
            else:
                self.toggle()
    def lua(self,b,arg="",label=None):
        if b==run.INVENTORY: self.menu=True; return "OK"
        return "true" if self.menu else "false"
    def button_events(self):
        return (self.events, self.events)
    def quick(self, held): self.menu = held and self.bug != "quick"
    def see(self): return self.pov,self.arm,self.state
    def states(self): return {"Standing":(self.arm,self.arm), "Other":(self.arm,self.arm), "Unused":(0,0)}
run.time.sleep=lambda s:None
class S:
    @staticmethod
    def exists(): return True
    @staticmethod
    def read_text(): return "%.0f"%(1000/1.15**8)
run.STORED=S
for m,h,f,b in ((1,1,0,""),(1,1,1,""),(0,1,0,""),(0,1,1,""),(0,0,0,""),(1,1,0,"pull"),(1,1,0,"menu"),(1,1,0,"dead"),(1,1,0,"quick")):
    c=Fake(m,h,f,b); c.cases(); print("message",m,"by hand",h,"first person",f,b or "sound","-> failed",c.failed)
# A missing window message is distinct from a broken handler. Only the
# former permits probing the mapped game action instead.
missed = Fake(1, 1, 0, "no_message")
missed.cases()
assert not missed.failed and missed.events == 4 and any("BLOCKED K5" in line for line in missed.out)
assert not missed.by_hand
dead = Fake(1, 1, 0, "dead")
dead.cases()
assert dead.failed and not any("BLOCKED K5" in line for line in dead.out)
assert missed.result().startswith("PARTIAL: K5") and dead.result().startswith("FAILED:")
