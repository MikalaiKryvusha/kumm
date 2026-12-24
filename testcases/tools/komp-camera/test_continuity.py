"""Offline negative controls for K14–K16. No game files or windows are touched."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import continuity as c


class Checks(unittest.TestCase):
    def test_map_input_requires_a_world_zoom_change(self):
        before = dict(tab="3", page="1", least="0.250", zoom="0.250")
        self.assertTrue(c.map_zoom(before, dict(before, zoom="0.300")))
        for change in ({"zoom": "0.250"}, {"tab": "1"}, {"page": "0"}, {"zoom": "0.200"}):
            self.assertFalse(c.map_zoom(before, {**before, "zoom": "0.300", **change}))
        self.assertFalse(c.map_zoom(dict(before, least="0.100"), dict(before, zoom="0.300")))

    def test_readback_boundaries_and_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "distance.txt"
            with patch.object(c, "STORED", path):
                with self.assertRaises(RuntimeError):
                    c.stored_number()
                for n in (100, 471, 1000):
                    path.write_text(str(n), "ascii")
                    self.assertEqual(c.stored_number(), n)
                for bad in ("", "99", "1001", "310x", "471\n"):
                    path.write_text(bad, "ascii")
                    with self.assertRaises(RuntimeError):
                        c.stored_number()
                    self.assertEqual(path.read_text("ascii"), bad)
                path.write_text("471", "ascii")
                self.assertEqual(c.stored_number(), 471)

    def test_busy_or_existing_preset_refuses_before_swap(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            saved = root / "player.txt"
            saved.write_bytes(b"620")
            with patch.object(c, "WORK", root), patch.object(c, "RUNS", root), patch.object(c, "STORED", saved), \
                 patch.object(c.session, "with_lock"), patch.object(c.session, "running", return_value=False), patch.object(c, "swapped") as swap:
                with self.assertRaises(SystemExit):
                    c.go("trial")
                self.assertEqual(saved.read_bytes(), b"620")
                swap.assert_not_called()


    def test_quit_needs_a_fresh_pid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(c.session, "running", return_value=True), patch.object(c.session, "stop") as stop, \
                 patch.object(c.scene.channel, "current", return_value=(99, 1, "other")):
                c.stop_own_game(root)
                (root / "game.txt").write_text("55")
                with self.assertRaises(RuntimeError):
                    c.stop_own_game(root)
                stop.assert_not_called()
                (root / "game.txt").write_text("99")
                c.stop_own_game(root)
                stop.assert_called_once_with(root)

    def test_stale_folder_and_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "old").mkdir()
            (root / "old/game.txt").write_text("55")
            receipt = root / "install.json"
            receipt.write_text('{"language":"ru"}')

            def failed(folder, *_):
                folder.mkdir()
                (folder / "game.txt").write_text("55")
                raise RuntimeError("no world")

            with patch.object(c, "RUNS", root), patch.object(c.turn, "RECEIPT", receipt), patch.object(c.turn, "mine"), \
                 patch.object(c.session, "running", side_effect=[False, True]), patch.object(c.session, "stop") as stop, \
                 patch.object(c.session, "start", side_effect=failed) as start, patch.object(c.scene.channel, "current", return_value=(55, 1, "test")):
                with self.assertRaisesRegex(RuntimeError, "existing"):
                    c.inside("old", "first")
                start.assert_not_called()
                stop.assert_not_called()
                with self.assertRaisesRegex(RuntimeError, "no world"):
                    c.inside("new", "first")
                stop.assert_called_once_with(root / "new")

    def test_preserve_unknown_file_then_archive_and_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pref = root / "file.txt"
            (root / "runa").mkdir()
            goal = root / "run_distance.txt"
            with patch.object(c, "RUNS", root), patch.object(c, "WORK", root), patch.object(c, "STORED", pref), \
                 patch.object(c.session, "running", return_value=False):
                pref.write_text("472")
                with self.assertRaises(RuntimeError):
                    c.archive_preference(goal, ["runa", "runb"])
                self.assertEqual(pref.read_bytes(), b"472")
                (root / "runa/preference.json").write_text(c.json.dumps(c.witness()))
                c.archive_preference(goal, ["runa", "runb"])
                self.assertEqual(goal.read_bytes(), b"472")
                with self.assertRaises(FileExistsError):
                    c.go("run")
                pref.write_text("471")
                with self.assertRaises(RuntimeError):
                    c.archive_preference(root / "other", ["runa"])
                self.assertTrue(pref.exists())

    def test_wait_starts_at_a_fresh_load_not_the_command(self):
        for delay in (1, 60):
            with tempfile.TemporaryDirectory() as tmp:
                p = Path(tmp) / "game.log"
                event = b"[KrinikStatus] after load: 5"
                p.write_bytes(event)
                clock = [0]
                def tick(seconds):
                    clock[0] += seconds
                    if clock[0] == delay:
                        with p.open("ab") as log:
                            log.write(event)
                with patch.object(c.time, "monotonic", side_effect=lambda: clock[0]), patch.object(c.time, "sleep", side_effect=tick):
                    c.after_travel(p, len(event), 0)
                    self.assertEqual(clock[0], max(45, delay + 32))


if __name__ == "__main__":
    unittest.main()
