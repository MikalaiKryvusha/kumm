"""Recognize visual evidence in Full RU d19 captures. No game input or access decisions."""
import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sys
from time import perf_counter_ns

import cv2 as cv
import numpy as np


# Native capture coordinates: left, top, width, height. Do not rescale templates.
PROMPT = {
    "lock": (607, 464, 15, 17),
    "key": (600, 506, 17, 22),
    "open": (621, 509, 63, 18),
}
EXIT = {
    "question": (633, 362, 334, 25),
    "game": (769, 391, 62, 24),
    "warning": (633, 419, 334, 25),
    "lost": (709, 446, 182, 26),
    "yes": (669, 506, 38, 31),
    "no": (889, 506, 48, 31),
}
EXIT_720 = {
    "question": (506, 290, 268, 20),
    "game": (615, 312, 50, 20),
    "warning": (506, 335, 268, 20),
    "lost": (565, 357, 150, 20),
    "yes": (533, 405, 32, 25),
    "no": (711, 405, 39, 25),
}


def read_frame(path):
    """Decode a saved capture once, independently of any screen checks."""
    image = cv.imread(str(path), cv.IMREAD_GRAYSCALE | cv.IMREAD_IGNORE_ORIENTATION)
    if image is None:
        raise ValueError(f"Cannot decode {path}")
    return image


def _gray(region):
    if region.ndim == 2:
        return region
    return cv.cvtColor(region, cv.COLOR_BGR2GRAY)


@dataclass(frozen=True)
class Match:
    score: float
    second: float
    dx: int
    dy: int
    error: float

    def aligned(self, dy=0):
        return abs(self.dx) <= 2 and abs(self.dy - dy) <= 2


@dataclass(frozen=True)
class Observation:
    kind: str
    parts: dict[str, Match]


def _match(frame, template, box, full):
    x, y, w, h = box
    # Broader than the acceptance tolerance, to catch competing copies.
    left, top = (0, 0) if full else (x - 96, y - 44)
    region = _gray(frame if full else frame[top:y+h+44, left:x+w+96])
    scores = cv.matchTemplate(region, template, cv.TM_CCOEFF_NORMED)
    _, peak, _, (u, v) = cv.minMaxLoc(scores)
    # Adjacent samples from one glyph do not constitute a second instance.
    scores[max(0, v-2):v+3, max(0, u-2):u+3] = -1
    second = cv.minMaxLoc(scores)[1]
    error = cv.norm(template, region[v:v+h, u:u+w], cv.NORM_L1) / (w*h)
    return Match(peak, second, left + u - x, top + v - y, error)


class _Screen:
    def __init__(self, reference, size, boxes):
        self.size = size
        self.boxes = boxes
        self.templates = {}
        if not self._valid(reference):
            raise ValueError(f"Expected a uint8 gray, BGR or BGRA reference of size {size}")
        for name, (x, y, w, h) in boxes.items():
            patch = _gray(reference[y:y+h, x:x+w]).copy()
            if patch.std() < 25:
                raise ValueError(f"Insufficient contrast in reference {name}")
            self.templates[name] = patch
        if self.inspect(reference).kind != self.reference_kind:
            raise ValueError("Ambiguous reference")

    def _valid(self, frame):
        return (isinstance(frame, np.ndarray) and frame.dtype == np.uint8
                and frame.shape[:2] == self.size[::-1]
                and frame.shape[2:] in ((), (3,), (4,)))

    def inspect(self, frame, *, full=False):
        """Return one observation. Full search is only a timing control."""
        if not self._valid(frame):
            return Observation("invalid_frame", {})
        parts = {name: _match(frame, patch, self.boxes[name], full)
                 for name, patch in self.templates.items()}
        if any(m.second >= self.threshold for m in parts.values()):
            return Observation("ambiguous", parts)
        return Observation(self._classify(parts), parts)


class OpenPrompt(_Screen):
    reference_kind = "locked_open"
    threshold = 0.83

    def __init__(self, reference):
        super().__init__(reference, (1280, 720), PROMPT)

    def _classify(self, parts):
        key, label, lock = parts["key"], parts["open"], parts["lock"]
        if any(m.score < self.threshold or m.error > 32 for m in (key, label)):
            return "unknown"
        if key.aligned() and label.aligned() and lock.aligned():
            if lock.score >= self.threshold and lock.error <= 32:
                return "locked_open"
        # Require positive evidence for the raised pair. No inference of ownership.
        if key.aligned(-20) and label.aligned(-20) and lock.score < 0.70:
            return "raised_open"
        return "unknown"


class ExitQuestion(_Screen):
    reference_kind = "exit_question"
    threshold = 0.95

    def __init__(self, reference, *, archive=False):
        if archive:
            super().__init__(reference, (1280, 720), EXIT_720)
        else:
            super().__init__(reference, (1600, 900), EXIT)

    def _classify(self, parts):
        # Correlation alone survives a fade. Require the original brightness too.
        if all(m.score >= self.threshold and m.error <= 12 and m.aligned()
               for m in parts.values()):
            return "exit_question"
        return "unknown"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", action="store_true",
                        help="Stop at the first positive observation in capture order")
    parser.add_argument("screen", choices=["prompt", "exit", "exit720"])
    parser.add_argument("reference", type=Path)
    parser.add_argument("frames", type=Path, nargs="+")
    args = parser.parse_args()
    cv.setNumThreads(1)
    try:
        ref = read_frame(args.reference)
        screen = (OpenPrompt(ref) if args.screen == "prompt" else
                  ExitQuestion(ref, archive=args.screen == "exit720"))
        status = 0
        for path in args.frames:
            start = perf_counter_ns()
            image = read_frame(path)
            decoded = perf_counter_ns()
            result = screen.inspect(image)
            end = perf_counter_ns()
            print(json.dumps({"frame": str(path), **asdict(result),
                              "read_ms": (decoded-start)/1e6,
                              "match_ms": (end-decoded)/1e6}), flush=True)
            if result.kind in {"invalid_frame", "ambiguous"}:
                return 2
            if result.kind == "unknown":
                status = 1
            elif args.first:
                return 0
    except (ValueError, cv.error) as error:
        print(error, file=sys.stderr)
        return 2
    return status


if __name__ == "__main__":
    sys.exit(main())
