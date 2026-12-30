"""Bounded visual replay checks. No live desktop or file changes to the archive."""
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

import cv2 as cv

sys.path.insert(0, str(Path(__file__).resolve().parent))
import visual_series as series
from game_route import _QUEST, _TARGET
from test_game_route import Camera, QuestCamera


ROOT = series.RUNS/"d19ru47a"
FRAMES = series.FRAMES/ROOT.name


class ResponseTests(unittest.TestCase):
    def setUp(self):
        self.tracker = series.Responses()

    def replay(self, camera, number, body, selector, mutate=lambda r: r):
        arg = f"{number:032x} {selector}"
        job = dict(op="lua", arg=[body, arg])
        reply = "OK " + camera.lua(body, arg)
        return self.tracker.parse(f"op{number:03}", job, mutate(reply))

    def test_target_identity_reticle_and_binding(self):
        self.assertEqual(self.replay(Camera(25), 1, _TARGET, "6F002138")[0], "locked")
        self.assertEqual(self.replay(Camera(29), 2, _TARGET, "6F00303A")[0], "raised")
        self.assertFalse(self.tracker.issues)
        self.assertEqual(self.replay(Camera(25, 13), 3, _TARGET, "6F002138")[0], "focus")
        self.assertEqual(self.replay(Camera(29, fault="unknown"), 4, _TARGET, "6F00303A")[0], "focus")
        self.assertIsNone(self.replay(Camera(25), 5, _TARGET, "6F002138", lambda s: s[:-3]))
        self.assertIsNone(self.replay(Camera(25), 1, _TARGET, "6F002138"))
        self.assertEqual(len(self.tracker.issues), 4)

    def test_quest_bound_submission_then_disappearance(self):
        cam = QuestCamera()
        self.assertEqual(self.replay(cam, 1, _QUEST, "read")[0], "quest")
        signature = self.tracker.visible["signature"]
        self.assertIsNone(self.replay(cam, 2, _QUEST, "continue " + signature))
        self.assertTrue(self.tracker.submitted)
        self.assertIsNone(self.replay(cam, 3, _QUEST, "verify"))
        self.assertIsNone(self.tracker.submitted)
        self.assertFalse(self.tracker.issues)
        self.assertEqual(len(self.tracker.states), 3)

    def test_quest_wrong_text_and_lost_ticket(self):
        self.assertIsNone(self.replay(QuestCamera(["duplicateTitle"]), 1, _QUEST, "read"))
        self.assertIsNone(self.replay(QuestCamera(), 2, _QUEST, "read",
                                      lambda s: s.replace(f"{2:032x}", "f"*32)))
        self.assertEqual(len(self.tracker.issues), 2)
        self.assertIsNone(self.tracker.visible)
        self.assertEqual(self.replay(QuestCamera(), 3, _QUEST, "read")[0], "quest")

    def test_receipt_without_same_layout_is_incomplete(self):
        cam = QuestCamera(("", "", "otherLayout"))
        self.replay(cam, 1, _QUEST, "read")
        self.replay(cam, 2, _QUEST, "continue " + self.tracker.visible["signature"])
        self.replay(cam, 3, _QUEST, "verify")
        self.assertTrue(self.tracker.submitted)
        self.assertIn("unconfirmed quest closure", self.tracker.issues[0])

    def test_claimed_quest_signature_must_have_a_predecessor(self):
        job = dict(op="lua", arg=[_QUEST, "a"*32 + " continue stale"])
        reply = "OK quest\t" + "a"*32 + "\tsubmitted\t1,2,3,4\tend"
        self.assertIsNone(self.tracker.parse("op001", job, reply))
        self.assertIsNone(self.tracker.submitted)
        self.assertIn("stale quest signature", self.tracker.issues[0])


class SeriesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reader = series.Reviewer()

    def test_closed_run_and_references(self):
        report = self.reader.review(ROOT, FRAMES)
        rows = {r["phase"]: r for r in report["picks"]}
        self.assertEqual(len(rows), 12)
        self.assertEqual(report["indexed"], 2527)
        self.assertEqual(report["decoded"], 24)
        self.assertEqual(report["counts"], {"observed": 10, "review": 2})
        self.assertEqual(len(report["long_intervals"]), 9)
        self.assertIn((602, 603, 2.214), report["long_intervals"])
        self.assertEqual(report["issues"], [])
        self.assertEqual([k for k, r in rows.items() if r["status"] != "observed"],
                         ["op016 focus", "op020 corner"])
        for key in ("op005 quest", "op009 locked", "op013 raised", "op025 locked",
                    "op029 raised", "op033 page", "op035 exit"):
            self.assertEqual(rows[key]["status"], "observed")
        markup = series.render(report)
        self.assertNotIn("base64", markup)
        self.assertEqual(len(set(re.findall(r'<img src="([^"]+)"', markup))), 12)
        for r in rows.values():
            path = Path(r["path"])
            self.assertTrue(path.is_file())
            self.assertIn(path.resolve().as_uri(), markup)
            if path.parent == FRAMES:
                i = int(r["phase"][2:5])
                stamp = (ROOT/f"op{i:03}.out").stat().st_mtime
                stop = (ROOT/f"op{i+1:03}.json").stat().st_mtime
                self.assertTrue(stamp <= path.stat().st_mtime < min(stop, stamp+2.5))

    def test_missed_window_and_clean_retry(self):
        t = series.Timeline(FRAMES)
        start = (ROOT/"op025.out").stat().st_mtime
        self.assertEqual(list(t.candidates(start, start)), [])
        with patch.object(t, "candidates", return_value=[]):
            missing = self.reader.pick(ROOT, t, 25, "locked", "test")
            self.assertEqual((missing.status, missing.path), ("missing", ""))
            self.assertIn("кадр недоступен", missing.note)
        wrong = self.reader.pick(ROOT, t, 25, "raised", "test")
        self.assertEqual(wrong.status, "missing")
        self.assertIn("кадр недоступен", wrong.note)
        retry = self.reader.pick(ROOT, t, 25, "locked", "test")
        self.assertEqual(retry.status, "observed")

    def test_d20_quest_and_separate_targets(self):
        run = "d20ru47a"
        with self.assertRaises(ValueError):
            self.reader.review(series.RUNS/run, series.FRAMES/run)
        report = series.Reviewer("d20").review(series.RUNS/run, series.FRAMES/run)
        self.assertEqual(report["indexed"], 430)
        self.assertEqual(report["decoded"], 5)
        self.assertEqual(report["counts"], {"observed": 7})
        self.assertEqual(report["issues"], ["op012 · консоль недоступна"])
        self.assertEqual(report["states"][:5], [
            "op005 quest read · visible", "op006 quest continue · submitted",
            "op007 quest verify · absent", "op009 target locked · stealing=true",
            "op011 target ready · stealing=true"])
        rows = {r["phase"]: r for r in report["picks"]}
        for key, name in (("op005 quest", "0217"), ("op009 locked", "0225"),
                          ("op011 raised", "0230")):
            self.assertEqual(Path(rows[key]["path"]).stem, name)
        self.assertIn("консоль недоступна", series.render(report))
        with self.assertRaises(ValueError):
            series.Reviewer("d20").catalog.part("exit.question", "d20/ru/1280x720/default/keyboard")

    def test_crossed_profile_and_invalid_timing(self):
        for other in ("d19ru46b", "d19en46c", "unknown"):
            with self.assertRaises(ValueError):
                self.reader.review(ROOT, FRAMES.parent/other)
        for text in ("0 100 1\n2 101 1", "0 100 1\n1 99 1", "0 100 0", "0 nan 1"):
            with patch.object(Path, "read_text", return_value=text), self.assertRaises(ValueError):
                series.Timeline(FRAMES)

    def test_file_absent_retimed_and_corrupt(self):
        timeline = series.Timeline(FRAMES)
        t = timeline.base + timeline.times[2266]
        original = timeline.path
        with patch.object(timeline, "path", side_effect=lambda i:
                          original(99999) if i == 2266 else original(i)):
            self.assertEqual(list(timeline.candidates(t-0.1, t+0.1)), [])
        self.assertIn("отсутствует", timeline.issues[-1])
        with patch.object(timeline, "path", side_effect=lambda i:
                          original(2299) if i == 2266 else original(i)):
            self.assertEqual(list(timeline.candidates(t-0.1, t+0.1)), [])
        self.assertIn("расходятся", timeline.issues[-1])
        with patch.object(cv, "imread", return_value=None):
            self.assertEqual(list(timeline.candidates(t-0.1, t+0.1)), [(original(2266), None)])
        self.assertIn("повреждён", timeline.issues[-1])

    def test_incomplete_hud_and_misleading_controls(self):
        self.assertEqual(series.phase("OK focus 00000017 label x E | Открыть | y")[0], "focus")
        self.assertIsNone(series.phase("OK submitted"))
        self.assertFalse(self.reader.score("exit", cv.imread(str(ROOT/"choice.webp"))))
        self.assertFalse(self.reader.score("locked", cv.imread(str(FRAMES/"2375.webp"))))
        self.assertFalse(self.reader.score("quest", cv.imread(str(FRAMES/"2160.webp"))))


if __name__ == "__main__":
    cv.setNumThreads(1)
    unittest.main()
