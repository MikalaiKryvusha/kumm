"""Private release-page checks. All quality declarations here are simulated controls."""
from hashlib import sha256
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import cv2 as cv

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_frames as rf


RUN = "d20ru47a"
ROOT = rf.series.RUNS / RUN


def proof(run=RUN):
    labels = rf.read(rf.series.RUNS/run/"labels_approved.json")
    return dict(run=run, session=labels["boot"], receipt=labels["receipt"], profile="full",
                language="ru", owner_graphics=True, diagnostic=False)


class ReleaseFrames(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.points, cls.targets = rf.matrix()
        cls.report = rf.series.Reviewer("d20").review(ROOT, rf.series.FRAMES/RUN)

    def select(self, quality):
        with patch.object(rf.series.Reviewer, "review", return_value=self.report):
            return rf.select(RUN, self.points, self.targets, quality)

    def test_matrix_languages_and_no_shared_control(self):
        self.assertEqual(len(self.points), 13)
        self.assertEqual(self.targets["6F002138"], 36)
        self.assertEqual(self.targets["6E004F47"], 37)
        self.assertNotIn("0003566E", self.targets)
        self.assertEqual(rf.identity(rf.series.RUNS/"d19en46c", {}), ("d19", "en"))
        with self.assertRaises(ValueError):
            rf.language("OK F38|one|labels|ru|Load|New",
                        "OK F38|two|dialog|Are you sure you want to load this game?")
        for key in ("run", "receipt", "session", "profile", "language"):
            with self.assertRaises(ValueError):
                self.select(dict(proof(), **{key: "wrong"}))

    def test_owner_settings_and_two_live_flags(self):
        self.assertTrue(rf.ray_check(ROOT, 1))
        self.assertFalse(rf.ray_check(ROOT, 2))
        controls = self.select({})
        self.assertEqual([Path(c["source"]).stem for c in controls], ["0225", "0230", "0217"])
        self.assertTrue(all(c["reason"] for c in controls))
        regular = self.select(proof())
        self.assertTrue(all(c["reason"] for c in regular))
        self.assertEqual(rf.quality(proof(), True, False, False), "")
        for bad in (dict(proof(), ray_op=2), dict(proof(), owner_graphics=False),
                    dict(proof(), diagnostic=True)):
            self.assertTrue(all(c["reason"] for c in self.select(bad)))
        self.assertTrue(rf.quality(proof(), True, True, False))

    def test_local_links_and_escaping(self):
        cards = self.select(proof())
        cards[0]["reason"] = ""
        cards[0]["title"] = "Example <tag> & quote"
        page = rf.render(self.points, cards)
        self.assertEqual(page.count("<img "), 3)
        self.assertEqual(page.count('type="checkbox"'), 1)
        self.assertIn("&lt;tag&gt; &amp;", page)
        self.assertNotIn("base64", page)
        self.assertNotIn("https:", page)
        self.assertNotIn('href="#p36en"', page)
        for card in cards:
            self.assertIn(Path(card["source"]).resolve().as_uri(), page)

    def test_pinned_release_and_specific_language(self):
        scan = rf.release_gaps.scan()
        self.assertEqual((scan["items"], scan["linked"], scan["unused"]), (76, 31, []))
        self.assertEqual(scan["missing"], {"ru": 14, "en": 19})
        self.assertEqual(scan["moving"], ["en", "ru"])
        gaps = scan["gaps"]
        self.assertEqual(len(rf.release_gaps.tsv(gaps).splitlines()), 34)
        item = rf.gap_for(55, "ru", 37, gaps)
        self.assertEqual(item["destination"], "stronghold.webp")
        for mismatch in (("en", 37), ("ru", 36)):
            with self.assertRaises(ValueError):
                rf.gap_for(55, *mismatch, gaps)
        cards = self.select({})
        page = rf.render(self.points, cards, gaps)
        self.assertNotIn('href="#slot', page)
        synthetic = dict(cards[0], reason="", point=37, line=55)
        self.assertIn('href="#slot55"', rf.render(self.points, [synthetic], gaps))
        self.assertNotIn('href="#slot55"', rf.render(self.points, [dict(synthetic, lang="en")], gaps))

    def test_mark_binding_and_window(self):
        mark = dict(point=36, title="Проверка сундука", op=9, frame="0225.webp",
                    reply_sha256=sha256((ROOT/"op009.out").read_bytes()).hexdigest())
        with self.assertRaises(ValueError):
            self.select(dict(proof(), marks=[mark]))
        with patch.object(self, "report", {"picks": []}):
            self.assertEqual(self.select(dict(proof(), marks=[mark]))[0]["point"], 36)
            for key, wrong in (("point", 999), ("frame", "0230.webp"),
                               ("frame", "../0225.webp"), ("reply_sha256", "0"*64)):
                with self.assertRaises(ValueError):
                    self.select(dict(proof(), marks=[dict(mark, **{key: wrong})]))
            with self.assertRaises(ValueError):
                self.select(dict(proof(), marks=[mark, mark]))


if __name__ == "__main__":
    cv.setNumThreads(1)
    unittest.main()
