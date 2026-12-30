"""Archive controls and a simulated coordinator adapter. No game process required."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import time
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair47
import replay as r
from routes import Pair, QUERY, TIMEOUT, capture, running

# Synthetic workers have deliberately different identities from all historical sessions.
NOW = 1_800_000_000 * r.NS
SITES = {"A":("B0","00035298","000092A3","000092A2"),
         "B":("B3","6F003086","6F0030BC","6F00B4F9")}


def header(common):
    g = dict(binding=deepcopy(common), run="d19pair47mock", owner="kumm-pack15", seal="f"*64,
             lease_active=True, recovery_pending=False, free_before_gib=122, free_now_gib=120)
    workers = {}
    for i, role in enumerate("AB"):
        birth = r.EPOCH + (NOW//100) - (100+i)*10**7
        p = dict(stand=role,boot=role.lower()*16,desktop="Komp"+role*12,pid=71+i,filetime=birth,
                 started=(birth/10**7-11644473600).hex())
        workers[role] = dict(process=p, run=g["run"], seal=g["seal"], binding=deepcopy(common),
                             approval=str(i)*32, dialog_id=str(i)*32, load_confirmed=True,
                             slot=r.SLOT_SHA, world=r.WORLD, observed_ns=NOW-30*r.NS,
                             verified_ns=NOW, mounted="00012345", label="Шкаф")
    return dict(guard=g,workers=workers,at_ns=NOW)


def exits(h):
    rows = {}
    for role, w in h["workers"].items():
        p = w["process"]
        rows[role] = dict(process=p,pid=p["pid"],created_filetime=p["filetime"],run=w["run"],
                          signaled=True,code=0,exit_ack="ACK",exit_filetime=r.EPOCH+NOW//100+10**9)
    return rows


def reply(req, value):
    return dict(request=req, status="OK", value=value, guard_current=True, process_alive=True)


class MockScreen:
    """Independent expected trace. Only this test double supplies synthetic quest effects."""
    def __init__(self, h, role):
        self.w, self.role = h["workers"][role], role
        self.case, self.cell, self.ref, self.base = SITES[role]
        self.commands, self.lines = [], ["old response"]
        self.phases = iter(["empty","supplied","before","after"])
        self.bits = iter([0,0,1,1])

    def answer(self, req):
        method, args = req["method"], req["args"]
        if method == "room":
            return dict(cell=self.cell,world_ns=30*r.NS,travel_ns=45*r.NS,
                        travel_ready=True,disposable=True)
        if method == "console":
            return ("CONSOLE47 "+req["ticket"]+" 123 456 "+str(len(self.lines))+"\n"+
                    "\n".join(self.lines[-8:]))
        if method == "send":
            self.commands.append(args)
            if args[1] == QUERY:
                self.lines += [QUERY,"GetQuestRunning >> %d.00"%next(self.bits)]
            return "OK submitted"
        if method == "native":
            phase = next(self.phases)
            if args != [self.case,phase]:
                raise AssertionError("wrong route")
            delivered = self.role == "A" and phase == "after"
            counts = dict(player=[0,int(phase!="empty" and not delivered)],B0=[0,int(delivered)])
            if self.role == "B":
                counts["B3"] = [0,0]
            p, b = self.w["process"], self.w["binding"]
            ident = [self.w["run"],p["pid"],p["started"],p["boot"],b["catalog"],
                     "ru","SynthVoiceRu",b["receipt"]]
            return dict(identity=ident,case=self.case,phase=phase,cell=self.cell,room=self.cell,
                        quest="00034EA2",item="00008032",recipient="000092A3",target=self.ref,
                        columns=["000355ED","00008032"],stable=True,clock_ns=req["issued_ns"],
                        stage=60 if delivered else 0,raw_flags=5 if phase in ("before","after") else 4,
                        base=self.base,counts=counts)
        if method == "focus":
            return dict(ref=self.ref,base=self.base,mounted="00012345",cell=self.cell,owner="000513BF",
                        target=3,hit=3,widgets=["E","Открыть","Шкаф"],label="Шкаф",lawful=True,
                        clear=True,controls=True,operator_approved=True)
        if method == "activate_once":
            return dict(boundary=self.answer(dict(method="focus",args=[])),action="Activate",submitted=True)
        if method == "effect":
            if self.role=="A":
                return dict(ref=self.ref,fresh=True,view="journal",quest="00034EA2")
            return dict(ref=self.ref,fresh=True,view="container",visible=True,read_only=True,handle=1234)
        return {"controls":"OK world free","close_visible":"OK closed"}[method]


class Controls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = r.Archive(Path(".work"))
        cls.build = r.decode((r.HERE/"d19.json").read_bytes())
        cls.common = pair47.prepare(cls.a, cls.build)
        cls.speed = r.sources(cls.a)
        _, cls.personal = r.profile(cls.a, cls.build)

    def setUp(self):
        self.copy = r.Archive(self.a.work)
        self.copy.copies = self.a.copies.copy()
        self.h = header(self.common)

    def pair(self):
        return Pair(self.common,self.h["guard"],self.h["workers"])

    def test_closed_pair_and_clean_retry(self):
        for key, reason in [
            ("coord33/runs/d1539f/B/approved.txt","approval"),
            ("coord33/runs/d1539f/A/manual_6_confirm.txt","confirmation"),
            ("coord33/runs/d1539f/B/launcher.exit","launcher"),
            ("coord33/control/d1539f.lease","lease"),
            ("coord33/runs/d1539f/settings.ready","publication"),
            ("komp_remote/B/bd6b426d4d3811e6/worker.quit.json","exit confirmation"),
            ("coord33/runs/d1539f/A/found.json","foreign child"),
            ("coord33/runs/d1539f/B/exited.json","OS exit"),
            ("komp_remote/A/a4a8839061873a9b/parallel.json","transcript"),
        ]:
            with self.subTest(key=key):
                original = self.copy.raw(key)
                changed = b""
                if key.endswith((".json",".ready")):
                    data = r.decode(original)
                    if "parallel" in key:
                        data["channel"] = "\n".join(data["channel"].splitlines()[:-1])
                    elif key.endswith(".ready"):
                        data["seal"] = "0"*64
                    elif "worker" in key:
                        data["boot"] = "a"*16
                    else:
                        data["pid"] += 1
                    changed = json.dumps(data).encode()
                self.copy.copies[key] = changed
                with self.assertRaisesRegex(ValueError,reason):
                    r.paired(self.copy,self.build,self.personal,self.speed)
                self.copy.copies[key] = original
        replay = r.paired(self.copy,self.build,self.personal,self.speed)
        self.assertEqual((replay["useful_single"],replay["useful_parallel"]),(30,60))

    def test_missing_settings_or_receipt(self):
        for name in ("previous","current"):
            key = self.build["archives"]+"/"+name+".zip"
            self.copy.copies[key] = b""
            with self.assertRaises(zipfile.BadZipFile):
                r.settings(self.copy,self.build,self.personal)
            self.copy.copies[key] = self.a.raw(key)
        self.copy.copies[self.build["receipts"]+"/installation.copy.json"] = b"{}"
        with self.assertRaisesRegex(ValueError,"digest"):
            r.profile(self.copy,self.build)

    def test_actual_d20_refused_on_each_client(self):
        changed = r.decode((r.HERE/"d20.json").read_bytes())
        def names(b):
            c = self.a.obj(b["pack"]+"/catalog.json",b["catalog"])
            full, = [p for p in c["profiles"] if p["id"]=="full" and p["language"]=="ru"]
            return {c["artifacts"][k]["path"]:c["artifacts"][k]["sha256"] for k in full["artifacts"]}
        old, new = names(self.build),names(changed)
        diff = [k for k in old if old[k]!=new[k]]
        self.assertEqual(set(old),set(new))
        self.assertEqual([Path(k).name for k in diff],["LI_EmpireHeart.esp"])
        self.assertEqual(new[diff[0]],changed["heart"])
        self.a.raw(changed["pack"]+"/payload/"+changed["heart"],changed["heart"])
        with self.assertRaisesRegex(ValueError,"profile"):
            r.profile(self.a,{**self.build, "pack":changed["pack"], "catalog":changed["catalog"]})
        for role in "AB":
            self.h = header(self.common)
            self.h["workers"][role]["binding"].update(catalog=changed["catalog"],heart=changed["heart"])
            with self.assertRaisesRegex(ValueError,role+" build"):
                self.pair()

    def test_distinct_clients_and_holds(self):
        for key in ("pid","desktop"):
            self.h = header(self.common)
            w = self.h["workers"]
            w["B"]["process"][key] = w["A"]["process"][key]
            with self.assertRaisesRegex(ValueError,"crossed"):
                self.pair()
        for key, value in (("load_confirmed",False),("approval","3"*32),("verified_ns",NOW-1)):
            self.h = header(self.common)
            self.h["workers"]["B"][key] = value
            with self.assertRaisesRegex(ValueError,"approval"):
                self.pair()

    def test_real_submitted_is_not_a_quest_result(self):
        archived = self.a.obj("coord33/runs/d19ru47a/op004.out")
        self.assertEqual(archived,"OK submitted")
        with self.assertRaisesRegex(ValueError,"console proof"):
            capture(archived,"a"*32)
        before = ((1,2),1,["old"])
        for bad in (before, ((1,3),3,["old",QUERY,"GetQuestRunning >> 1.0"]),
                    ((1,2),3,["old",QUERY,"OK submitted"]),
                    ((1,2),3,["old",QUERY,"GetQuestRunning >> 2"]),
                    ((1,2),3,["old","GetQuestRunning 000355E1","GetQuestRunning >> 1.0"])):
            with self.assertRaises(ValueError):
                running(before,bad)

    def test_exit_and_failure_latch(self):
        for field, value in (("exit_ack",""),("pid",71),("code",1)):
            bad = exits(self.h)
            bad["B"][field] = value
            with self.assertRaises(ValueError):
                self.pair().exits(bad,idle=True)
        with self.assertRaises(ValueError):
            self.pair().exits({"A":exits(self.h)["A"]},idle=True)
        with self.assertRaises(ValueError):
            self.pair().exits(exits(self.h),idle=False)
        pair = self.pair()
        req = pair.advance("A",NOW)
        pair.advance("B",NOW)
        with self.assertRaisesRegex(ValueError,"unbound"):
            pair.advance("B",NOW+1,reply(req,{}))
        with self.assertRaisesRegex(ValueError,"stopped"):
            pair.advance("A",NOW+2,reply(req,{}))

    def test_delay_deadline_and_no_resend(self):
        pair = self.pair()
        aq = pair.advance("A",NOW)
        pair.advance("B",NOW)
        a = MockScreen(self.h,"A")
        t = NOW
        while aq:
            t += 10**6
            aq = pair.advance("A",t,reply(aq,a.answer(aq)))
        self.assertEqual(pair.done,{"A"})
        pair.check_deadlines(NOW+TIMEOUT-1)
        with self.assertRaisesRegex(ValueError,"deadline"):
            pair.check_deadlines(NOW+TIMEOUT)
        with self.assertRaisesRegex(ValueError,"stopped"):
            pair.advance("B",NOW+TIMEOUT+1)

    def test_observation_failures(self):
        for role, method, phase, patch in [
            ("A","native","supplied",dict(stage=20)), ("B","native","before",dict(identity=[])),
            ("A","native","before",dict(raw_flags=4)), ("B","native","before",dict(raw_flags=7)),
            ("A","native","after",dict(counts={"B0":[0,0],"player":[0,1]})),
            ("B","native","after",dict(counts={"B0":[0,1],"B3":[0,0],"player":[0,0]})),
            ("A","focus",None,dict(hit=2)), ("B","effect",None,dict(visible=False)),
            ("B","activate_once",None,dict(submitted=False)), ("A","room",None,dict(world_ns=30*r.NS-1))
        ]:
            with self.subTest(role=role,method=method,phase=phase):
                pair, screen = self.pair(), MockScreen(self.h,role)
                req = pair.advance(role,NOW)
                while req:
                    value = screen.answer(req)
                    if req["method"] == method and value.get("phase")==phase:
                        value.update(patch)
                        with self.assertRaises(ValueError):
                            pair.advance(role,req["issued_ns"]+1,reply(req,value))
                        break
                    req = pair.advance(role,req["issued_ns"]+1,reply(req,value))
                else:
                    self.fail("negative branch never reached")

    def test_adapter_both_and_order(self):
        for order in ["AB","BA"]:
            requests = []
            screens = {k:MockScreen(self.h,k) for k in order}
            def observations():
                yield json.dumps(self.h)
                now = NOW
                for role in order:
                    while True:
                        same = [q for q in requests if q["process"]["stand"]==role]
                        if not same:
                            break
                        req, = same
                        requests.remove(req)
                        now += 10**6
                        yield json.dumps(dict(role=role,at_ns=now,reply=reply(req,screens[role].answer(req))))
                yield json.dumps(dict(exits=exits(self.h),idle=True))
            pair47.drive(self.common,observations(),requests.append)
            self.assertEqual(requests,[{"offline":"OBSERVED_BOTH_EXITS"}])
            for s in screens.values():
                self.assertEqual(s.commands,[["kcscmd",cmd] for cmd in
                    (QUERY,"player.additem 00008032 1",QUERY,"StartQuest 00034EA2",QUERY,QUERY)])

    def test_first_dispatch_gap(self):
        trials = r.paired(self.a,self.build,self.personal,self.speed)["windows"][1:]
        ready = max(self.a.obj("komp_remote/{stand}/{boot}/worker.load.json".format(**t["process"]))["unix_ns"]
                    for t in trials)
        start = min(t["start_ns"] for t in trials)
        self.assertGreaterEqual(start-ready,5*r.NS)
        samples = []
        for _ in range(100):
            pair = self.pair()
            begin = time.perf_counter_ns()
            for role in "AB":
                req = pair.advance(role, NOW)
                self.assertEqual(req["issued_ns"], NOW)
            samples.append(time.perf_counter_ns()-begin)
        print(f"Recorded barrier after last load {(start-ready)/1e9:.6f}s. "
              f"Offline dispatch both, max of 100 {max(samples)/1e6:.3f}ms. No live timing claim.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
