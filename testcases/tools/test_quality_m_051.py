"""Run R4/R5 on disposable files and a fully local release stub. No owner paths or credentials."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
from types import SimpleNamespace
import unittest

HERE = Path(__file__).resolve().parent


class Scratch(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)


class Recovery(Scratch):
    def setUp(self):
        super().setUp()
        # Substitute the path before PowerShell reads the script. Refuse an unrecognized source.
        body = (HERE / "komp_saves_back.ps1").read_text("utf-8-sig")
        body, count = re.subn(r"(?m)^\$saved=.*$", "$saved=Join-Path $PSScriptRoot 'owner'", body)
        self.assertEqual(count, 1)
        self.assertNotIn("MyDocuments", body)
        self.assertNotIn("My Games", body)
        body = body.replace("Get-Process 'Oblivion*' -ErrorAction SilentlyContinue", "$false")
        body = body.replace("(Get-CimInstance Win32_OperatingSystem).LastBootUpTime", "(Get-Date).AddDays(-1)")
        self.script = self.root / "isolated.ps1"
        self.script.write_text(body, encoding="utf-8-sig")
        self.run_dir = self.root / "run"
        self.saved = self.root / "owner"
        for folder in (self.saved, self.run_dir / "backup", self.run_dir / "after"):
            for leaf in ("SaveGames", "Config/Windows"):
                (folder / leaf).mkdir(parents=True)
        self.slot = self.saved / "SaveGames/0.sav"
        self.extra = self.saved / "SaveGames/new.sav"
        self.previous = self.run_dir / "after/SaveGames/0.sav"
        self.previous.write_bytes(b"earlier")
        records = []
        for i in range(50):
            name = rf"SaveGames\{i}.sav"
            data = str(i).encode()
            (self.run_dir / "backup" / name).write_bytes(data)
            (self.saved / name).write_bytes(data)
            records.append(dict(name=name, hash=hashlib.sha256(data).hexdigest()))
        hashes = self.run_dir / "hashes.json"
        hashes.write_text(json.dumps(records), encoding="utf-8-sig")
        past = time.time() - 3600
        os.utime(hashes, (past, past))
        self.slot.write_bytes(b"trial")
        self.extra.write_bytes(b"extra")
        self.end = self.run_dir / "exit.txt"
        self.end.write_text("exit 0\n", encoding="utf-16")

    def invoke(self, apply=True):
        return subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-File", self.script,
                               "-Run", self.run_dir, *(["-Apply"] if apply else [])], cwd=self.root,
                              capture_output=True, timeout=45)

    def rejected(self):
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertEqual(self.slot.read_bytes(), b"trial")
        self.assertEqual(self.extra.read_bytes(), b"extra")
        self.assertFalse((self.run_dir / "verified.txt").exists())
        self.assertEqual(self.previous.read_bytes(), b"earlier")
        return result.stdout + result.stderr

    def test_completed_and_repeat(self):
        dry = self.invoke(False)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertEqual(self.slot.read_bytes(), b"trial")
        self.assertEqual(self.extra.read_bytes(), b"extra")
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.slot.read_bytes(), b"0")
        self.assertFalse(self.extra.exists())
        self.assertEqual(self.previous.read_bytes(), b"earlier")
        kept = [p.read_bytes() for p in (self.run_dir / "after").rglob("*.sav")]
        self.assertCountEqual(kept, [b"earlier", b"trial", b"extra"])
        self.assertEqual(self.invoke().returncode, 0)

    def test_existing_receipt_is_never_permission_to_replace(self):
        flag = self.run_dir / "verified.txt"
        for text in ("", "verified 50", "verified 99", "not verified 50", "verified 50\nexit 0"):
            flag.write_text(text, encoding="utf-16")
            result = self.invoke()
            self.assertNotEqual(result.returncode, 0, text)
            self.assertEqual(self.slot.read_bytes(), b"trial")
            self.assertEqual(self.extra.read_bytes(), b"extra")
            self.assertEqual(self.previous.read_bytes(), b"earlier")

    def test_repeat_checks_current_and_backup(self):
        self.assertEqual(self.invoke().returncode, 0)
        self.slot.write_bytes(b"later game")
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertEqual(self.slot.read_bytes(), b"later game")
        self.slot.write_bytes(b"0")
        (self.run_dir / "backup/SaveGames/2.sav").write_bytes(b"damaged")
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertEqual(self.slot.read_bytes(), b"0")

    def test_repeat_checks_text_on_clean_files(self):
        self.assertEqual(self.invoke().returncode, 0)
        flag = self.run_dir / "verified.txt"
        for text in ("", "verified 5", "verified 50 extra", "verified 50\nexit 0"):
            flag.write_text(text, encoding="utf-16")
            self.assertNotEqual(self.invoke(False).returncode, 0)
        flag.write_text("verified 50 by komp_saves_back.py\n", encoding="utf-8")
        self.assertEqual(self.invoke(False).returncode, 0)

    def test_same_boot_later_play(self):
        late = time.time() + 180
        os.utime(self.slot, (late, late))
        os.utime(self.extra, (late, late))
        msg = self.rejected()
        self.assertIn(b"0.sav", msg)
        self.assertIn(b"new.sav", msg)

    def test_no_proven_end(self):
        self.end.unlink()
        self.assertIn(b"new.sav", self.rejected())

    def test_corrupt_backup(self):
        (self.run_dir / "backup/SaveGames/0.sav").write_bytes(b"bad")
        self.assertIn(b"backup mismatch", self.rejected())

    def test_bad_end_marker(self):
        self.end.write_text("not an exit receipt", encoding="utf-16")
        self.assertIn(b"new.sav", self.rejected())


class Publisher(Scratch):
    def setUp(self):
        super().setUp()
        patch = self.root / "patch"
        patch.mkdir()
        self.asset = patch / "piece.bin"
        self.asset.write_bytes(b"piece")
        (self.root / "patch.notes.md").write_text("notes", encoding="utf8")
        self.current = {"tag_name": "v1", "draft": True, "id": 13, "body": "notes", "html_url": "fake", "published_at": "today"}
        self.assets = {}
        self.log = []
        self.after_read = None
        self.after_send = None
        self.tag_ref = "refs/tags/v1"
        self.load()

    def load(self, optimized=0):
        source = HERE / "komp043_publish.py"
        self.api = {"__name__": "offline", "__file__": str(source)}
        exec(compile(source.read_text("utf8"), str(source), "exec", optimize=optimized), self.api)
        self.api.update(gh=self.gh, send=self.send, time=SimpleNamespace(time=time.monotonic, sleep=lambda _: None),
                        release=self.release, pictured=lambda _: True, sources=lambda _: True,
                        sp=SimpleNamespace(run=lambda *_a, **_kw: self.fail("unexpected process")))

    def row(self, digest=None):
        return {"name": self.asset.name, "id": 42, "size": self.asset.stat().st_size,
                "digest": digest or self.api["digest"](self.asset), "state": "uploaded",
                "url": "https://api.github.com/repos/fake/assets/42"}

    def gh(self, *args):
        if args == ("auth", "token"):
            return "offline"
        if "DELETE" in args:
            self.log.append("delete")
            self.assets.clear()
        elif "edit" in args:
            self.log.append("edit")
        elif "PATCH" in args:
            self.log.append("publish")
            self.current["draft"] = False
        elif "git/ref/tags" in str(args):
            return json.dumps({"ref": self.tag_ref})
        else:
            self.fail(str(args))
        return ""

    def release(self, tag):
        self.assertEqual(tag, "v1")
        result = dict(self.current), dict(self.assets)
        if self.after_read:
            hook, self.after_read = self.after_read, None
            hook()
        return result

    def send(self, rid, path, token):
        self.assertEqual((rid, path, token), (13, self.asset, "offline"))
        self.log.append("send")
        self.assets[path.name] = self.row()
        if self.after_send:
            hook, self.after_send = self.after_send, None
            hook()
            return False, "lost acknowledgement"
        return True, "stored"

    def run_action(self, action="sync"):
        self.api["main"]("1", action, self.root)

    def refuse(self):
        with self.assertRaises((ValueError, RuntimeError, SystemExit, AssertionError)):
            self.run_action()
        self.assertFalse(set(self.log) & {"delete", "edit", "publish"}, self.log)

    def test_draft_then_publish(self):
        self.assets[self.asset.name] = self.row("wrong")
        self.run_action()
        self.run_action()
        self.run_action("publish")
        self.assertEqual(self.log, ["delete", "send", "edit", "edit", "publish"])

    def test_public_during_retry(self):
        self.after_send = lambda: self.current.update(draft=False)
        self.refuse()
        self.assertEqual(self.log, ["send"])

    def test_replaced_draft_before_delete(self):
        self.assets[self.asset.name] = self.row("wrong")
        self.after_read = lambda: self.current.update(id=14)
        self.refuse()

    def test_new_public_before_prune(self):
        self.assets["old.bin"] = dict(self.row(), name="old.bin")
        self.after_read = lambda: self.current.update(draft=False)
        self.refuse()

    def test_same_digest_on_retry(self):
        self.after_send = lambda: None
        self.run_action()
        self.assertEqual(self.log, ["send", "edit"])

    def test_optimized_public(self):
        self.load(1)
        self.current.update(draft=False)
        self.assets["old.bin"] = dict(self.row(), name="old.bin")
        self.refuse()

    def test_optimized_publish_checks_exact_tag(self):
        self.load(1)
        self.assets[self.asset.name] = self.row()
        self.tag_ref = "refs/tags/other-v1"
        with self.assertRaises(RuntimeError):
            self.run_action("publish")
        self.assertNotIn("publish", self.log)

    def test_prune_checks_each_file(self):
        self.assets = {k: dict(self.row(), name=k) for k in ("old1", "old2")}
        self.after_read = lambda: setattr(self, "after_read", lambda: self.current.update(draft=False))
        with self.assertRaises(RuntimeError):
            self.run_action()
        self.assertEqual(self.log, ["delete"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
