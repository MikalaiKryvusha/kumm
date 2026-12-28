"""Interruptions of trial_files.py. Run test_trial_interruptions.py on disposable files.

THREAT:         a stand that was interrupted leaves its DLLs or its load order in the installed game, and its own stop cannot take them out
PROVED-AGAINST: the trial_files.py of 28 December 15:45, most of these cases fail on it, see red.log
GAP:            the real launcher, a real power loss, a file held open by the game
ON-REAL-PATH:   NOT YET
Disposable files only. Lease and process list are replaced, as in test_trial_files.py.
"""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
K = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parent)]
import trial_files as tf

NAMES = ("KrinikA", "KrinikB")
OLD, NEW = b"Oblivion.esm\r\n", b"Oblivion.esm\r\nStand.esp\r\n"


class BrokenOff(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=K / ".work/tmp")
        self.addCleanup(temp.cleanup)
        self.out, self.src, self.runs = (Path(temp.name) / n for n in ("installed", "source", "runs"))
        for p in (self.out, self.src, self.runs):
            p.mkdir()
        for n in NAMES:
            (self.src / (n + ".dll")).write_bytes(b"trial " + n.encode())
        for name in ("check_lease", "idle"):
            self.enterContext(patch.object(tf, name))
        self.session = Mock()
        self.session.start.side_effect = lambda path, *_: path.mkdir()
        self.session.stop.side_effect = self.verified

    def verified(self, path):
        if not (path / "verified.txt").exists():
            raise SystemExit("the saves are not verified")

    def start(self, run="one"):
        tf.start_plugins(self.session, self.runs, run, "kumm", self.out, NAMES, (self.src, self.src), None)

    def stop(self, run="one"):
        tf.stop_plugins(self.session, self.runs, run, "kumm", self.out, NAMES)

    def left(self):
        return sorted(p.name for p in self.out.iterdir())

    def die(self, at):
        """The process ends when it wants to make the link `at`. A dead process cleans nothing."""
        real = Path.hardlink_to

        def link(dest, source):
            if dest.name == at:
                raise KeyboardInterrupt
            real(dest, source)
        return patch.object(Path, "hardlink_to", link), patch.object(Path, "unlink", lambda *_, **__: None)

    def test_ordinary_way(self):
        self.start()
        (self.runs / "one/verified.txt").write_text("verified 64")
        self.stop()
        self.assertEqual(self.left(), [])
        self.assertTrue((self.runs / "one/KrinikA.log").exists())

    def test_start_refused_without_a_run(self):
        self.session.start.side_effect = SystemExit("busy")
        with self.assertRaisesRegex(SystemExit, "busy"):
            self.start()
        self.assertEqual(self.left(), [])
        self.session.start.side_effect = lambda path, *_: path.mkdir()
        self.start("two")

    def test_start_failed_with_a_run_keeps_everything(self):
        def half(path, *_):
            path.mkdir()
            raise SystemExit("no game")
        self.session.start.side_effect = half
        with self.assertRaisesRegex(SystemExit, "no game"):
            self.start()
        self.assertEqual(len(self.left()), 4)
        with self.assertRaisesRegex(SystemExit, "not verified"):
            self.stop()
        self.assertEqual(len(self.left()), 4)
        (self.runs / "one/verified.txt").write_text("verified 64")
        self.stop()
        self.assertEqual(self.left(), [])

    def test_refused_start_with_a_foreign_file_keeps_it(self):
        def swap(path, *_):
            (self.out / "KrinikB.dll").rename(self.src / "aside")
            (self.out / "KrinikB.dll").write_bytes(b"owner")
            raise SystemExit("busy")
        self.session.start.side_effect = swap
        with self.assertRaises((ValueError, SystemExit)):
            self.start()
        self.assertEqual((self.out / "KrinikB.dll").read_bytes(), b"owner")

    def test_death_between_links(self):
        for at in ("KrinikA.log", "KrinikB.dll", "KrinikB.log"):
            with self.subTest(at):
                a, b = self.die(at)
                with a, b, self.assertRaises(KeyboardInterrupt):
                    self.start(at.replace(".", "_"))
                self.assertNotEqual(self.left(), [])
                self.stop(at.replace(".", "_"))
                self.assertEqual(self.left(), [])
        self.session.stop.assert_not_called()

    def test_death_between_the_staging_and_the_start(self):
        self.session.start.side_effect = KeyboardInterrupt
        with patch.object(tf.Trial, "retire", lambda *_: None), self.assertRaises(KeyboardInterrupt):
            self.start()
        self.assertEqual(len(self.left()), 4)
        self.stop()
        self.assertEqual(self.left(), [])

    def test_death_and_then_a_foreign_file(self):
        a, b = self.die("KrinikB.dll")
        with a, b, self.assertRaises(KeyboardInterrupt):
            self.start()
        (self.out / "KrinikB.dll").write_bytes(b"owner")
        with self.assertRaises(ValueError):
            self.stop()
        self.assertEqual((self.out / "KrinikB.dll").read_bytes(), b"owner")

    def test_missing_file_after_a_whole_staging_is_refused(self):
        self.start()
        (self.out / "KrinikB.dll").unlink()
        with self.assertRaises(ValueError):
            self.stop()
        self.assertIn("KrinikA.dll", self.left())

    def order(self):
        plugins, esp = self.out / "Plugins.txt", self.out / "Stand.esp"
        plugins.write_bytes(OLD)
        return tf.Trial(self.runs / "staves", "kumm", (esp,), plugins), plugins, esp

    def test_load_order_after_a_late_failure_of_put(self):
        trial, plugins, esp = self.order()
        held = self.out / "Plugins.txt.restore"
        rmdir = Path.rmdir

        def stuck(path):
            if path == held:
                raise PermissionError("folder held")
            rmdir(path)
        with patch.object(Path, "rmdir", stuck), self.assertRaises(PermissionError):
            trial.stage({esp: b"stand"}, NEW)
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))
        # The folder with the fixed name stands there still, the way back needs none of it and leaves it alone.
        trial.retire()
        self.assertTrue(held.is_dir())
        self.assertEqual(plugins.read_bytes(), OLD)

    def test_way_back_with_the_fixed_folder_taken(self):
        trial, plugins, esp = self.order()
        trial.stage({esp: b"stand"}, NEW)
        (self.out / "Plugins.txt.restore").mkdir()
        trial.retire()
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))

    def test_folder_taken_before_the_staging(self):
        trial, plugins, esp = self.order()
        (self.out / "Plugins.txt.restore").mkdir()
        with self.assertRaises(FileExistsError):
            trial.stage({esp: b"stand"}, NEW)
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))
        trial.retire()

    def test_no_game_with_half_a_stand(self):
        trial, plugins, esp = self.order()
        a, b = self.die("Stand.esp")
        with a, b, self.assertRaises(KeyboardInterrupt):
            trial.stage({esp: b"stand"}, NEW)
        with self.assertRaisesRegex(ValueError, "broke off"):
            trial.ready()
        trial.retire()
        trial.folder.rename(self.runs / "retired")
        trial.stage({esp: b"stand"}, NEW)
        trial.ready()
        trial.retire()
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))

    def test_death_behind_the_load_order(self):
        trial, plugins, esp = self.order()
        real = tf.claim

        def claim(path, data):
            if path.name == "staged.json":
                raise KeyboardInterrupt
            real(path, data)
        with patch.object(tf, "claim", claim), patch.object(tf.Trial, "check", side_effect=[None, None, SystemExit("dead")]), self.assertRaises(BaseException):
            trial.stage({esp: b"stand"}, NEW)
        self.assertEqual(plugins.read_bytes(), NEW)
        trial.retire()
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))

    def test_foreign_load_order_is_never_replaced(self):
        trial, plugins, esp = self.order()
        trial.stage({esp: b"stand"}, NEW)
        plugins.write_bytes(b"changed")
        with self.assertRaises(ValueError):
            trial.retire()
        self.assertEqual(plugins.read_bytes(), b"changed")

    def test_partial_or_stale_marker_does_not_authorize_start(self):
        trial, plugins, esp = self.order()
        trial.stage({esp: b"stand"}, NEW)
        trial.staged.write_bytes(b"partial")
        with self.assertRaises(ValueError):
            trial.ready()
        trial.retire()
        self.assertEqual((plugins.read_bytes(), esp.exists()), (OLD, False))

    def test_stop_after_interruption_does_not_invent_a_run(self):
        a, b = self.die("KrinikB.dll")
        with a, b, self.assertRaises(KeyboardInterrupt):
            self.start()
        self.stop()
        self.assertFalse((self.runs / "one").exists())


if __name__ == "__main__":
    unittest.main()
