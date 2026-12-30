"""Exercise OpenCV observations on the closed KOMP archive from the KUMM root."""
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter_ns
import unittest

import cv2 as cv
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import visual_evidence as ve
from visual_parts import OpenPrompt


RUNS = Path(".work/coord33/runs")
FRAMES = Path("F:/ai_sandbox/KUMM_TEMP/coord34/d19ru47a")
HISTORICAL = Path(".work/coord45/quality45/release/heading49.json")
STAGES = ("open_0", "expand_1")
RU = "d19ru47a"
EN = "d19en46c"


def rows(run, stage):
    return ve.read_color(RUNS / run / f"rows_{stage}.webp")


def frame(n):
    return ve.read_color(FRAMES / f"{n:04}.webp")


def timing(screen, image):
    samples = []
    for _ in range(32):
        start = perf_counter_ns()
        result = screen.inspect(image)
        samples.append((perf_counter_ns() - start) / 1e6)
    print(result.kind, "median ms", round(median(samples[1:]), 3))


class GroupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.screen = ve.LoadGroups(rows("d1743ruroute45b", "expand_1"))

    def test_heading49_and_independent_run(self):
        old = json.loads(HISTORICAL.read_text("utf8"))["recorded_runs"]
        for run in ("d1743ruroute45b", "d1743enroute45d", EN, RU, "d19ru46a"):
            for expanded, stage in enumerate(STAGES):
                with self.subTest(run=run, stage=stage):
                    model = (RUNS / run / f"list_{stage}.txt").read_text("utf8").strip()
                    self.assertEqual(model, f"OK headers 5 exact slots {expanded}")
                    image = rows(run, stage)
                    result = self.screen.inspect(image)
                    print(run, stage, result.kind, result.ink, result.child_pixels)
                    self.assertEqual(result.expanded, bool(expanded))
                    self.assertEqual(result.kind, "blank" if run in (EN, "d1743enroute45d")
                                     else "visible")
                    if run == RU:
                        self.assertEqual(result.ink[:2], [(178, 183), (179, 181)][expanded])
                    else:
                        saved = old[run]["frames"][stage]
                        self.assertEqual(result.ink, tuple(saved["ink"]))
                        self.assertEqual(result.child_pixels, saved["slot"])
                    self.assertEqual(self.screen.inspect(cv.cvtColor(image, cv.COLOR_BGR2BGRA)),
                                     result)

    def test_independent_headings_and_threshold(self):
        image = rows(RU, "open_0")
        for index, y in enumerate((201, 260)):
            sample = image.copy()
            sample[y-12:y+13, 420:457] = 0
            result = self.screen.inspect(sample)
            self.assertEqual(result.kind, "mixed")
            self.assertEqual(result.captions[index], "blank")
            self.assertEqual(result.captions[1-index], "ink")
        for count, expected in ((1, "unknown"), (30, "unknown"), (31, "visible")):
            sample = image.copy()
            sample[189:214, 420:457] = 0
            for i in range(count):
                sample[192 + i//4, 420 + (i%4)*4] = (145, 185, 200)
            self.assertEqual(self.screen.inspect(sample).kind, expected)
        for width in (2, 37):
            sample = image.copy()
            sample[189:214, 420:457] = 0
            sample[189:214, 420:420+width] = 255
            self.assertEqual(self.screen.inspect(sample).kind, "unknown")

    def test_empty_missing_controls_and_dim_overlay(self):
        image = rows(EN, "open_0")
        empty = image.copy()
        empty[170:535, 60:820] = 0
        self.assertEqual(self.screen.inspect(empty).kind, "no_rows")
        for name in ("menu", "choice", "menu44_page", "world"):
            self.assertEqual(self.screen.inspect(ve.read_color(RUNS / EN / f"{name}.webp")).kind,
                             "unknown", name)
        for y in (201, 260, 318, 376, 434):
            missing = image.copy()
            missing[y-14:y+15, 340:480] = 0
            self.assertEqual(self.screen.inspect(missing).kind, "unknown")
        lost = rows(EN, "expand_1")
        lost[248:272, 80:333] = 0
        self.assertEqual(self.screen.inspect(lost).kind, "unknown")
        self.assertEqual(self.screen.inspect(image).kind, "blank")

    def test_invalid_or_duplicate(self):
        image = rows(RU, "open_0")
        for wrong in (None, image[:-1], image[:, :, 0], image.astype(np.float32)):
            self.assertEqual(self.screen.inspect(wrong).kind, "invalid_frame")
            with self.assertRaises(ValueError):
                ve.LoadGroups(wrong)
        with self.assertRaises(ValueError):
            ve.LoadGroups(image)
        duplicate = image.copy()
        duplicate[189:214, 394:418] = image[189:214, 354:378]
        self.assertEqual(self.screen.inspect(duplicate).kind, "ambiguous")

    def test_color_region_cost(self):
        timing(self.screen, rows(RU, "expand_1"))
        timing(self.screen, rows(EN, "open_0"))


class MarkerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ref = frame(1111)
        cls.marker = ve.RedMarker(ref)
        cls.prompt = OpenPrompt(ref)

    def compare(self, image, layout, flag):
        return ve.compare_target(image, self.prompt, self.marker,
                                 expected_prompt=layout, stealing=flag)

    def test_different_lock_states(self):
        for n in (2200, 2266, 2313, 1421, 1563, 1667, 2314, 2375, 2444):
            image = frame(n)
            expected = "locked_open" if n in (2200, 2266, 2313) else "raised_open"
            result = self.marker.inspect(image)
            print(n, expected, result.kind, round(result.score, 3), result.red_pixels)
            self.assertEqual(result.kind, "red_marker")
            self.assertEqual(self.marker.inspect(cv.cvtColor(image, cv.COLOR_BGR2BGRA)), result)
            # Supplied model values are simulated for this offline comparison.
            self.assertEqual(self.compare(image, expected, "true"), "consistent")
        for n in (882, 2160, 2199, 2445, 2449, 2478):
            self.assertEqual(self.marker.inspect(frame(n)).kind, "unknown")

    def test_prompt_and_model_disagreement(self):
        crate = frame(2375)
        self.assertEqual(self.compare(crate, "locked_open", "true"), "mismatch")
        self.assertEqual(self.compare(crate, "raised_open", "false"), "mismatch")
        for flag in (None, True, "unknown"):
            self.assertEqual(self.compare(crate, "raised_open", flag), "unknown")
        missing = crate.copy()
        missing[352:368, 632:648] = 0
        self.assertEqual(self.prompt.inspect(missing).kind, "raised_open")
        self.assertEqual(self.compare(missing, "raised_open", "true"), "unknown")
        missing = crate.copy()
        missing[430:540, 535:760] = 0
        self.assertEqual(self.marker.inspect(missing).kind, "red_marker")
        self.assertEqual(self.compare(missing, "raised_open", "true"), "unknown")
        self.assertEqual(self.compare(crate, "raised_open", "true"), "consistent")

    def test_shape_color_duplicate_and_size(self):
        chest = frame(2266)
        for glyph in (0, (0, 0, 220), chest[352:368, 632:648, 2:3],
                      chest[352:368, 632:648] // 3):
            sample = chest.copy()
            sample[352:368, 632:648] = glyph
            self.assertEqual(self.marker.inspect(sample).kind, "unknown")
        for dx in (2, 3):
            moved = np.roll(chest, dx, axis=1)
            self.assertEqual(self.marker.inspect(moved).kind, "red_marker" if dx == 2 else "unknown")
        duplicate = chest.copy()
        duplicate[352:368, 654:670] = chest[352:368, 632:648]
        self.assertEqual(self.marker.inspect(duplicate).kind, "ambiguous")
        self.assertEqual(self.compare(duplicate, "locked_open", "true"), "unknown")
        for bad in (chest[:-1], chest[:, :, 0], None):
            self.assertEqual(self.marker.inspect(bad).kind, "invalid_frame")
        with self.assertRaises(ValueError):
            ve.RedMarker(frame(2199))

    def test_lossless_pixel_roundtrip(self):
        for region in (frame(1111)[352:368, 632:648], rows(RU, "open_0")[189:214, 420:457]):
            ok, data = cv.imencode(".webp", region, [cv.IMWRITE_WEBP_QUALITY, 101])
            self.assertTrue(ok)
            self.assertEqual(data[12:16].tobytes(), b"VP8L")
            self.assertTrue(np.array_equal(region, cv.imdecode(data, cv.IMREAD_COLOR)))

    def test_color_region_cost(self):
        timing(self.marker, frame(2266))


if __name__ == "__main__":
    cv.setNumThreads(1)
    unittest.main()
