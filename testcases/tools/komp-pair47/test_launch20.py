"""Replay both worker channels with private files, no live game, settings, launcher or OS handles."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parent
sys.path.insert(0,str(BASE))
import launch20 as launch
from replay import Archive, decode, need


def prepare():
    a = Archive(launch.WORK)
    temporary = tempfile.TemporaryDirectory(dir=BASE)
    try:
        folder = Path(temporary.name)/"stage"
        args = SimpleNamespace(A=None,B=None)
        files, sha = launch.prepare(a,folder,"d20pair47mock",args)
        retained, control = launch.retained(a,folder,"d20pair47mock",args)
        need(files==retained and sha==control,"non-reproducible guard")
        run = subprocess.run(launch.PY+[__file__,str(folder)],stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT,creationflags=launch.HIDDEN)
        sys.stdout.buffer.write(run.stdout)
        run.check_returncode()
        count = unittest.defaultTestLoader.loadTestsFromTestCase(Jobs).countTestCases()
        need(f"Ran {count} tests".encode() in run.stdout and b"OK" in run.stdout,"missing worker test results")
    finally:
        temporary.cleanup()


def factory(*args,**kwargs):
    # The reviewed serve factory injects its Watched subclass in these globals.
    return Worker


class Jobs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0,str(STAGE))
        import pair, job20, bound20
        cls.p,cls.jobs,cls.config = pair,job20,bound20
        need(Path(job20.__file__).parent==STAGE,"unexpected worker")
        cls.snap = Archive(launch.WORK)
        cls.workers = cls.snap.obj("coord33/runs/d1539f/pair.json")["expected"]

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=STAGE)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        mock = patch.object(self.p.d,"BASE",self.root)
        mock.start()
        self.addCleanup(mock.stop)
        self.lanes = {}
        for role,process in self.workers.items():
            dest = self.root/role/process["boot"]
            dest.mkdir(parents=True)
            (dest.parent/"active.txt").write_text(process["boot"],encoding="ascii")
            names = ["stand.json","worker.ready.json","entry.json","worker.load.json"]
            if role=="A":
                names += ["single.json","worker.single_started.json","worker.single.json","control.single.json"]
            for name in names:
                src = "komp_remote/"+dest.relative_to(self.root).as_posix()+"/"+name
                (dest/name).write_bytes(self.snap.raw(src))
            self.lanes[role] = self.p.compare39.Lane(role,"d1539f")
        self.sent = []
        self.checked = 0

    def guard(self):
        self.checked += 1

    def worker(self, role):
        lane = self.lanes[role]
        with patch.object(self.p.w,"serve",factory):
            watched = self.p.wait39.serve(self.p.w,lane.root,None,None,None)
        w = object.__new__(watched)
        w.identity = lane.process
        w.ch = SimpleNamespace(stand=role,cfg=lane.process,process=lambda:lane.process)
        configure(w.ch,lane.root,lane.process)
        w.root,w.log,w.run = lane.root,lane.root/"worker.jsonl",lane.run
        w.timeout,w.guard,w.clock = 3,self.guard,time
        return w

    def run_jobs(self, timeout=2):
        return self.jobs.dispatch(self.p.compare39,self.lanes,self.config.JOBS,self.config.BINDING,
                                  self.guard,timeout=timeout)

    def test_isolated_workers(self):
        import quest47
        base,blocks = quest47.archive()
        def fake_live(folder):
            role = folder.parent.name
            def lua(body,arg):
                side,boot,ticket,kind = arg.split()
                need("LOGIC37" in body and side==role and boot==self.workers[role]["boot"]
                     and kind=="hero","unexpected input")
                self.sent.append(role)
                exchange(folder,boot,"normal")
                return "OK LOGIC37 "+arg+" 111 222 333 811 77 -55 80 80"
            return SimpleNamespace(pid=self.workers[role]["pid"],lua=lua)

        def fake_forms(pid):
            need(pid in [w["pid"] for w in self.workers.values()],"wrong PID")
            def close(handle):
                need(handle==pid,"wrong handle")
            quest=pid+1024
            def read(addr,size):
                if addr>=base:
                    return blocks[addr-base,size]
                need(size==1 and addr in (quest+0x78,quest+0xB8),"unexpected quest field")
                return bytes([int(addr==quest+0x78 and pid==self.workers["B"]["pid"])])
            return SimpleNamespace(process=pid,kernel=SimpleNamespace(CloseHandle=close),base=base,
                form={0x14:pid,quest47.TG03:quest}.get,kind=lambda addr:0x3B,read=read,
                u32={pid+16:0x14,quest+16:quest47.TG03}.get)

        controllers = {k:self.worker(k) for k in "AB"}
        mods = {"komp_live":SimpleNamespace(Live=fake_live),"komp_forms":SimpleNamespace(Forms=fake_forms)}
        with patch.dict(sys.modules,mods), ThreadPoolExecutor(2) as pool:
            jobs = [pool.submit(w.command,"parallel") for w in controllers.values()]
            try:
                results = self.run_jobs()
            finally:
                for lane in self.lanes.values():
                    self.p.w.request(lane.ready,"quit")
                for job in jobs:
                    self.assertEqual(job.result(),("quit",None))
        self.assertEqual(sorted(self.sent),["A","B"])
        self.assertGreater(self.checked,8)
        self.assertIs(results["A"]["result"]["quest"]["running"],False)
        self.assertIs(results["B"]["result"]["quest"]["running"],True)
        for role in "AB":
            self.assertEqual(results[role]["process"],self.workers[role])
            self.assertEqual(results[role]["result"]["pid"],self.workers[role]["pid"])

    def test_cut_between_signals_stops_replay(self):
        publish = self.p.w.publish
        def fail(root,name,value):
            if name=="go.jobs.json" and root.parent.name=="B":
                raise OSError("cut before B")
            publish(root,name,value)
        with patch.object(self.p.w,"publish",fail),self.assertRaisesRegex(OSError,"cut"):
            self.run_jobs()
        for lane in self.lanes.values():
            self.assertTrue((lane.root/"control.jobs.intent").exists())
            self.assertEqual((lane.root/"go.jobs.json").exists(),lane.stand=="A")
        with self.assertRaisesRegex(ValueError,"previous job"):
            self.run_jobs()

    def test_missing_ack(self):
        with self.assertRaisesRegex(TimeoutError,"deadline"):
            self.run_jobs(.05)
        with self.assertRaisesRegex(ValueError,"previous job"):
            self.run_jobs()

    def test_old_lease_or_foreign_session(self):
        with self.assertRaises(AssertionError):
            self.p.lean39.Lease(self.root/"missing",json.dumps(dict(who="kumm-pack15",
                what="coord39 dual logic d15",since="",until="",pid=1)).encode(),b"")
        self.lanes["B"].process["pid"]=self.workers["A"]["pid"]
        with self.assertRaisesRegex(ValueError,"crossed"):
            self.run_jobs()
        self.assertFalse(any(self.root.rglob("go.jobs.json")))

    def test_completion_and_recovery(self):
        a = Archive(launch.WORK)
        name = "d1539f"
        folder = self.root/"post"/name
        folder.mkdir(parents=True)
        for file in ("patch.applied","patch.removed"):
            (folder/file).write_bytes(a.raw("coord39/"+name+"/"+file))
        results = {}
        for role,p in self.workers.items():
            key = "komp_remote/"+role+"/"+p["boot"]+"/worker.jobs.json"
            results[role] = dict(process=p,run=name,binding=self.config.BINDING,job=self.config.JOBS[role],
                event="jobs",stand=role,boot=p["boot"],result=dict(pid=p["pid"],kind="passive",
                hero="00000014",ticket=p["boot"]+"c"*16,uid=p["boot"]+"d"*16,activation_allowed=False,
                quest=dict(quest="00034EA2",stage=0,source="native Eval equivalent",raw_flags=4,
                           running=False,completed=False)))
            a.copies[key] = json.dumps(results[role]).encode()
        (folder/"result.json").write_text(json.dumps(results),encoding="utf8")
        expected = dict(run=name,jobs=self.config.JOBS,binding=self.config.BINDING)
        launch.closed(a,name,folder.parent,expected)
        refused = dict(results["B"],result=dict(results["B"]["result"]))
        refused["result"].pop("quest")
        refused["result"]["refusal"] = "quest changed during observation"
        a.copies[key] = json.dumps(refused).encode()
        (folder/"result.json").write_text(json.dumps(dict(results,B=refused)),encoding="utf8")
        with self.assertRaisesRegex(ValueError,"READ REFUSED after verified recovery: B"):
            launch.closed(a,name,folder.parent,expected)
        # Two copies of the same incomplete receipt cannot validate one another.
        original = results["B"]
        for field in ("job","event","result","binding"):
            results["B"] = {k:v for k,v in original.items() if k!=field}
            a.copies[key] = json.dumps(results["B"]).encode()
            (folder/"result.json").write_text(json.dumps(results),encoding="utf8")
            with self.assertRaisesRegex(ValueError,"unconfirmed"):
                launch.closed(a,name,folder.parent,expected)
        results["B"] = original
        a.copies[key] = json.dumps(original).encode()
        (folder/"result.json").write_text(json.dumps(results),encoding="utf8")
        key = "coord33/runs/"+name+"/B/exited.json"
        a.copies[key] = a.raw("coord33/runs/"+name+"/A/exited.json")
        with self.assertRaisesRegex(ValueError,"OS exit"):
            launch.closed(a,name,folder.parent,expected)

    def test_abort_before_next_read(self):
        root = self.lanes["A"].root
        job = self.jobs
        job.check_stop(root,self.root)
        job.stop(self.root)
        with self.assertRaisesRegex(ValueError,"stopped"):
            job.check_stop(root,self.root)
        with self.assertRaisesRegex(ValueError,"stopped"):
            job.check_stop(self.lanes["B"].root,self.root)
        (root/"go.quit.json").write_text("{}",encoding="utf8")
        with self.assertRaisesRegex(ValueError,"go.quit"):
            job.check_stop(root,self.root/"separate")

    def test_approval_is_closed_and_never_replaced(self):
        path = self.root/"approved.txt"
        def verify():
            self.assertFalse(path.exists())
            self.assertEqual((self.root/"approved.txt.prepare").read_bytes(),b"one")
        self.p.installed.publish(path,b"one",verify)
        self.assertEqual(path.read_bytes(),b"one")
        self.assertEqual(path.stat().st_nlink,1)
        with self.assertRaises(AssertionError):
            self.p.installed.publish(path,b"two",verify)
        self.assertEqual(path.read_bytes(),b"one")

    def test_extra_preferences_checked_and_retained(self):
        prefs = self.p.m.prefs
        game = self.root/"mock"
        source = self.root/"prefs"
        shutil.copytree(launch.WORK/"coord39/d1539f/prefs",source)
        doc = json.loads((source/"prefs.json").read_bytes())
        doc["recipe"] = self.config.BUILD["catalog"]
        (source/"prefs.json").write_text(json.dumps(doc),encoding="utf8")
        shutil.copytree(source/"files",game)
        (game/".komp").mkdir()
        shutil.copyfile(launch.WORK/"coord47/pair20/installation.json",game/".komp/installation.json")
        first = prefs.NAMES[0]
        extra = prefs.NAMES[1]
        (game/first).write_bytes(b"changed")
        (game/extra).write_bytes(b"created")
        old = source/"files"/first
        data = old.read_bytes()
        with patch.object(prefs,"GAME",game),patch.object(prefs,"closed",lambda:None):
            old.write_bytes(b"corrupt")
            with self.assertRaisesRegex(AssertionError,"damaged"):
                self.p.installed.restore_prefs(prefs,self.root,self.guard)
            self.assertEqual((game/first).read_bytes(),b"changed")
            self.assertEqual((game/extra).read_bytes(),b"created")
            old.write_bytes(data)
            self.p.installed.restore_prefs(prefs,self.root,self.guard)
            retained, = self.root.glob("prefs_after_*")
            self.assertEqual((retained/"files"/first).read_bytes(),b"changed")
            self.assertEqual((retained/"files"/extra).read_bytes(),b"created")
            self.assertEqual((game/first).read_bytes(),data)
            self.assertFalse((game/extra).exists())

    def test_job_changes_and_bad_response(self):
        spec = dict(self.config.JOBS["A"],sha="0"*64)
        with patch.dict(sys.modules,{"komp_live":SimpleNamespace(Live=None),
                                     "komp_forms":SimpleNamespace(Forms=None)}), \
             patch.object(self.jobs.shutil,"disk_usage",return_value=SimpleNamespace(free=125<<30)), \
             self.assertRaisesRegex(ValueError,"changed job"):
            self.jobs.invoke(self.worker("A"),self.root,spec,{})
        cam = self.jobs.Camera(SimpleNamespace(pid=4,lua=lambda *x:"OK HOLD error"),self.guard,dict(pid=4))
        with self.assertRaisesRegex(ValueError,"uncertain"):
            cam.lua("passive")
        with self.assertRaisesRegex(ValueError,"blocked"):
            cam.lua("another")


def configure(ch,root,p):
    ch.bound=(p["pid"],float.fromhex(p["started"]),p["boot"])
    ch.current=lambda:ch.bound
    ch.state=lambda boot,kind:root/(boot+"."+kind)
    ch.lock_path=lambda *args:root/"pending"
    ch.timeout=10
    ch.state(p["boot"],"checked").write_text("OK selftest "+p["boot"],"ascii")
    exchange(root,p["boot"],"initial")


def exchange(folder,boot,mode):
    uid=boot+("e" if mode=="initial" else "d")*16
    row=dict(session=boot,action="tempmenu",id=uid,at=time.time())
    with (folder/(boot+".jsonl")).open("a",encoding="utf8") as stream:
        print(json.dumps(dict(row,stage="dispatch")),file=stream)
        if mode!="noack":
            print(json.dumps(dict(row,stage="reply",status="OK",denials=0,late=mode=="late")),file=stream)


if __name__=="__main__":
    if len(sys.argv)==1:
        prepare()
    else:
        STAGE = Path(sys.argv.pop())
        unittest.main(verbosity=2)
