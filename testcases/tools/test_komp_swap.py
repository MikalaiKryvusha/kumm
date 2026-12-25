"""komp_swap.py on a folder of its own, no game: python -B -X utf8 testcases/tools/test_komp_swap.py

What it guards: a file of the owner's game that a run has replaced comes back byte for byte, whatever happened in between.
"""
import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_swap as swap  # noqa: E402


class Swap(unittest.TestCase):
    def setUp(self):
        scratch = Path(__file__).resolve().parents[2] / ".work/tmp"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.top = Path(self.temp.name)
        self.game, self.kept = self.top / "game", self.top / "kept"
        self.game.mkdir()
        self.a, self.b = self.game / "a.pak", self.game / "b.pak"
        self.a.write_bytes(b"old a")
        self.b.write_bytes(b"old b")
        self.open = False
        real, swap.session.running = swap.session.running, lambda: self.open
        self.addCleanup(setattr, swap.session, "running", real)

    def old(self):
        return self.a.read_bytes() == b"old a" and self.b.read_bytes() == b"old b" and not self.kept.exists()

    def test_put_and_back(self):
        swap.put({self.a: b"new a", self.b: b"new b"}, self.kept)
        self.assertEqual((self.a.read_bytes(), self.b.read_bytes()), (b"new a", b"new b"))
        swap.back(self.kept)
        self.assertTrue(self.old())

    def test_a_file_is_added_and_another_taken_away(self):
        c = self.game / "c.dll"
        swap.put({self.a: None, c: b"new c"}, self.kept)
        self.assertEqual((self.a.exists(), c.read_bytes(), self.b.read_bytes()), (False, b"new c", b"old b"))
        swap.back(self.kept)
        self.assertTrue(self.old() and not c.exists())

    def test_a_file_somebody_else_put_back_stays(self):
        swap.put({self.a: None}, self.kept)
        self.a.write_bytes(b"his own")
        with self.assertRaisesRegex(AssertionError, "somebody else"):
            swap.back(self.kept)
        self.assertEqual(self.a.read_bytes(), b"his own")

    def test_nothing_to_take_away_is_an_error_before_anything_happens(self):
        for files in ({self.a: b"new a", self.game / "none.pak": None}, {self.a: b"new a", self.game / "none/c.dll": b"c"}):
            with self.assertRaisesRegex(AssertionError, "no such file"):
                swap.put(files, self.kept)
            self.assertTrue(self.old())

    def test_a_second_put_is_refused_and_keeps_the_originals(self):
        swap.put({self.a: b"new a"}, self.kept)
        with self.assertRaisesRegex(AssertionError, "earlier run"):
            swap.put({self.a: b"newer"}, self.kept)
        with self.assertRaisesRegex(AssertionError, "earlier run"):
            with swap.swapped({self.a: b"newer"}, self.kept):
                self.fail("the run has begun")
        self.assertEqual(self.a.read_bytes(), b"new a")
        swap.back(self.kept)
        self.assertTrue(self.old())

    def test_an_open_game_is_left_alone(self):
        self.open = True
        with self.assertRaisesRegex(AssertionError, "game is open"):
            swap.put({self.a: b"new a"}, self.kept)
        self.assertTrue(self.old())
        self.open = False
        swap.put({self.a: b"new a"}, self.kept)
        self.open = True
        with self.assertRaisesRegex(AssertionError, "game is open"):
            swap.back(self.kept)
        self.assertEqual(self.a.read_bytes(), b"new a")

    def test_somebody_elses_change_is_not_overwritten(self):
        swap.put({self.a: b"new a"}, self.kept)
        self.a.write_bytes(b"his own")
        with self.assertRaisesRegex(AssertionError, "somebody else"):
            swap.back(self.kept)
        self.assertEqual(self.a.read_bytes(), b"his own")

    def test_a_run_that_breaks_comes_back(self):
        with self.assertRaises(KeyError):
            with swap.swapped({self.a: b"new a", self.b: b"new b"}, self.kept):
                raise KeyError("the run")
        self.assertTrue(self.old())

    def test_a_write_that_breaks_half_way_comes_back(self):
        os.chmod(self.b, 0o444)         # read only: the first file is written, the second is refused
        try:
            with self.assertRaises(PermissionError):
                with swap.swapped({self.a: b"new a", self.b: b"new b"}, self.kept):
                    self.fail("the run has begun")
        finally:
            os.chmod(self.b, 0o666)
        self.assertTrue(self.old())


if __name__ == "__main__":
    unittest.main()
