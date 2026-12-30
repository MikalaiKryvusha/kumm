"""Replay both original sessions, including drift while the operator reviews the prompt."""
from pathlib import Path
import json
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent))
import watch47 as w


class Copies(w.Archive):
    def __init__(self):
        super().__init__(Path(".work"))
        self.overlay = {}

    def raw(self,key,pin=None):
        if key in self.overlay:
            return self.overlay[key]
        return super().raw(key,pin)


class Clock:
    def __init__(self,t):
        self.t=t

    def time_ns(self):
        return self.t


class Waiting(unittest.TestCase):
    def setUp(self):
        self.a = Copies()
        self.watch = w.Watch(self.a,w.OLD)
        self.calls = []

    def test_decision_timestamps(self):
        rows=w.history(self.a)
        self.assertEqual([(k,round(a,3),round(b,3)) for k,a,b in rows],
                         [("A",77.195,10.478),("second",147.911,11.751),("B",250.359,10.585)])

    def test_exact_confirmation_and_replay_refusal(self):
        for step in w.STEPS:
            shot = self.watch.snapshot(step)
            clock = Clock(shot["mark_ns"]+w.NS)
            def invoke(*args):
                self.calls.append(args)
            with self.assertRaisesRegex(ValueError,"already handled"):
                self.watch.decide(shot,shot["confirm"],invoke,clock)
            # Present archived response files only after the simulated call.
            with patch.object(self.watch,"check_open"):
                for bad in ("","yes","A","B","all"," "+shot["confirm"]):
                    with self.assertRaisesRegex(ValueError,"did not confirm"):
                        self.watch.decide(shot,bad,invoke,clock)
                with self.assertRaisesRegex(ValueError,"expired"):
                    self.watch.decide(shot,shot["confirm"],invoke,Clock(shot["mark_ns"]+240*w.NS))
                self.watch.decide(shot,shot["confirm"],invoke,clock)
        self.assertEqual([x[0] for x in self.calls],["approve","second","approve"])
        self.assertEqual([self.calls[i][2] for i in (0,2)],["A","B"])
        self.assertEqual(self.calls[1][2],self.a.obj(self.watch.marker("second"))["digest"])

    def test_foreign_boot_or_process_after_review(self):
        for step,role in (("A","A"),("second","A"),("B","A"),("B","B")):
            for field in ("boot","pid","filetime","desktop"):
                with self.subTest(step=step,role=role,field=field):
                    self.a.overlay.clear()
                    shot = self.watch.snapshot(step)
                    who = self.watch.session(role)
                    key = who["remote"]+"/worker.load_started.json"
                    row = self.a.obj(key)
                    other = self.watch.session("B" if role=="A" else "A")
                    row["process"][field]=other["process"][field]
                    self.a.overlay[key]=json.dumps(row).encode()
                    with patch.object(self.watch,"check_open"),self.assertRaisesRegex(ValueError,"changed"):
                        self.watch.decide(shot,shot["confirm"],self.calls.append,Clock(shot["mark_ns"]))
                    self.assertFalse(self.calls)

    def test_changed_question_or_seal(self):
        for step in ("A","B"):
            self.a.overlay.clear()
            key=self.watch.marker(step)
            self.a.overlay[key]=b"other question"
            with self.assertRaisesRegex(ValueError,"unknown load dialog"):
                self.watch.snapshot(step)
        self.a.overlay.clear()
        self.a.overlay[self.watch.ctrl+"/sealed.json"]=b"{}"
        with self.assertRaisesRegex(ValueError,"lost common"):
            self.watch.snapshot("A")

    def test_existing_decision_never_replayed(self):
        for step in w.STEPS:
            with self.assertRaisesRegex(ValueError,"already handled"):
                self.watch.wait(step)

    def test_wait_detects_ready_file_immediately(self):
        # Only the stop and historical retirement files are hidden in this projection.
        for step in w.STEPS:
            seen = []
            def was_live(path):
                return path.name not in ("go.quit.json","worker.closing.json","worker.quit.json") and original(path)
            original = Path.exists
            with patch.object(self.watch,"check_open"),patch.object(Path,"exists",was_live), \
                 patch.object(w.time,"sleep",lambda delay:seen.append(delay)):
                self.assertEqual(self.watch.wait(step)["stage"],step)
            self.assertEqual(seen,[])


if __name__=="__main__":
    unittest.main(verbosity=2)
