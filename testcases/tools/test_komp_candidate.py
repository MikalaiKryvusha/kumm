"""Exercise the actual standalone publisher on a tiny eight-profile fixture."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_candidate as candidate


def digest(body):
    return hashlib.sha256(body).hexdigest()


class Staging(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.v = v = candidate.Version("0.6.0")
        v.before = [self.root / "Krinik_Oblivion_Mod_Pack_0_5_0"]
        self.old = v.before[0]
        self.old.mkdir()
        (self.old / "payload").mkdir()
        old = self.catalog(self.old, "0.5.0")
        self.feed = self.root / "feed.json"
        self.cache = self.root / "cache"
        self.cache.mkdir()
        self.shelf(old)
        v.out = self.root / "candidate"
        v.pack = v.out / v.folder
        (v.pack / "payload").mkdir(parents=True)
        self.catalog(v.pack, v.number)

    def catalog(self, directory, version):
        # The real release note supplies the same executable fingerprint.
        cat = json.loads((self.v.base / "catalog.json").read_bytes())
        cat["configEdits"] = []
        cat["artifacts"] = {}
        for name, body in (("common.txt", b"unchanged"), ("setting.txt", version.encode()),
                           (f"Krinik_Oblivion_Mod_Pack_{version}_guide.pdf", b"guide" + version.encode())):
            path = "payload/" + digest(body)
            (directory / path).write_bytes(body)
            cat["artifacts"][name] = dict(source=path, path="KrinikOblivionModPack/" + name,
                                           sha256=digest(body), size=len(body))
        for p in cat["profiles"] + cat["voiceVariants"]:
            p["artifacts"] = list(cat["artifacts"])
            p["launch"] = "OblivionRemastered.exe"
        cat["release"] = version
        raw = json.dumps(cat).encode()
        (directory / "catalog.json").write_bytes(raw)
        return raw

    def shelf(self, catalog):
        files = [dict(path="catalog.json", sha256=digest(catalog), size=len(catalog), asset="old-catalog")]
        for path in (self.old / "payload").iterdir():
            files.append(dict(path="payload/" + path.name, sha256=path.name, size=path.stat().st_size, asset=path.name))
        raw = json.dumps(dict(format=1, tag="v0.5.0", version="0.5.0", files=files, groups=[])).encode()
        (self.cache / (digest(raw)[:16] + "-manifest.json")).write_bytes(raw)
        asset = dict(name="manifest.json", digest="sha256:" + digest(raw), size=len(raw))
        self.feed.write_text(json.dumps([dict(tag_name="v0.5.0", assets=[asset])]), "utf8")

    def test_published_base_and_retry(self):
        v = self.v
        self.shelf(b"wrong catalog")
        with self.assertRaisesRegex(ValueError, "comparison pack"):
            candidate.previous_manifest(v, self.feed, self.cache)
        self.assertFalse((v.out / "previous.json").exists())
        self.shelf((self.old / "catalog.json").read_bytes())
        checks = candidate.Checks(v)
        candidate.stage_release(v, checks, self.feed, self.cache)
        self.assertFalse(checks.red, checks.red)
        stage = v.out / "stage"
        manifest = json.loads((stage / "manifest.json").read_bytes())
        self.assertEqual(manifest["format"], 1)
        self.assertFalse({"base", "sources"} & manifest.keys())
        self.assertEqual(len(manifest["groups"]), 3)
        self.assertFalse(candidate.whole_release("0.6.1"))
        cmd = [*candidate.PY, candidate.TOOLS / "komp_update_weight.py", self.old, v.pack, stage]
        # Exchanging a ZIP member between reuse classes must be detected.
        victim = next(row for row in manifest["files"] if row["sha256"] == digest(b"unchanged"))
        other = next(row for row in manifest["files"] if row["sha256"] == digest(b"0.6.0"))
        original_group = victim["group"]
        victim["group"] = other["group"]
        (stage / "manifest.json").write_text(json.dumps(manifest), "utf8")
        result = subprocess.run([*cmd, "--check-reuse"], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"Mixed release groups", result.stderr)
        # Keep the older cumulative inventory entry point working.
        victim["group"] = original_group
        manifest["format"] = 3
        (stage / "manifest.json").unlink()
        (stage / "cumulative.json").write_text(json.dumps(manifest), "utf8")
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
