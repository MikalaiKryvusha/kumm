"""A pass holds on the same files, opens on changed ones, and the general player refuses to repeat a proven case."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE/"komp-scene")]
import komp_evidence as e


def pack(folder, name, **files):
    at = Path(folder)/name
    at.mkdir()
    (at/"catalog.json").write_text(json.dumps(dict(artifacts={str(i): dict(path="Data/" + k.replace("_", "."), sha256=v * 64)
                                                              for i, (k, v) in enumerate(files.items())})), "utf8")
    return at


class Cases(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=HERE.parents[1]/".work/tmp")
        self.addCleanup(self.tmp.cleanup)
        self.ledger = Path(self.tmp.name)/"ledger.json"
        self.old = pack(self.tmp.name, "d1", Heart_esp="a", Water_esp="b")

    def test_same_files_hold_in_a_new_build(self):
        e.store("M36", self.old, "r.md", ["Heart"], self.ledger)
        new = pack(self.tmp.name, "d2", Heart_esp="a", Water_esp="c")
        self.assertEqual(e.state("M36", new, self.ledger)[0], "holds")

    def test_a_changed_file_opens_only_its_case(self):
        e.store("M36", self.old, "r.md", ["Heart"], self.ledger)
        e.store("M30", self.old, "r.md", ["Water"], self.ledger)
        new = pack(self.tmp.name, "d2", Heart_esp="a", Water_esp="c")
        self.assertEqual(e.state("M30", new, self.ledger), ("changed", "Water.esp"))
        self.assertEqual(e.state("M36", new, self.ledger)[0], "holds")

    def test_a_new_file_of_the_mod_opens_it_too(self):
        e.store("M36", self.old, "r.md", ["Heart"], self.ledger)
        new = pack(self.tmp.name, "d2", Heart_esp="a", Heart_pak="d", Water_esp="b")
        self.assertEqual(e.state("M36", new, self.ledger)[0], "changed")

    def test_unknown_case_and_name(self):
        self.assertEqual(e.state("M99", self.old, self.ledger)[0], "open")
        with self.assertRaises(ValueError):
            e.store("M36", self.old, "r.md", ["Hart"], self.ledger)
        self.assertFalse(self.ledger.exists())

    def test_a_picture_waits_for_an_eye(self):
        e.store("M30", self.old, "r.md", ["Water"], self.ledger, ["crab.webp"])
        self.assertEqual(e.state("M30", self.old, self.ledger), ("look", "nobody has looked at crab.webp"))
        with self.assertRaises(ValueError):
            e.seen("M30", "ok", self.ledger)
        e.seen("M30", "a crab at the shore", self.ledger)
        self.assertEqual(e.state("M30", self.old, self.ledger)[0], "holds")
        self.assertEqual(e.state("M30", pack(self.tmp.name, "d2", Water_esp="c"), self.ledger)[0], "changed")

    def test_the_player_hands_its_pictures_over(self):
        import play
        p = play.Player(type("Cam", (), dict(desk=type("D", (), dict(n=1))))(), None, [], travel=None, log=lambda row: None,
                        pack=self.old, ledger=self.ledger, folder=Path(self.tmp.name))
        p.do_view = lambda rest: p.look.append(rest + ".webp")
        self.assertTrue(p.play(play.parse("case M30 Water\nview crab\ncase M36 Heart\nnote words only")))
        self.assertEqual(e.state("M30", self.old, self.ledger)[0], "look")
        self.assertEqual(e.state("M36", self.old, self.ledger)[0], "holds")

    def test_skip_middle_and_keep_prior(self):
        import play
        e.store("B", self.old, "r.md", ["Heart"], self.ledger)
        rows = play.parse("case A Heart\nnote a\ncase B Heart\nnote b\ncase C Water\nnote c")
        calls = []
        p = play.Player(type("Cam", (), dict(desk=type("D", (), dict(n=1))))(), None, [], travel=None,
                        log=lambda row: None, pack=self.old, ledger=self.ledger, folder=Path(self.tmp.name))
        p.do_note = calls.append
        self.assertTrue(p.play(rows))
        self.assertEqual(calls, ["a", "c"])
        self.assertEqual(set(e.load(self.ledger)), {"A", "B", "C"})
        self.assertEqual(e.load(self.ledger)["B"]["report"], "r.md")
        p.again = "independent negative test"
        self.assertTrue(p.play(rows))
        self.assertEqual(calls[-3:], ["a", "b", "c"])

    def test_variants(self):
        ru = ("full", "ru", "SynthVoiceRu")
        en = ("full", "en", "SynthVoiceRu")
        path = self.old/"catalog.json"
        data = json.loads(path.read_bytes())
        data["profiles"] = [dict(id="full", language=lang, voice=ru[2], artifacts=["0"]) for lang in ("ru", "en")]
        path.write_text(json.dumps(data))
        e.store("A", self.old, "ru.md", ["Heart"], self.ledger, profile=ru)
        for other in (en, ("fixed", *ru[1:]), (*ru[:2], "original")):
            self.assertEqual(e.state("A", self.old, self.ledger, other)[0], "open")
        e.store("A", self.old, "en.md", ["Heart"], self.ledger, profile=en)
        self.assertIn("ru.md", e.state("A", self.old, self.ledger, ru)[1])
        self.assertIn("en.md", e.state("A", self.old, self.ledger, en)[1])

    def test_publication_interrupted(self):
        from unittest.mock import patch
        e.store("A", self.old, "r", ["Heart"], self.ledger)
        prior = self.ledger.read_bytes()
        with patch.object(e.os, "replace", side_effect=OSError("disk")), self.assertRaises(OSError):
            e.store("B", self.old, "r", ["Water"], self.ledger)
        self.assertEqual(self.ledger.read_bytes(), prior)
        e.store("B", self.old, "r", ["Water"], self.ledger)
        self.assertEqual(set(e.load(self.ledger)), {"A", "B"})

    def test_two_writers(self):
        import subprocess
        code = ("from pathlib import Path\nimport sys\nsys.path.insert(0,sys.argv[1])\n"
                "import komp_evidence as e\nfor i in range(40):\n"
                " e.store(sys.argv[4]+str(i),Path(sys.argv[2]),'r',['Heart'],Path(sys.argv[3]))")
        children = [subprocess.Popen([sys.executable, "-B", "-I", "-c", code, str(HERE),
                                     str(self.old), str(self.ledger), who]) for who in ("A", "B")]
        self.assertEqual([p.wait(timeout=20) for p in children], [0, 0])
        self.assertEqual(len(e.load(self.ledger)), 80)

    def test_removed(self):
        e.store("M36", self.old, "r", ["Heart"], self.ledger)
        new = pack(self.tmp.name, "d2", Water_esp="b")
        self.assertEqual(e.state("M36", new, self.ledger)[0], "changed")

    def test_missing_files_or_steps(self):
        import play
        with self.assertRaises(ValueError):
            e.store("A", self.old, "r", [], self.ledger)
        for data in ("case A", "case A Heart", "case A Heart\ncase B Water\nnote b"):
            p = play.Player(type("Cam", (), dict(desk=type("D", (), dict(n=1))))(), None, [], travel=None,
                            log=lambda row: None, pack=self.old, ledger=self.ledger, folder=Path(self.tmp.name))
            self.assertFalse(p.play(play.parse(data)))
            self.assertFalse(self.ledger.exists())

    def test_text_inputs(self):
        paths = list((HERE/"komp-scene/plays").glob("*.play"))
        self.assertTrue(paths)
        for path in paths:
            for line in path.read_text("utf8").splitlines():
                if line.startswith("case "):
                    self.assertIn("MagicLoader_P.", line.split(), path.name)
                    self.assertIn("ML_LocRes_P.", line.split(), path.name)


if __name__ == "__main__":
    unittest.main()
