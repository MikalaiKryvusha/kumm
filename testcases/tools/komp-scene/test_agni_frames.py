"""Exercise archive bindings with offline route fixtures and no game client."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import agni_frames as af


def message(i, event, selector, *fields):
    ticket = f"{i:032x}"
    return (i, {"op": "lua", "arg": ["body", ticket+" "+selector]},
            "\t".join(["OK "+event, ticket, *fields, "end"]))


class TextTests(unittest.TestCase):
    def test_plans(self):
        for lang in ("ru", "en"):
            for name, count in zip(af.BRANCHES, (4, 3, 2, 3, 5, 7, 7), strict=True):
                self.assertEqual(len(af.plan(name, lang)), count)
            self.assertIn("6A67.2", af.plan("truth", lang))
            self.assertIn("55E7.2", af.plan("comfort", lang))
            self.assertNotIn("journal", af.plan("control", lang))

    def test_actor_and_duplicate(self):
        b = af.Binding("setup", "ru", 0x6F)
        sample = message(3, "agni", "body 6F004775 0003B302", "body", "6F004775", "0003B302",
                         "22", b.reman, b.search, "150", "200", "12")
        b.consume(*sample)
        self.assertEqual(b.found, {"body": 3})
        with self.assertRaises(ValueError):
            b.consume(*sample)
        for before, after in (("6F004775", "6F004776"), ("0003B302", "000234B7"),
                              ("150", "305"), (b.search, "Talk"), ("end", "partial")):
            b = af.Binding("setup", "ru", 0x6F)
            with self.assertRaises(ValueError):
                b.consume(*sample[:2], sample[2].replace(before, after))
            self.assertFalse(b.found)


class OfflineFixtures(unittest.TestCase):
    def test_recorded_opening_and_foreign_session(self):
        report = af.review("d19ru46b", "opening", "ru")
        self.assertEqual(report["counts"], {"review": 4})
        self.assertEqual([Path(p["path"]).name for p in report["picks"]],
                         ["op028.webp", "0625.webp", "0690.webp", "op040.webp"])
        with self.assertRaises(ValueError):
            af.review("d19ru46b", "opening", "en")
        # A different quest in the same game is no evidence for Agni.
        empty = af.review("d20ru47a", "setup", "ru")
        self.assertEqual(empty["counts"], {"missing": 3})
        self.assertEqual(empty["decoded"], 0)

    def test_changed_dialogue_after_still(self):
        root = Path(".work/coord33/runs/d19ru46b")
        original = af.read
        for name in ("op027.out", "op029.out", "op041.out"):
            with patch.object(af, "read", side_effect=lambda p:
                              "OK changed" if p.name == name else original(p)):
                self.assertIsNone(af.still(root, 39 if name == "op041.out" else 26))

    def test_dialogue_choices_and_journal(self):
        from test_agni_talk import Scene
        for branch in ("truth", "comfort", "control"):
            with tempfile.TemporaryDirectory(dir=HERE) as tmp:
                scene = Scene(Path(tmp), branch, lang="en" if branch == "comfort" else "ru")
                if branch == "control":
                    scene.dialogue.run(lambda review: review["decision"])
                else:
                    scene.finish()
                bound = af.Binding(branch, scene.stand.lang, scene.stand.slot)
                for job in sorted(scene.stand.archive.glob("op*.json")):
                    bound.consume(int(job.stem[2:]), af.read(job), af.read(job.with_suffix(".out")))
                self.assertEqual(set(bound.found), set(bound.expected)-{"speaker"})

    def test_visit_reviews(self):
        from test_agni_visit import simulation
        visit, cam = simulation("take")
        bound = af.Binding("take", "ru", visit.probe.prefix >> 24)
        original = cam.lua
        def replay(body, arg):
            result = original(body, arg)
            bound.consume(len(cam.calls), {"op": "lua", "arg": [body, arg]}, "OK "+result)
            return result
        cam.lua = replay
        seen = visit.start()
        for _ in range(2):
            seen = visit.confirm(seen["decision"])
        self.assertEqual(set(bound.found), {"body", "key", "after"})


if __name__ == "__main__":
    unittest.main()
