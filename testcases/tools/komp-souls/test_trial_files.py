"""Reproduce ownership failures with the actual entry points and disposable files only."""
from pathlib import Path
from types import SimpleNamespace
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import trial_files as tf
from test_altars75 import a

with patch.dict(sys.modules, {"altars": a, "komp_forms": SimpleNamespace(Forms=None),
                              "komp_session": SimpleNamespace(say=print, running=lambda: False)}):
    import staves_run as st
    import souls


class Ownership(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=HERE.parents[2] / ".work")
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.run = root / "runs"
        self.out = root / "installed"
        self.src = root / "source"
        self.out.mkdir()
        self.src.mkdir()
        self.dll, self.other = [self.out / (name + ".dll") for name in a.NAMES]
        for path in (self.dll, self.other):
            (self.src / path.name).write_bytes(b"trial " + path.name.encode())
        self.session = Mock()
        self.session.start.side_effect = lambda folder, *_: folder.mkdir()
        self.lease = self.enterContext(patch.object(tf, "check_lease"))
        self.idle = self.enterContext(patch.object(tf, "idle"))
        for module in (a, souls):
            self.enterContext(patch.multiple(module, PLUGINS=self.out, RUNS=self.run, session=self.session))
        self.enterContext(patch.object(souls, "Souls"))
        self.order = self.out / "Plugins.txt"
        self.order.write_bytes(b"Oblivion.esm\r\n")
        rows = {ext: self.out / (st.NAME + ext) for ext in (".esp", ".ini")}
        for p in rows.values():
            (self.src / p.name).write_bytes(b"stand")
        self.enterContext(patch.multiple(st, OURS=rows, ORDER=self.order, KEEP=root / "keep"))

    def test_foreign_stop(self):
        for p in (self.dll,self.other):
            p.write_bytes(b"owner")
        for stop in (a.stop, souls.stop):
            with self.assertRaises(ValueError):
                stop("foreign")
            self.session.stop.assert_not_called()
            self.assertEqual([p.read_bytes() for p in (self.dll,self.other)], [b"owner"]*2)
        with self.assertRaises(ValueError):
            a.stop("foreign", bare=True)

    def test_late_collision(self):
        original = Path.hardlink_to
        def place(dest, src):
            if dest == self.other:
                dest.write_bytes(b"external")
            original(dest, src)
        with patch.object(Path, "hardlink_to", place), self.assertRaises(FileExistsError):
            a.start("collision", self.src, self.src)
        self.assertFalse(self.dll.exists())
        self.assertEqual(self.other.read_bytes(), b"external")
        self.session.start.assert_not_called()

    def test_preexisting_log_and_retry(self):
        log = self.other.with_suffix(".log")
        log.write_bytes(b"previous")
        with self.assertRaises(ValueError):
            a.start("name", self.src, self.src)
        self.assertFalse(self.dll.exists())
        self.assertEqual(log.read_bytes(), b"previous")
        log.rename(self.src / "prior.log")
        a.start("name", self.src, self.src)
        log.write_bytes(b"generated")
        self.session.stop.side_effect = ValueError("unverified")
        with self.assertRaises(ValueError):
            a.stop("name")
        self.assertTrue(self.other.exists())
        self.session.stop.side_effect = None
        a.stop("name")
        self.assertEqual((self.run / "name" / log.name).read_bytes(), b"generated")
        self.assertFalse(self.dll.exists() or self.other.exists() or log.exists())
        with self.assertRaises(ValueError):
            a.stop("name")

    def test_same_bytes_changed_identity(self):
        a.start("replace", self.src, self.src)
        self.other.rename(self.src / "prior")
        self.other.write_bytes((self.src / "prior").read_bytes())
        with self.assertRaises(ValueError):
            a.stop("replace")
        self.assertTrue(self.dll.exists() and self.other.exists())
        self.session.stop.assert_not_called()

    def test_rewrite_in_place(self):
        a.start("rewrite", self.src, self.src)
        self.other.write_bytes(b"new")
        with self.assertRaises(ValueError):
            a.stop("rewrite")
        self.assertTrue(self.dll.exists())
        self.assertEqual(self.other.read_bytes(), b"new")

    def test_single_soul_plugin_and_lease(self):
        souls.start("single", self.src)
        self.lease.side_effect = ValueError("wrong lease")
        with self.assertRaises(ValueError):
            souls.stop("single")
        self.assertTrue(self.other.exists())
        self.lease.side_effect = None
        souls.stop("single")
        self.assertFalse(self.other.exists())
        self.assertTrue((self.run / "single/logs" / self.other.with_suffix(".log").name).exists())
        self.lease.assert_called_with(souls.WHO)

    def test_staves_and_bare(self):
        old = self.order.read_bytes()
        st.put(self.src)
        self.assertEqual(st.loaded(), 1)
        active = self.order.read_bytes()
        self.order.write_bytes(b"changed")
        with self.assertRaises(ValueError):
            st.back()
        self.assertEqual(self.order.read_bytes(), b"changed")
        self.assertTrue(all(p.exists() for p in st.OURS.values()))
        self.order.write_bytes(active)
        with self.assertRaises(ValueError):
            a.stop("trialb", bare=True)
        tf.start_bare(self.session, self.run, "trialb", a.WHO, self.out, a.NAMES, None)
        a.stop("trialb", bare=True)
        st.back()
        self.assertEqual(self.order.read_bytes(), old)
        self.assertFalse(any(p.exists() for p in st.OURS.values()))
        st.put(self.src)
        st.back()

    def test_unknown_run(self):
        for run in ("..", "a/b", "C:temp", "", "a.b"):
            with self.assertRaises(ValueError):
                a.start(run, self.src, self.src)
        self.session.start.assert_not_called()

    def test_interrupted_retirement(self):
        a.start("pause", self.src, self.src)
        unlink = Path.unlink
        def interrupt(path, *args, **kwargs):
            if path == self.other:
                raise PermissionError("locked")
            unlink(path, *args, **kwargs)
        with patch.object(Path, "unlink", interrupt), self.assertRaises(PermissionError):
            a.stop("pause")
        self.assertFalse(self.dll.exists())
        self.assertTrue(self.other.exists())
        self.dll.write_bytes(b"other installation")
        with self.assertRaises(ValueError):
            a.stop("pause")
        self.assertEqual(self.dll.read_bytes(), b"other installation")
        self.dll.rename(self.src / "unrelated")
        a.stop("pause")
        self.assertFalse(self.other.exists())
        self.session.stop.assert_called_once()

if __name__ == "__main__":
    unittest.main(verbosity=2)
