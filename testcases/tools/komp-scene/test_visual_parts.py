"""Run from KUMM. --replay requires the external d19 archives. --bench adds timings."""
import contextlib
import io
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter_ns
import unittest
from unittest.mock import patch

import cv2 as cv
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import visual_parts as vp


FRAMES = Path("F:/ai_sandbox/KUMM_TEMP/coord34")
RUNS = Path(".work/coord33/runs")
CURRENT = FRAMES / "d19ru47a"
MENU = RUNS / "d19ru47a"
BENCH = "--bench" in sys.argv
REPLAY = "--replay" in sys.argv or BENCH


def synthetic(size, boxes):
    frame = np.zeros(size[::-1], dtype=np.uint8)
    rng = np.random.default_rng(47)
    for x, y, w, h in boxes.values():
        frame[y:y+h, x:x+w] = rng.integers(0, 256, (h, w), dtype=np.uint8)
    return frame


def alter(image, box, dx=0, dy=0, *, duplicate=False):
    changed = image.copy()
    x, y, w, h = box
    if not duplicate:
        changed[y:y+h, x:x+w] = 0
    if dx or dy:
        changed[y+dy:y+h+dy, x+dx:x+w+dx] = image[y:y+h, x:x+w]
    return changed


class LayoutTests(unittest.TestCase):
    def setUp(self):
        self.chest = synthetic((1280, 720), vp.PROMPT)
        self.screen = vp.OpenPrompt(self.chest)

    def test_partial_prompt_and_clean_retry(self):
        for name, box in vp.PROMPT.items():
            with self.subTest(name=name):
                self.assertEqual(self.screen.inspect(alter(self.chest, box)).kind, "unknown")
        self.assertEqual(self.screen.inspect(np.zeros_like(self.chest)).kind, "unknown")
        self.assertEqual(self.screen.inspect(self.chest).kind, "locked_open")

    def test_displacement_boundary_and_mixed_rows(self):
        for dx in (-3, -2, 2, 3):
            with self.subTest(dx=dx):
                moved = np.roll(self.chest, dx, axis=1)
                expected = "locked_open" if abs(dx) <= 2 else "unknown"
                self.assertEqual(self.screen.inspect(moved).kind, expected)
        moved = alter(self.chest, vp.PROMPT["key"], dy=-20)
        self.assertEqual(self.screen.inspect(moved).kind, "unknown")
        moved = alter(moved, vp.PROMPT["open"], dy=-20)
        self.assertEqual(self.screen.inspect(moved).kind, "unknown")
        raised = alter(moved, vp.PROMPT["lock"])
        self.assertEqual(self.screen.inspect(raised).kind, "raised_open")

    def test_duplicate_at_search_boundary(self):
        for name, box in vp.PROMPT.items():
            with self.subTest(name=name):
                duplicate = alter(self.chest, box, dx=-96, duplicate=True)
                self.assertEqual(self.screen.inspect(duplicate).kind, "ambiguous")
                with self.assertRaises(ValueError):
                    vp.OpenPrompt(duplicate)

    def test_malformed_frame_or_reference(self):
        for bad in (None, self.chest[:-1], self.chest[:, :-1], self.chest.astype(float),
                    np.zeros((720, 1280, 2), np.uint8)):
            self.assertEqual(self.screen.inspect(bad).kind, "invalid_frame")
            with self.assertRaises(ValueError):
                vp.OpenPrompt(bad)
        with self.assertRaises(ValueError):
            vp.OpenPrompt(np.zeros_like(self.chest))
        with self.assertRaises(ValueError):
            vp.read_frame(__file__)

    def test_exit_requires_each_line_and_both_labels(self):
        for archive, size, boxes in ((False, (1600, 900), vp.EXIT),
                                     (True, (1280, 720), vp.EXIT_720)):
            ref = synthetic(size, boxes)
            screen = vp.ExitQuestion(ref, archive=archive)
            for name, box in boxes.items():
                with self.subTest(size=size, missing=name):
                    self.assertEqual(screen.inspect(alter(ref, box)).kind, "unknown")
            duplicate = alter(ref, boxes["yes"], dx=75, duplicate=True)
            self.assertEqual(screen.inspect(duplicate).kind, "ambiguous")
            faded = screen.inspect(ref // 2)
            self.assertGreater(min(m.score for m in faded.parts.values()), 0.99)
            self.assertEqual(faded.kind, "unknown")
            self.assertEqual(screen.inspect(ref).kind, "exit_question")


@unittest.skipUnless(REPLAY, "pass --replay from KUMM for the external d19 captures")
class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prompt = vp.OpenPrompt(vp.read_frame(CURRENT / "1111.webp"))
        cls.exit = vp.ExitQuestion(vp.read_frame(RUNS / "d19ru46b/menu44_confirm.webp"))
        cls.exit720 = vp.ExitQuestion(vp.read_frame(FRAMES / "d19ru46b/0970.webp"), archive=True)

    def check_frame(self, screen, path, expected):
        gray = vp.read_frame(path)
        color = cv.imread(str(path))
        observed = screen.inspect(gray)
        print(path.name, observed.kind, {k: (round(m.score, 3), m.dx, m.dy)
                                        for k, m in observed.parts.items()})
        for frame in (gray, color, cv.cvtColor(color, cv.COLOR_BGR2BGRA)):
            self.assertEqual(screen.inspect(frame).kind, expected, path)
        return observed

    def test_independent_prompts(self):
        self.check_frame(self.prompt, CURRENT / "2266.webp", "locked_open")
        for n in (1421, 1563, 1667, 2375):
            result = self.check_frame(self.prompt, CURRENT / f"{n}.webp", "raised_open")
            for name in ("key", "open"):
                self.assertEqual(result.parts[name].dy, -20)
        for n in ("0882", "2160", "2449"):
            self.check_frame(self.prompt, CURRENT / f"{n}.webp", "unknown")

    def test_prompt_appears_changes_and_is_occluded(self):
        for n, expected in [(2199, "unknown"), (2200, "locked_open"),
                            (2313, "locked_open"), (2314, "raised_open"),
                            (2444, "raised_open"), (2445, "unknown")]:
            frame = vp.read_frame(CURRENT / f"{n}.webp")
            self.assertEqual(self.prompt.inspect(frame).kind, expected, n)

    def test_confusing_menu_and_native_transition(self):
        choice = self.check_frame(self.exit, MENU / "choice.webp", "unknown")
        for label in ("yes", "no"):
            self.assertGreater(choice.parts[label].score, 0.95)
        self.check_frame(self.exit, MENU / "menu44_page.webp", "unknown")
        self.check_frame(self.exit, MENU / "menu44_confirm.webp", "exit_question")
        for n, expected in [(2477, "unknown"), (2478, "unknown"), (2479, "exit_question")]:
            self.check_frame(self.exit720, CURRENT / f"{n}.webp", expected)

    def test_duplicate_and_foreign_resolution(self):
        chest = vp.read_frame(CURRENT / "2266.webp")
        for name in ("lock", "key", "open"):
            bad = alter(chest, vp.PROMPT[name], dx=-84, duplicate=True)
            self.assertEqual(self.prompt.inspect(bad).kind, "ambiguous")
        question = vp.read_frame(MENU / "menu44_confirm.webp")
        self.assertEqual(self.exit.inspect(vp.read_frame(CURRENT / "2479.webp")).kind,
                         "invalid_frame")
        self.assertEqual(self.prompt.inspect(question).kind, "invalid_frame")
        self.assertEqual(self.exit720.inspect(question).kind, "invalid_frame")
        self.assertEqual(self.prompt.inspect(chest).kind, "locked_open")

    def test_first_response_and_failure(self):
        args = ["visual_parts.py", "--first", "exit720", FRAMES / "d19ru46b/0970.webp"]
        transition, ready = CURRENT / "2478.webp", CURRENT / "2479.webp"
        for frames, code, kinds in [
            ([transition], 1, ["unknown"]),
            ([MENU / "menu44_confirm.webp", ready], 2, ["invalid_frame"]),
            ([__file__, ready], 2, []),
            ([transition, ready, __file__], 0, ["unknown", "exit_question"]),
        ]:
            with patch.object(sys, "argv", list(map(str, args + frames))), \
                    contextlib.redirect_stdout(io.StringIO()) as out, \
                    contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(vp.main(), code)
                self.assertEqual([json.loads(s)["kind"] for s in out.getvalue().splitlines()], kinds)

    @unittest.skipUnless(BENCH, "pass --bench when the game lease is free")
    def test_timings(self):
        for screen, path, expected in (
                (self.prompt, CURRENT / "2266.webp", "locked_open"),
                (self.exit, MENU / "menu44_confirm.webp", "exit_question"),
                (self.exit720, CURRENT / "2479.webp", "exit_question")):
            gray = vp.read_frame(path)
            bgr = cv.imread(str(path))
            times = {}
            for name, fn in [
                ("read", lambda: vp.read_frame(path)),
                ("roi", lambda: screen.inspect(gray)),
                ("bgr_roi", lambda: screen.inspect(bgr)),
                ("full", lambda: screen.inspect(gray, full=True)),
            ]:
                samples = []
                for _ in range(10):
                    start = perf_counter_ns()
                    value = fn()
                    samples.append((perf_counter_ns() - start) / 1e6)
                    if name != "read":
                        self.assertEqual(value.kind, expected)
                times[name] = median(samples[1:])
            print(path.name, "median ms", {k: round(v, 3) for k, v in times.items()},
                  "search speedup", round(times["full"] / times["roi"], 1))
            self.assertLess(times["roi"], times["full"])


if __name__ == "__main__":
    cv.setNumThreads(1)
    unittest.main(argv=[s for s in sys.argv if s not in ("--bench", "--replay")])
