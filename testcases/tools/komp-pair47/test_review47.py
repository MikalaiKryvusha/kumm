"""Whole-route reporting must never borrow a missing receipt from a different session."""
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import review47 as r


class Review(unittest.TestCase):
    def setUp(self):
        self.a = r.Archive(Path(".work"))

    def test_paired_trial(self):
        data = r.closed(self.a,r.OLD)
        self.assertEqual(data["elapsed"]["jobs_only"],11.679074)
        self.assertAlmostEqual(data["manual_gap_s"],32.814,places=2)
        self.assertEqual([x["result"]["confirmed"] for x in data["clients"].values()],[30,30])

    def test_foreign_or_missing_ack(self):
        key = "komp_remote/A/a4a8839061873a9b/a4a8839061873a9b.jsonl"
        history = self.a.raw(key)
        for cut in (1,2):
            self.a.copies[key] = b"\n".join(history.splitlines()[:-cut])+b"\n"
            with self.assertRaises(ValueError):
                r.closed(self.a,r.OLD)
        self.a.copies[key] = history.replace(b"a4a8839061873a9b",b"bd6b426d4d3811e6")
        with self.assertRaises(ValueError):
            r.closed(self.a,r.OLD)

    def test_missing_common_receipt_or_approval(self):
        key = "coord33/control/d1539f/admitted.json"
        admitted = self.a.obj(key)
        admitted["system_idle"] = False
        self.a.copies[key]=json.dumps(admitted).encode()
        with self.assertRaisesRegex(ValueError,"no completed pair"):
            r.closed(self.a,r.OLD)
        self.a.copies.clear()
        self.a.copies["coord33/runs/d1539f/B/approved.txt"]=b""
        with self.assertRaisesRegex(ValueError,"approval"):
            r.closed(self.a,r.OLD)

    def test_refused_attempt_is_never_a_pass(self):
        self.assertIn("RECOVERY_ONLY",r.recovery_only(self.a,"d1539e"))
        key = "coord33/runs/d1539e/B/exited.json"
        row = self.a.obj(key)
        row["pid"]+=1
        self.a.copies[key]=json.dumps(row).encode()
        with self.assertRaisesRegex(ValueError,"process exit"):
            r.recovery_only(self.a,"d1539e")

    def test_closed_d20_and_foreign_receipts(self):
        run = "d20pair47a"
        result = r.closed(self.a,run)
        self.assertEqual(round(result["elapsed"]["guard_to_restore"],3),370.681)
        self.assertEqual(result["manual_gap_s"],69.625)
        self.assertEqual([x["memory"]["n"] for x in result["clients"].values()],[657,274])
        self.assertEqual([x["result"]["quest"]["raw_flags"] for x in result["clients"].values()],[4,4])
        for side in "AB":
            with self.subTest(role=side):
                memory = "coord33/runs/"+run+"/"+side+"/memory.jsonl"
                raw = self.a.raw(memory)
                lines = raw.splitlines()
                item = json.loads(lines[2])
                item["pid"] += 1
                lines[2] = json.dumps(item).encode()
                self.a.copies[memory] = b"\n".join(lines)+b"\n"
                with self.assertRaisesRegex(ValueError,"foreign process"):
                    r.closed(self.a,run)
                self.a.copies[memory]=raw
                key = "komp_remote/"+side+"/"+result["clients"][side]["boot"]+"/worker.jobs.json"
                job = self.a.obj(key)
                job["result"]["quest"]["running"] = True
                self.a.copies[key]=json.dumps(job).encode()
                with self.assertRaisesRegex(ValueError,"unconfirmed job"):
                    r.closed(self.a,run)
                self.a.copies.clear()
        self.assertEqual(r.closed(self.a,run)["elapsed"],result["elapsed"])


if __name__=="__main__":
    unittest.main(verbosity=2)
