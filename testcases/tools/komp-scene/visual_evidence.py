"""Color evidence from closed KOMP captures. No game input or save access."""
import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sys
from time import perf_counter_ns

import cv2 as cv
import numpy as np


def read_color(path):
    frame = cv.imread(str(path), cv.IMREAD_COLOR | cv.IMREAD_IGNORE_ORIENTATION)
    if frame is None:
        raise ValueError(f"Cannot decode {path}")
    return frame


def _valid(frame, width, height):
    return (isinstance(frame, np.ndarray) and frame.dtype == np.uint8
            and frame.shape in ((height, width, 3), (height, width, 4)))


def _bgr(region):
    return region if region.shape[2] == 3 else cv.cvtColor(region, cv.COLOR_BGRA2BGR)


def _ink(region):
    # HEADING49.md uses inclusive RGB thresholds. OpenCV stores BGR.
    return cv.countNonZero(cv.inRange(region, (145, 185, 200), (255, 255, 255)))


def _caption(region, count):
    if not count:
        return "blank"
    # A bright divider or solid overlay can cross the historical pixel threshold.
    _, _, w, h = cv.boundingRect(cv.inRange(region, (145, 185, 200), (255, 255, 255)))
    if count <= 30 or min(w, h) < 6 or count > 0.8 * w * h:
        return "uncertain"
    return "ink"


def _peaks(region, template):
    scores = cv.matchTemplate(region, template, cv.TM_CCOEFF_NORMED)
    _, peak, _, (x, y) = cv.minMaxLoc(scores)
    scores[max(0, y-2):y+3, max(0, x-2):x+3] = -1
    return peak, cv.minMaxLoc(scores)[1], x, y


@dataclass(frozen=True)
class Groups:
    kind: str
    expanded: bool | None = None
    captions: tuple[str, ...] = ()
    ink: tuple[int, ...] = ()
    child_pixels: int = 0


class LoadGroups:
    """Five-group layout only. The reference is the reviewed expanded RU list."""

    def __init__(self, reference):
        if not _valid(reference, 1600, 900):
            raise ValueError("Expected expanded 1600x900 RU list in color")
        self.title = _bgr(reference[103:149, 119:161]).copy()
        self.down = _bgr(reference[189:214, 354:378]).copy()
        self.right = _bgr(reference[306:331, 354:378]).copy()
        self.latin = [_bgr(reference[y-12:y+13, 395:472]).copy() for y in (376, 434, 492)]
        check = self.inspect(reference)
        if check.kind != "visible" or not check.expanded:
            raise ValueError("Expected both captions and the expanded child in the reference")

    def inspect(self, frame):
        if not _valid(frame, 1600, 900):
            return Groups("invalid_frame")
        title = _bgr(frame[103:149, 119:161])
        # The load confirmation dims the intact list, including this icon.
        if _ink(title) < 280 or cv.norm(title, self.title, cv.NORM_L1) / title.size > 10:
            return Groups("unknown")

        child = _ink(_bgr(frame[248:272, 80:333]))
        if 30 <= child <= 150:
            return Groups("unknown")
        expanded = child > 150
        rows = (201, 318, 376, 434, 492) if expanded else (201, 260, 318, 376, 434)
        regions = [_bgr(frame[y-12:y+13, 420:457]) for y in rows]
        counts = tuple(map(_ink, regions))
        arrows = [_peaks(_bgr(frame[y-14:y+15, 340:423]),
                         self.down if i == 0 and expanded else self.right)
                  for i, y in enumerate(rows)]
        if any(second >= 0.82 for _, second, _, _ in arrows):
            return Groups("ambiguous")
        if not child and not any(counts) and all(peak < 0.65 for peak, *_ in arrows):
            if not _ink(_bgr(frame[175:515, 80:550])):
                return Groups("no_rows")
        if any(peak < 0.82 for peak, *_ in arrows) or min(counts[2:]) <= 30:
            return Groups("unknown")
        for y, latin in zip(rows[2:], self.latin):
            if _peaks(_bgr(frame[y-14:y+15, 393:474]), latin)[0] < 0.85:
                return Groups("unknown")

        captions = tuple(_caption(region, n) for region, n in zip(regions[:2], counts))
        kind = {("blank", "blank"): "blank", ("ink", "ink"): "visible",
                ("ink", "blank"): "mixed", ("blank", "ink"): "mixed"}.get(captions, "unknown")
        return Groups(kind, expanded, captions, counts, child)


@dataclass(frozen=True)
class Marker:
    kind: str
    score: float = 0.0
    second: float = 0.0
    red_pixels: int = 0


class RedMarker:
    """Measure the center glyph without looking at the lock, prompt title or label."""

    def __init__(self, reference):
        if not _valid(reference, 1280, 720):
            raise ValueError("Expected a 1280x720 color frame")
        self.template = _bgr(reference[352:368, 632:648]).copy()
        if self.inspect(reference).kind != "red_marker":
            raise ValueError("Expected one centered red glyph in the reference")

    def inspect(self, frame):
        if not _valid(frame, 1280, 720):
            return Marker("invalid_frame")
        region = _bgr(frame[324:396, 604:676])
        score, second, x, y = _peaks(region, self.template)
        blue, green, red = cv.split(region[y:y+16, x:x+16])
        excess = cv.subtract(red, cv.max(blue, green))
        pixels = cv.countNonZero(cv.compare(excess, 70, cv.CMP_GT))
        kind = "unknown"
        if second >= 0.90:
            kind = "ambiguous"
        elif score >= 0.90 and abs(x-28) <= 2 and abs(y-28) <= 2 and pixels >= 85:
            kind = "red_marker"
        return Marker(kind, score, second, pixels)


def compare_target(frame, prompt, marker, *, expected_prompt, stealing):
    """Compare visual signs in one frame with a separately bound engine response."""
    if expected_prompt not in ("locked_open", "raised_open"):
        raise ValueError("Expected a specific prompt layout")
    glyph = marker.inspect(frame).kind
    layout = prompt.inspect(frame).kind
    if glyph != "red_marker" or layout not in ("locked_open", "raised_open"):
        return "unknown"
    if layout != expected_prompt or stealing == "false":
        return "mismatch"
    return "consistent" if stealing == "true" else "unknown"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("screen", choices=["groups", "marker"])
    parser.add_argument("reference", type=Path)
    parser.add_argument("frames", type=Path, nargs="+")
    args = parser.parse_args()
    cv.setNumThreads(1)
    try:
        cls = LoadGroups if args.screen == "groups" else RedMarker
        screen = cls(read_color(args.reference))
        status = 0
        for path in args.frames:
            start = perf_counter_ns()
            image = read_color(path)
            decoded = perf_counter_ns()
            result = screen.inspect(image)
            end = perf_counter_ns()
            print(json.dumps({"frame": str(path), **asdict(result),
                              "read_ms": (decoded-start)/1e6,
                              "match_ms": (end-decoded)/1e6}), flush=True)
            if result.kind in {"invalid_frame", "ambiguous"}:
                return 2
            if result.kind not in {"visible", "red_marker"}:
                status = 1
        return status
    except (ValueError, cv.error) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
