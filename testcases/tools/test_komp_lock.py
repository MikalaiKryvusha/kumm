"""KOMP lock entry tests. Only the scratch copy can create a lock."""
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import komp_session as session


class Lock(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tool = Path(tmp.name) / "machine-lock.mjs"
        self.lock = self.tool.with_suffix(".json")
        shutil.copyfile(session.LOCK[1], self.tool)
        self.enterContext(patch.object(session, "LOCK", ["node", str(self.tool)]))
        self.enterContext(patch.object(session, "running", return_value=False))

    def test_owner_busy_and_retry(self):
        with session.with_lock("first", "fixture", 1):
            session.take_lock("first", "extension", 1)
            with self.assertRaisesRegex(SystemExit, "BUSY first"):
                with session.with_lock("second", "fixture", 1):
                    self.fail("entered while busy")
            self.assertEqual(json.loads(self.lock.read_bytes())["who"], "first")
        with session.with_lock("second", "retry", 1):
            self.assertEqual(json.loads(self.lock.read_bytes())["who"], "second")
        self.assertFalse(self.lock.exists())

    def test_argument_error(self):
        with self.assertRaisesRegex(SystemExit, "usage:"):
            session.take_lock("fixture", "invalid", 0)
        self.assertFalse(self.lock.exists())

    def test_denial_and_retry(self):
        source = self.tool.read_text(encoding="utf8")
        self.tool.write_text("throw Error('EPERM: machine-lock.json')", encoding="utf8")
        with self.assertRaisesRegex(SystemExit, "EPERM: machine-lock.json"):
            with session.with_lock("first", "denied", 1):
                self.fail("entered without a lock")
        with self.assertRaisesRegex(SystemExit, "EPERM: machine-lock.json"):
            runpy.run_path(str(session.TOOLS / "komp-mods045/turn.py"))["take"]()
        self.assertFalse(self.lock.exists())
        self.tool.write_text(source, encoding="utf8", newline="")
        with session.with_lock("first", "retry", 1):
            self.assertTrue(self.lock.exists())
        self.assertFalse(self.lock.exists())

    def test_false_success(self):
        for line in ("", "FREE", "TAKEN first-other · test"):
            result = subprocess.CompletedProcess([], 0, line, "")
            with patch.object(subprocess, "run", return_value=result) as invoke:
                with self.assertRaisesRegex(SystemExit, "cannot acquire"):
                    with session.with_lock("first", "invalid response", 1):
                        self.fail("unconfirmed owner")
                invoke.assert_called_once()

    def test_soul_container_stays_untouched(self):
        root = self.tool.parent
        start = runpy.run_path(str(session.TOOLS / "komp-souls/sentence.py"))["start"]
        start.__globals__["GAME"] = root
        self.tool.write_text("throw Error('EACCES: machine-lock.json')", encoding="utf8")
        files = {"a.utoc", "a.ucas"}
        step = {"FILES": files, "apply": lambda cat, read: []}
        cat = {"profiles": [{"id": "full", "language": "ru", "artifacts": sorted(files)}],
               "artifacts": {name: {"path": name, "sha256": "old"} for name in files}}
        (root / "catalog.json").write_text(json.dumps(cat), encoding="utf8")
        with patch.object(runpy, "run_path", return_value=step), patch.dict(
                start.__globals__, sha=lambda path: "old"), patch.object(start.__globals__["souls"], "RUNS", root):
            with self.assertRaisesRegex(SystemExit, "EACCES: machine-lock.json"):
                start("fixture", None, root, root)
        self.assertFalse((root / "fixture_container").exists())


if __name__ == "__main__":
    unittest.main()
