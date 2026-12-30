"""Use real files and controlled timestamps to verify route_timing.py."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from route_timing import measure


class Timing(unittest.TestCase):
    def setUp(self):
        private = tempfile.TemporaryDirectory()
        self.addCleanup(private.cleanup)
        self.root = Path(private.name)
        self.who = dict(folder=str(self.root), session="sample", pid=42, files=64)
        self.write("channel-identity.json", self.who)
        self.write("active", "ready", 1)
        self.operation(1, "lua", 3)
        self.write("op001.out", "OK blocked", 5)
        self.operation(2, "end", 6)
        self.write("exit.txt", "exit 0")
        self.write("verified.txt", "verified 64")

    def write(self, name, value, seconds=0):
        path = self.root / name
        if name.endswith(".txt"):
            path.write_bytes(value.encode("utf-16"))
        else:
            path.write_text(json.dumps(value), encoding="utf-8")
        os.utime(path, (1800000000 + seconds,) * 2)

    def operation(self, index, op, start, **arg):
        for ext in ("json", "intent"):
            self.write(f"op{index:03}.{ext}", dict(op=op, arg=arg, identity=self.who), start)

    def test_one_reply_and_no_end_reply(self):
        row = measure(self.root)
        self.assertEqual((row["replies"], row["median_ms"], row["gap_s"]), (1, 2000, 2))
        self.assertEqual(row["longest"][0]["before"], 1)

    def test_partial_and_changed_records(self):
        for file in ("op001.out", "op001.intent", "op001.json", "op002.json", "verified.txt"):
            with self.subTest(file=file):
                p = self.root / file
                tmp = self.root / "park"
                p.rename(tmp)
                with self.assertRaises((ValueError, FileNotFoundError)):
                    measure(self.root)
                tmp.rename(p)
                self.assertEqual(measure(self.root)["replies"], 1)
        self.write("op001.out", "OK late", 7)
        with self.assertRaisesRegex(ValueError, "chronology"):
            measure(self.root)
        self.write("op001.out", "OK HOLD mismatch", 5)
        with self.assertRaisesRegex(ValueError, "unsuccessful"):
            measure(self.root)
        self.write("op001.out", "OK ready", 5)
        self.write("op001.intent", {}, 4)
        with self.assertRaisesRegex(ValueError, "crossed"):
            measure(self.root)
        self.who["pid"] += 1
        self.operation(1, "lua", 3)
        with self.assertRaisesRegex(ValueError, "crossed"):
            measure(self.root)

    def test_exit_bound_to_original_process(self):
        self.operation(1, "menu_review", 3)
        self.write("op001.out", "token", 5)
        self.operation(2, "menu_exit", 6, review=1, dialog="token", label="Yes")
        self.write("menu_exit.intent", dict(identity=self.who, op=2, review=1,
                                            dialog="token", label="Yes", birth=50))
        proof = dict(process=dict(pid=42, birth=50, death=55, code=0),
                     restored=64, guard=0, reply="ACK")
        self.write("menu_exit.result", proof)
        self.assertEqual(measure(self.root)["terminal"], "menu_exit")
        self.write("op001.out", "different token", 5)
        with self.assertRaisesRegex(ValueError, "review"):
            measure(self.root)
        self.write("op001.out", "token", 5)
        for table, field in ((proof, "restored"), (proof, "guard"),
                             (proof["process"], "pid"), (proof["process"], "birth")):
            table[field] += 1
            self.write("menu_exit.result", proof)
            with self.assertRaisesRegex(ValueError, "exit result"):
                measure(self.root)
            table[field] -= 1
        self.write("menu_exit.result", proof)
        self.assertEqual(measure(self.root)["replies"], 1)


if __name__ == "__main__":
    unittest.main()
