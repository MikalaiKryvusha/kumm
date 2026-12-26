"""Replay stand output through the real travel/common wrappers and queue without starting a game."""
import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import komp_queue050 as queue
import komp_travel047 as travel
import komp_common047 as common


class QueueOutput(unittest.TestCase):
    def replay(self, module, text, step, code=0):
        def replay_hidden(args):
            Path(args[5]).write_text(text, encoding="utf8")
            return subprocess.CompletedProcess(args, code)

        with tempfile.TemporaryDirectory() as tmp, contextlib.ExitStack() as stack:
            root = Path(tmp)
            (root / "installation.json").write_text('{"profile":"full","language":"ru","version":"0.5.0"}')
            stack.enter_context(patch.object(module, "WORK", root))
            stack.enter_context(patch.multiple(module.turn, RECEIPT=root/"installation.json", WHO="replay",
                                               SAVES={("full", "ru"): root}, mine=lambda: None))
            stack.enter_context(patch.object(module.session, "running", return_value=False))
            stack.enter_context(patch.dict(module.os.environ, {}))
            stack.enter_context(patch.object(module.subprocess, "run", replay_hidden))
            if module is travel:
                stack.enter_context(patch.object(module, "PLUGIN", root/"installation.json"))
            output = stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            if module is travel:
                travel.go(step, "replay")
            else:
                self.assertEqual(common.start(step, "replay"), code)
            return output.getvalue()

    def test_wrappers(self):
        for module, name in ((travel, "north"), (common, "m7")):
            with self.subTest(name=name):
                source = f"FAIL FILM slow.mp4 9 a second\nPASS FILM fast.mp4 29 a second\nNOTFAIL FILM ignored\n12:30:57 RESULT {name} ALL PASS\n"
                output = self.replay(module, source, name)
                self.assertIn("FAIL FILM slow.mp4", output)
                self.assertIn("PASS FILM fast.mp4", output)
                self.assertIn("12:30:57 RESULT", output)
                self.assertNotIn("NOTFAIL", output)

    def test_queue(self):
        for code, expected in ((0, "capture failed"), (1, "red: north"), (2, "QUEUE STOPPED")):
            with self.subTest(code=code), tempfile.TemporaryDirectory() as tmp:
                log = Path(tmp) / "summary.log"
                with patch.object(travel.session, "running", return_value=False), patch.object(queue.subprocess, "Popen") as run:
                    run.return_value.stdout = ["FAIL FILM slow.mp4 9 a second\n", "12:30:57 FAIL FILM\n"]
                    run.return_value.wait.return_value = code
                    self.assertEqual(queue.main("replay", log, "travel:north"), code)
                    self.assertIn(expected, log.read_text("utf8"))
                    self.assertNotIn("all green", log.read_text("utf8"))
                    run.return_value.stdout = ["PASS FILM fast.mp4 29 a second\n", "INFO ignored FAIL FILM in a comment\n"]
                    run.return_value.wait.return_value = 0
                    self.assertEqual(queue.main("replay", log, "travel:north"), 0)
                    self.assertIn("all green", log.read_text("utf8").splitlines()[-1])


if __name__ == "__main__":
    unittest.main()
