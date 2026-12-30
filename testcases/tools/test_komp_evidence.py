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

    def test_the_player_refuses_a_proven_case(self):
        import play
        e.store("M36", self.old, "r.md", ["Heart"], self.ledger)
        rows = play.parse("case M36 Heart\nnote after")
        for again, done in (("", False), ("another language", True)):
            p = play.Player(type("Cam", (), dict(desk=type("D", (), dict(n=1))))(), None, [], travel=None, log=lambda row: None,
                            pack=self.old, ledger=self.ledger, again=again)
            self.assertIs(p.play(rows), done)


if __name__ == "__main__":
    unittest.main()
