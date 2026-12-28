"""Regression checks for bug 324. All writes stay in a disposable tree."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_restore as restore


def snapshot(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


class Recovery(unittest.TestCase):
    def setUp(self):
        scratch = HERE / "recovery9"
        scratch.mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.game = self.root / "game"
        self.receipt = self.game / ".komp/installation.json"
        self.receipt.parent.mkdir(parents=True)
        self.pack = self.root / "pack"
        (self.pack / "payload").mkdir(parents=True)
        self.current = self.root / "current"
        self.current.mkdir()
        catalogues, hashes = [], []
        for folder, receipt, entries in (
            (self.game, self.receipt, {"shared": b"old", "removed": b"removed"}),
            (self.pack, self.root / "saved.json", {"shared": b"new", "added": b"added"}),
        ):
            files = []
            for name, data in entries.items():
                source = folder / name
                source.write_bytes(data)
                digest = restore.digest(source)
                files.append(dict(path=name, sha256=digest, bytes=len(data), original=None, writeTime=639000000000000000))
                if folder == self.pack:
                    source.rename(folder / "payload" / digest)
            catalog = (self.pack if folder == self.pack else self.current) / "catalog.json"
            profile = dict(id="full", language="ru", voice="original", artifacts=list(entries))
            artifacts = {f["path"]: dict(f, source="payload/" + f["sha256"], size=f["bytes"]) for f in files}
            catalog.write_text(json.dumps(dict(release="test", profiles=[profile], artifacts=artifacts,
                                               gameVersion="test", executableSha256="a"*64)))
            catalogues.append(restore.digest(catalog))
            launch = dict(entry="OblivionRemastered.exe", fingerprint="a"*64, launchArguments=[],
                          shippingSize=100, shippingWriteTime=639000000000000000)
            receipt.write_text(json.dumps(dict(version="test", recipeId=catalogues[-1], files=files, profile="full",
                                               language="ru", voice="original", launch=launch, targetGame="test")))
            hashes.append(restore.digest(receipt))
        self.pins = restore.Pins(self.current, *catalogues, *hashes)
        proc = SimpleNamespace(run=lambda *a, **k: SimpleNamespace(stdout=b"System"))
        changes = patch.multiple(restore, GAME=self.game, RECEIPT=self.receipt, subprocess=proc, lease=lambda: None)
        changes.start()
        self.addCleanup(changes.stop)

    def change(self, backup):
        with redirect_stdout(StringIO()):
            restore.main(self.pack, self.root / "saved.json", self.root / backup, self.pins)

    def test_foreign_staging(self):
        for slot in (self.game / "shared.restore", self.game / "removed.restore",
                     self.game / "added.restore", self.receipt.with_suffix(".restore")):
            with self.subTest(slot=slot.name):
                slot.write_bytes(b"pending")
                before = snapshot(self.game)
                with self.assertRaises(FileExistsError):
                    self.change("blocked")
                self.assertEqual(snapshot(self.game), before)
                self.assertFalse((self.root / "blocked").exists())
                slot.unlink()

    def test_failure_and_retry(self):
        replace = os.replace
        before = snapshot(self.game)
        for target in (self.game / "shared", self.game / "added", self.receipt):
            for after in (False, True):
                hit = []

                def interrupt(src, dst):
                    if dst != target or hit:
                        return replace(src, dst)
                    hit.append(dst)
                    if after:
                        replace(src, dst)
                    raise OSError("interrupted")

                with self.subTest(target=target.name, after=after), patch.object(os, "replace", interrupt):
                    with self.assertRaisesRegex(OSError, "interrupted"):
                        self.change(f"{target.name}-{after}")
                    self.assertEqual(hit, [target])
                    self.assertEqual(snapshot(self.game), before)
                    self.assertFalse(list(self.game.rglob("*.restore")))
        self.change("retry")
        self.assertEqual((self.game / "shared").read_bytes(), b"new")
        self.assertEqual((self.game / "added").read_bytes(), b"added")
        self.assertFalse((self.game / "removed").exists())
        for row in json.loads(self.receipt.read_bytes())["files"]:
            self.assertEqual(restore.digest(self.game / row["path"]), row["sha256"])

    def test_second_failure_does_not_skip_other_files(self):
        replace = os.replace
        errors = []
        before = snapshot(self.game)

        def interrupt(src, dst):
            if dst == self.receipt and not errors:
                errors.append("apply")
                raise OSError("apply")
            if dst == self.game / "shared" and errors == ["apply"]:
                errors.append("recovery")
                raise PermissionError("recovery")
            return replace(src, dst)

        with patch.object(os, "replace", interrupt), self.assertRaises(ExceptionGroup) as raised:
            self.change("prior")
        self.assertEqual(errors, ["apply", "recovery"])
        self.assertIn("apply", str(raised.exception.__cause__))
        self.assertIn("recovery", str(raised.exception.exceptions[0]))
        self.assertEqual((self.game / "removed").read_bytes(), b"removed")
        self.assertFalse((self.game / "added").exists())
        self.assertEqual((self.root / "prior/files/shared").read_bytes(), b"old")
        with self.assertRaises((AssertionError, OSError)):
            self.change("blocked")
        restore.put(self.root / "prior/files/shared", self.game / "shared", rollback=True)
        with self.assertRaises(FileExistsError):
            self.change("still_blocked")
        marker = self.receipt.with_name("restore.pending.json")
        self.assertEqual(Path(json.loads(marker.read_bytes())["backup"]), self.root / "prior")
        # Simulate explicit operator reconciliation. Validate every original byte first.
        self.assertEqual({k:v for k,v in snapshot(self.game).items() if k != marker.relative_to(self.game)}, before)
        marker.unlink()
        self.assertEqual(snapshot(self.game), before)
        self.change("clean")


class FixedReadiness(unittest.TestCase):
    def test_loading_and_stop(self):
        live = SimpleNamespace(Live=lambda folder: self, scene=None)
        with patch.dict(sys.modules, komp_live=live), patch.object(sys, "path", sys.path.copy()):
            probe = runpy.run_path(str(HERE / "komp_enter.py"))["in_world"]
        for value in (RuntimeError("NO_REPLY"), SystemExit("lost"), AssertionError("different game"),
                      "OK loading", "OK ready", "OK ambiguous controller", "OK ", "REJECTED"):
            with self.subTest(value=value):
                calls = []

                def answer(*args):
                    calls.append(args)
                    if isinstance(value, BaseException):
                        raise value
                    return value

                self.lua = self.ready = answer
                if value in ("OK loading", "OK ready"):
                    self.assertEqual(probe(None), value == "OK ready")
                else:
                    with self.assertRaises(type(value) if isinstance(value, BaseException) else RuntimeError):
                        probe(None)
                self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
