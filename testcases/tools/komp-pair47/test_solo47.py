"""Use the recorded command protocol, pinned engine bytes, real guild reader and virtual time."""
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
import subprocess

sys.path.insert(0,str(Path(__file__).resolve().parent))
import solo47 as s
import test_quest47 as fixtures
from test_quest47 import order, a
import compare325 as guild


class Clock:
    def __init__(self):
        self.now = 0

    def monotonic(self):
        return self.now

    def sleep(self,delay):
        self.now += delay


class Desk:
    def __init__(self,forms,fault):
        self.n = 1
        self.commands = []
        self.f = forms
        self.fault = fault
        self.flags = 0
        self.clock = Clock()
        self.desk = self

    def call(self,op,args):
        s.need(op=="send" and args[0]=="kcscmd","non-console action")
        self.n += 1
        command = args[1]
        self.commands.append(command)
        if command==s.ADD:
            if self.fault=="missing":
                return None
            if self.fault!="lost":
                self.f.items[self.f.loc["player"]] = [(0x8032,1)]
            if self.fault=="early":
                self.flags = 1
        if command==s.START and self.fault!="inactive":
            self.flags = 3 if self.fault=="completed" else 1
        return a.obj("coord33/runs/d20ru47a/op002.out")[3:]

    def lua(self,body,arg=""):
        self.n += 1
        if body=="state":
            return "ready"
        s.need(body==s.ARRIVAL,"unexpected Lua action")
        op,key = arg.split()
        if op=="arm":
            return "armed "+key
        if self.fault=="wrong":
            return "settled "+"0"*32
        if self.fault=="no_fade":
            return "pending "+key
        if self.clock.now==45:
            return "remaining "+key+" 6"
        return "settled "+key


class Solo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixtures.Quest.setUpClass()

    def attempt(self,case,fault=None):
        f = fixtures.Quest().model(case)
        f.stage=0
        f.items[f.loc["player"]]=[]
        d = self.last = Desk(f,fault)
        original = f.read
        f.read = lambda addr,n:bytes([d.flags]) if addr==f.quest+0x78 else original(addr,n)
        if fault=="dirty":
            d.flags=1
        if fault=="wrong_cell":
            f.loc["cell"]=1
        if fault=="recipient":
            f.items[f.recipient]=[(0x8032,1)]
        return s.prepare(d,f,case,order,lambda:None,lambda f:f.loc,guild,"state",clock=d.clock)

    def test_setup_only(self):
        for case,destination in (("B0","ICWaterfrontMyvrynaAranoHouse"),("B3","IWMaroseHouse")):
            result = self.attempt(case)
            self.assertEqual(self.last.commands,["coc "+destination,"player.additem 00008032 1",
                                                 "StartQuest 00034EA2"])
            self.assertEqual([x["eval"]["running"] for x in result["observations"]],[False,False,True])
            self.assertEqual(result["observations"][0]["seconds"],51)
            self.assertFalse(result["activation_allowed"])

    def test_no_retry_or_input_on_uncertainty(self):
        for bad,submitted in (("dirty",0),("wrong_cell",1),("no_fade",1),("wrong",1),("recipient",1),
                              ("missing",2),("lost",2),("early",2),("inactive",3),("completed",3)):
            with self.subTest(bad=bad):
                with self.assertRaises((ValueError,TimeoutError)):
                    self.attempt("B3",bad)
                self.assertEqual(len(self.last.commands),submitted)
                self.assertEqual(len(set(self.last.commands)),submitted)
        self.attempt("B3")

    def test_no_second_client(self):
        birth=134431090719812906
        started=(birth/10**7-11644473600).hex()
        images=SimpleNamespace(scan=lambda:{(25984,birth)})
        self.assertEqual(s.one_instance(images,25984,started),(25984,birth))
        for bad in (set(),{(25984,birth),(55,birth-1)},{(25984,birth+10000)},{(3,birth)}):
            with self.assertRaises(ValueError):
                s.one_instance(SimpleNamespace(scan=lambda:bad),25984,started)

    def test_actual_lua_arrival_hook(self):
        stub = """
local now=100
os.time=function()return now end
function valid(o)return o~=nil end
function StaticFindObject(name)return name end
function RegisterHook(name,fn) callback=fn return 2,3 end
function UnregisterHook(name,i,j) assert(i==2 and j==3) removed=true end
local function read(arg)
"""
        checks = """
end
local key=string.rep("b",32)
assert(read("arm "..key)=="armed "..key)
KompLastTravel=100
assert(read("read "..key)=="pending "..key)
now=120 callback()
now=145
assert(read("read "..key)=="remaining "..key.." 6")
now=151
assert(read("read "..key)=="settled "..key and removed)
assert(read("read "..key)=="arrival unavailable")
assert(read("arm "..key)=="arrival unavailable")
Pair47Arrival=nil
assert(read("arm "..key)=="armed "..key)
callback() callback()
assert(read("read "..key)=="arrival unavailable")
print("OK")
"""
        output=subprocess.check_output(["lua","-"],input=(stub+s.ARRIVAL+checks).encode(),
                        creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        self.assertEqual(output.strip(),b"OK")


if __name__=="__main__":
    unittest.main(verbosity=2)
