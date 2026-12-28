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
        # Windows PowerShell must load its own Get-FileHash even under a pwsh parent.
        env = {k: v for k, v in os.environ.items() if k.lower() != "psmodulepath"}
        return subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-File", self.script,
                               "-Run", self.run_dir, *(["-Apply"] if apply else [])], cwd=self.root,
                              env=env, capture_output=True, timeout=45)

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

    def hidden(self, p, on):
        import ctypes
        attr = ctypes.windll.kernel32.GetFileAttributesW(str(p))
        self.assertNotEqual(attr, -1)
        self.assertTrue(ctypes.windll.kernel32.SetFileAttributesW(str(p), attr | 2 if on else attr & ~2))

    def snapshot(self):
        return {p.relative_to(self.root): (p.read_bytes(), p.stat().st_mtime_ns) if p.is_file() else None
                for p in self.root.rglob("*")}

    def refused_before_writes(self):
        before = self.snapshot()
        for apply in (False, True):
            result = self.invoke(apply)
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertEqual(self.snapshot(), before)

    def missing_setting(self):
        name = Path("Config/Windows/private/nested/missing.ini")
        backup = self.run_dir / "backup"
        (backup / name).parent.mkdir(parents=True)
        (backup / "SaveGames/2.sav").rename(backup / name)
        (self.saved / "SaveGames/2.sav").unlink()
        manifest = self.run_dir / "hashes.json"
        rows = json.loads(manifest.read_text("utf-8-sig"))
        rows[2]["name"] = str(name)
        manifest.write_text(json.dumps(rows), "utf-8-sig")
        self.end.write_text("exit 0\n", "utf-16")
        return self.saved / name

    def test_missing_below_hidden_parent(self):
        setting = self.missing_setting()
        folder = setting.parent.parent
        folder.mkdir()
        self.hidden(folder, True)
        try:
            self.refused_before_writes()
        finally:
            self.hidden(folder, False)
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(setting.read_bytes(), b"2")
        before = self.snapshot()
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(self.snapshot(), before)

    def test_directory_at_file(self):
        self.missing_setting().mkdir(parents=True)
        self.refused_before_writes()

    def test_hidden_source_for_missing_target(self):
        target = self.missing_setting()
        source = self.run_dir / "backup" / target.relative_to(self.saved)
        for item in (source, source.parent.parent):
            self.hidden(item, True)
            try:
                self.refused_before_writes()
            finally:
                self.hidden(item, False)
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(target.read_bytes(), b"2")
        # A read-only comparison still permits identical hidden contents.
        self.hidden(source, True)
        try:
            before = self.snapshot()
            self.assertEqual(self.invoke().returncode, 0)
            self.assertEqual(before, self.snapshot())
        finally:
            self.hidden(source, False)

    def test_file_at_parent(self):
        self.missing_setting().parent.parent.write_bytes(b"occupied")
        self.end.write_text("exit 0\n", "utf-16")
        self.refused_before_writes()

    def test_digest_must_be_scalar(self):
        manifest = self.run_dir / "hashes.json"
        rows = json.loads(manifest.read_text("utf-8-sig"))
        rows[2]["hash"] = [rows[2]["hash"]]
        manifest.write_text(json.dumps(rows), "utf-8-sig")
        self.end.write_text("exit 0\n", "utf-16")
        self.refused_before_writes()

    def test_single_row_cannot_supply_a_count(self):
        manifest = self.run_dir / "hashes.json"
        row = json.loads(manifest.read_text("utf-8-sig"))[0]
        for i in range(1, 50):
            (self.run_dir / f"backup/SaveGames/{i}.sav").unlink()
        manifest.write_text(json.dumps(dict(row, Count=50)), "utf-8-sig")
        self.end.write_text("exit 0\n", "utf-16")
        self.refused_before_writes()

    def test_hard_link_to_unrelated_file(self):
        sibling = self.saved / "Config/other.txt"
        os.link(self.slot, sibling)
        self.end.write_text("exit 0\n", "utf-16")
        self.refused_before_writes()
        self.assertEqual(sibling.read_bytes(), b"trial")

    def test_hidden_root(self):
        self.hidden(self.saved, True)
        try:
            self.refused_before_writes()
        finally:
            self.hidden(self.saved, False)

    def after_preservation(self, action):
        # Inject a real filesystem change after the final archive copy. No
        # control logic or PowerShell file command is replaced by this probe.
        original = self.script.read_text("utf-8-sig")
        edge = "\nAssert-GameClosed\nAssert-RecoveryPlan\n"
        self.assertEqual(original.count(edge), 1)
        self.script.write_text(original.replace(edge, "\n" + action + edge), "utf-8-sig")
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertEqual(self.slot.read_bytes(), b"trial")
        self.assertEqual(self.extra.read_bytes(), b"extra")
        self.assertFalse((self.run_dir / "verified.txt").exists())
        self.assertEqual(self.previous.read_bytes(), b"earlier")
        self.assertEqual(len(list((self.run_dir / "after").rglob("*.sav"))), 3)

    def test_backup_changes_after_preservation(self):
        self.after_preservation('Set-Content -LiteralPath "$t/backup/SaveGames/0.sav" -Value damaged')

    def test_newer_identical_slot_after_preservation(self):
        self.after_preservation('(Get-Item "$saved/SaveGames/0.sav").LastWriteTimeUtc = [DateTime]::UtcNow.AddMinutes(2)')

    def test_extra_guarded_files(self):
        hidden = self.hidden
        # No receipt: a regular file beneath a hidden directory must also
        # stop before preservation begins, even with a valid exit record.
        branch = self.saved / "Config/Windows/private"
        branch.mkdir()
        (branch / "unknown.ini").write_bytes(b"untouched")
        hidden(branch, True)
        try:
            self.end.write_text("exit 0\n", encoding="utf-16")
            self.rejected()
            self.assertEqual(list((self.run_dir / "after").rglob("*.*")), [self.previous])
            self.assertEqual((branch / "unknown.ini").read_bytes(), b"untouched")
        finally:
            hidden(branch, False)
            (branch / "unknown.ini").unlink()
        # An invalid backup must stop before any outgoing file or receipt is written.
        extra = self.run_dir / "backup/SaveGames/unknown.sav"
        extra.write_bytes(b"unknown")
        hidden(extra, True)
        try:
            self.rejected()
            self.assertEqual(list((self.run_dir / "after").rglob("*.sav")), [self.previous])
        finally:
            hidden(extra, False)
            extra.unlink()
        self.assertEqual(self.invoke().returncode, 0)
        receipt = self.run_dir / "verified.txt"
        before = receipt.read_bytes()
        for root in (self.saved, self.run_dir / "backup"):
            for branch in ("SaveGames", "Config/Windows"):
                folder = root / branch / "nested"
                folder.mkdir()
                probe = folder / "foreign.dat"
                probe.write_bytes(b"stay")
                for mark in (None, probe, folder):
                    if mark:
                        hidden(mark, True)
                    try:
                        self.assertNotEqual(self.invoke().returncode, 0)
                        self.assertEqual(probe.read_bytes(), b"stay")
                        self.assertEqual(receipt.read_bytes(), before)
                    finally:
                        if mark:
                            hidden(mark, False)
                probe.unlink()
        (self.saved / "Config/other.txt").write_bytes(b"outside")
        self.assertEqual(self.invoke().returncode, 0)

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
