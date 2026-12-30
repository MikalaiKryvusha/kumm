"""Time the closed pair and challenge both process attribution and the phase boundaries."""
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import timing47 as t


class Timing(unittest.TestCase):
    def setUp(self):
        self.a = t.Archive(Path(".work"))

    def test_recorded_intervals(self):
        data = t.report(self.a, "d1539f")
        self.assertEqual(data["guard_to_restore"],353.057766)
        self.assertEqual(data["first_play_to_restore"],343.378091)
        self.assertEqual(data["jobs_only"],11.679074)
        self.assertEqual(data["overlap"],11.620538)
        self.assertAlmostEqual(data["guard_to_restore"],sum(data[k] for k in
            ("protected_before_jobs","jobs_only","after_jobs_to_restore")),places=5)

    def test_pid_or_absent_peer_then_clean_retry(self):
        key = "coord33/runs/d1539f/pair.json"
        raw = self.a.raw(key)
        for action, reason in (("substitute","foreign child"),("remove","incomplete pair")):
            pair = t.decode(raw)
            if action=="remove":
                del pair["actual"]["B"]
            else:
                pair["expected"]["B"]["pid"] = pair["expected"]["A"]["pid"]
            self.a.copies[key] = json.dumps(pair).encode()
            with self.assertRaisesRegex(ValueError,reason):
                t.report(self.a,"d1539f")
        self.a.copies[key] = raw
        self.assertEqual(t.report(self.a,"d1539f")["overlap"],11.620538)

    def test_non_overlapping_windows(self):
        windows = self.a.obj("coord39/d1539f/result.json")["windows"][1:]
        spans = {w["process"]["stand"]:w for w in windows}
        spans["A"]["end_ns"] = spans["B"]["start_ns"]
        marks = dict(guard=1,begin=2,A=3,B=4,pair=2*10**18,verified=2*10**18,
                     restored=2*10**18,retired=2*10**18)
        with self.assertRaisesRegex(ValueError,"did not overlap"):
            t.measure(self.a.obj("coord33/runs/d1539f/pair.json"),spans,marks)
        # Preserve positive duration on A. The recorded start skew was only 11.6 microseconds.
        spans["B"]["start_ns"]+=1_000_000
        gap = t.measure(self.a.obj("coord33/runs/d1539f/pair.json"),spans,marks,require_overlap=False)
        self.assertEqual((gap["overlap"],gap["between_jobs"]),(0,.001))


if __name__=="__main__":
    unittest.main(verbosity=2)
