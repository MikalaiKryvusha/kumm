"""Exercise retention and interrupted publication on scratch data. No installation access."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_settings_backup as b


class Backups(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=b.ROOT / ".work/tmp")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.saved, self.game, self.store = (self.root / n for n in ("Saved", "Game", "keep"))
        self.slot = self.saved / b.SETTINGS
        self.slot.parent.mkdir(parents=True)
        self.slot.write_bytes(b"first")
        self.ini = self.saved / "Config/Windows/GameUserSettings.ini"
        self.ini.parent.mkdir(parents=True)
        self.ini.write_bytes(b"settings")
        (self.saved / "SaveGames/character.sav").write_bytes(b"outside")
        mod = b.WIN + "MSPR/config/nested/kept.ini"
        (self.game / mod).parent.mkdir(parents=True)
        (self.game / mod).write_bytes(b"mod")
        receipt = self.game / ".komp/installation.json"
        receipt.parent.mkdir()
        receipt.write_text(json.dumps(dict(files=[dict(path=mod)], recipeId="a" * 64)), "utf8")
        self.read = lambda: b.snapshot(self.saved, self.game)
        self.guard = lambda: None
        self.a, self.b = (self.store / n for n in b.SLOTS)

    def capture(self):
        return b.retain(self.store, self.read, self.guard, True)

    def test_roundtrip(self):
        self.assertEqual(self.capture(), (3, 11))
        state = self.read()
        self.assertEqual(len(state[0]["owned"]), 1)
        self.assertEqual(b.values(self.a), state)
        self.assertEqual(b.values(self.b), state)
        self.assertFalse(self.a.samefile(self.b))
        self.assertEqual(b.stage(self.a, self.root / "staged"), 3)
        with self.assertRaises(FileExistsError):
            b.stage(self.a, self.root / "staged")
        self.slot.write_bytes(b"new")
        with self.assertRaises(ValueError):
            b.retain(self.store, self.read, self.guard, False)
        self.capture()
        self.capture()
        self.assertEqual(b.values(self.a), self.read())
        self.assertEqual(b.values(self.b), state)

    def test_new_recipe_requires_verified_capture_even_if_settings_match(self):
        """A recipe transition must preserve the matching pre-switch archive."""
        self.capture()
        before = b.values(self.a)
        path = self.game / ".komp/installation.json"
        receipt = json.loads(path.read_bytes())
        receipt["recipeId"] = "b" * 64
        path.write_text(json.dumps(receipt), "utf8")
        after = self.read()
        self.assertEqual(before[1], after[1])
        self.assertEqual({**before[0], "recipe": receipt["recipeId"]}, after[0])
        with self.assertRaisesRegex(ValueError, "current settings differ from backup"):
            b.retain(self.store, self.read, self.guard, False)
        self.assertEqual(b.values(self.a), before)
        self.assertEqual(b.values(self.b), before)
        self.capture()
        b.retain(self.store, self.read, self.guard, False)
        self.capture()
        self.assertEqual(b.values(self.a), after)
        self.assertEqual(b.values(self.b), before)

    def test_cut(self):
        self.capture()
        previous = self.read()
        self.ini.write_bytes(b"new")
        replace = b.os.replace
        def fail(src, dest):
            if dest == self.a:
                raise OSError("cut")
            replace(src, dest)
        with patch.object(b.os, "replace", fail), self.assertRaises(OSError):
            self.capture()
        self.assertEqual(b.values(self.a), previous)
        self.assertEqual(b.values(self.b), previous)
        self.capture()
        self.assertEqual(b.values(self.a), self.read())

    def test_foreign(self):
        self.store.mkdir()
        self.a.write_bytes(b"foreign")
        with self.assertRaises(zipfile.BadZipFile):
            self.capture()
        self.assertEqual(self.a.read_bytes(), b"foreign")

    def test_changed_during_copy(self):
        with patch.object(self, "guard", side_effect=[None, ValueError("lost lease")]):
            with self.assertRaises(ValueError):
                self.capture()
        self.assertFalse(self.a.exists())
        self.ini.unlink()
        with self.assertRaises(ValueError):
            self.capture()

    def test_idle(self):
        lease = type("Lease", (), dict(returncode=3, stdout=b"BUSY kumm-fixture test"))
        with patch.object(b.subprocess, "run", return_value=lease), patch.object(b, "GAME", self.game), \
                patch.object(b, "ROOT", self.root):
            for name in ("OblivionRemastered-Win64-Shipping.exe", "KrinikOblivionLauncher.exe", "test"):
                row = f'"{name}","123","Console","1","12 K"\r\n'.encode()
                with patch.object(b.subprocess, "check_output", return_value=row):
                    if name == "test":
                        self.assertEqual(b.idle("kumm-fixture"), lease.stdout)
                    else:
                        with self.assertRaises(ValueError):
                            b.idle("kumm-fixture")
            with self.assertRaises(ValueError):
                b.idle("kumm-wrong")
            (self.game / ".komp/restore.pending.json").touch()
            with self.assertRaises(ValueError):
                b.idle("kumm-fixture")


if __name__ == "__main__":
    unittest.main(verbosity=2)
