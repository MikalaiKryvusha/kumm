"""One visual catalog per game. Only add and build read archived captures."""
import argparse
from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

import cv2 as cv
import numpy as np


INDEX = Path(__file__).with_name("oblivion.json")
STORE = Path(".work/vision/templates")
SCHEMA = {"version": 1, "method": "TM_CCOEFF_NORMED", "duplicate_radius": 2}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result), "Duplicate JSON field")
    return result


def normalized(text):
    return text.casefold().replace("ё", "е")


def pixels(image):
    return sha256(image.tobytes()).hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    try:
        Path(tmp.name).replace(path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def sample(data, variant):
    require(data[12:16] == b"VP8L", "Expected lossless WebP")
    crop = cv.imdecode(np.frombuffer(data, np.uint8), cv.IMREAD_COLOR)
    w, h = variant["box"][2:]
    require(crop is not None and crop.shape == (h, w, 3) and pixels(crop) == variant["sha256"],
            "Sample pixel mismatch")
    return crop


def size(profile):
    m = re.fullmatch(r"[\w.-]+/[\w-]+/(\d+)x(\d+)/[\w.-]+/[\w-]+", profile)
    require(m, f"Bad profile {profile}")
    return tuple(map(int, m.groups()))


def cut(frame, box):
    x, y, w, h = box
    return frame[y:y+h, x:x+w]


@dataclass(frozen=True)
class Hit:
    kind: str
    score: float = 0.0
    second: float = 0.0
    dx: int = 0
    dy: int = 0


class Part:
    def __init__(self, variant, crop):
        self.region = tuple(variant["region"])
        self.rule = variant
        self.crop = crop
        self.gray = cv.cvtColor(crop, cv.COLOR_BGR2GRAY)
        require(self.gray.std() >= 8, "Feature lacks contrast")

    def inspect(self, area):
        """The caller supplies exactly region, in native BGR or BGRA."""
        left, top, width, height = self.region
        if not (isinstance(area, np.ndarray) and area.dtype == np.uint8 and
                area.shape in ((height, width, 3), (height, width, 4))):
            return Hit("invalid_frame")
        rule = self.rule
        x, y, w, h = rule["box"]
        scores = cv.matchTemplate(cv.cvtColor(area, cv.COLOR_BGR2GRAY), self.gray,
                                  cv.TM_CCOEFF_NORMED)
        _, score, _, (u, v) = cv.minMaxLoc(scores)
        radius = SCHEMA["duplicate_radius"]
        scores[max(0, v-radius):v+radius+1, max(0, u-radius):u+radius+1] = -1
        second = cv.minMaxLoc(scores)[1]
        dx, dy = u + left - x, v + top - y
        kind = "unknown"
        if second >= rule["threshold"]:
            kind = "ambiguous"
        elif score >= rule["threshold"] and any(
                max(abs(dx-a), abs(dy-b)) <= rule["tolerance"] for a, b in rule["offsets"]):
            observed = area[v:v+h, u:u+w, :3]
            if cv.norm(self.crop, observed, cv.NORM_L1) / self.crop.size <= rule["max_error"]:
                kind = "match"
        return Hit(kind, score, second, dx, dy)


class Catalog:
    def __init__(self, index=INDEX, store=STORE, *, create=False):
        self.index, self.store = Path(index), Path(store)
        self.data = ({**SCHEMA, "sources": {}, "items": {}} if create and not self.index.exists()
                     else json.loads(self.index.read_text("utf8"), object_pairs_hook=unique))
        self._index()

    def _index(self):
        require(all(self.data[k] == v for k, v in SCHEMA.items()), "Unsupported catalog")
        self.items = self.data["items"]
        self.rules, self.loaded = {}, {}
        for key, entry in self.items.items():
            require(re.fullmatch(r"[a-z0-9_]+(?:\.[a-z0-9_]+)+", key), "Bad key")
            require(set(entry) == {"description", "screen", "variants"} and entry["variants"]
                    and entry["screen"].strip()
                    and re.search("[А-Яа-яЁё]", entry["description"])
                    and re.fullmatch(r"[^\t\r\n]+", entry["screen"] + entry["description"]),
                    f"Expected a screen and one Russian description for {key}")
            for rule in entry["variants"]:
                require(set(rule) == {"box", "region", "threshold", "tolerance", "offsets",
                                      "max_error", "sha256", "source", "checked"}
                        and re.fullmatch("[0-9a-f]{64}", rule["sha256"]) and rule["checked"]
                        and 0 < rule["threshold"] <= 1 and 0 <= rule["max_error"] <= 255
                        and rule["tolerance"] >= 0 and rule["offsets"], f"Invalid rule for {key}")
                x, y, w, h = rule["box"]
                a, b, rw, rh = rule["region"]
                for profile, (positive, negative) in rule["checked"].items():
                    W, H = size(profile)
                    require(0 <= a <= x and 0 <= b <= y and w > 0 and h > 0 and
                            x+w <= a+rw <= W and y+h <= b+rh <= H and rw*rh < W*H,
                            f"Invalid region for {key}")
                    require((key, profile) not in self.rules, f"Conflicting variant for {key}")
                    self.rules[key, profile] = rule

    def find(self, query):
        words = normalized(query).split()
        return [k for k, e in sorted(self.items.items()) if words and
                all(w in normalized(k + " " + e["description"]) for w in words)]

    def tsv(self):
        lines = []
        for key, entry in sorted(self.items.items()):
            profiles = sorted(p for v in entry["variants"] for p in v["checked"])
            lines.append("\t".join((key, entry["screen"], entry["description"], ", ".join(profiles))))
        return "".join(line + "\n" for line in lines)

    def path(self, rule):
        return self.store / (rule["sha256"] + ".webp")

    def part(self, key, profile):
        rule = self.rules.get((key, profile))
        require(rule, f"No verified {key} for {profile}")
        if (key, profile) not in self.loaded:
            self.loaded[key, profile] = Part(rule, sample(self.path(rule).read_bytes(), rule))
        return self.loaded[key, profile]

    def _verify(self, rule, new_sources=None):
        enroll = new_sources is not None
        sources = new_sources if enroll else self.data["sources"]

        def frame(name, profile):
            data = Path(name).read_bytes()
            digest = sha256(data).hexdigest()
            if enroll:
                sources.setdefault(name, digest)
            require(sources.get(name) == digest, f"Changed evidence: {name}")
            image = cv.imdecode(np.frombuffer(data, np.uint8), cv.IMREAD_COLOR)
            require(image is not None and image.shape[1::-1] == size(profile), f"Invalid frame: {name}")
            return image

        source = rule["source"]
        image = frame(source, next(iter(rule["checked"])))
        crop = cut(image, rule["box"]).copy()
        if enroll:
            rule["sha256"] = pixels(crop)
        require(pixels(crop) == rule["sha256"], "Source pixels differ")
        part = Part(rule, crop)
        require(part.inspect(cut(image, part.region)).kind == "match", "Ambiguous source")
        for profile, (positive, negative) in rule["checked"].items():
            for name, expected in ((positive, "match"), (negative, "unknown")):
                area = cut(frame(name, profile), part.region)
                require(sources[name] != sources[source], "Independent evidence required")
                require(part.inspect(area).kind == expected, f"Expected {expected} in {name}")
        path = self.path(rule)
        ok, data = cv.imencode(".webp", crop, [cv.IMWRITE_WEBP_QUALITY, 101])
        require(ok, "WebP encoding failed")
        if not path.exists() or path.read_bytes() != data.tobytes():
            write(path, data.tobytes())
        require(np.array_equal(sample(path.read_bytes(), rule), crop), "Lossless check failed")

    def build(self):
        for entry in self.items.values():
            for rule in entry["variants"]:
                self._verify(rule)
        self.loaded.clear()

    def add(self, key, screen, description, profile, source, positive, negative, box,
            *, pad=(32, 24), offsets=((0, 0),), threshold=0.9, tolerance=2, max_error=16):
        """Register a reviewed positive and negative pair, then update both indexes."""
        x, y, w, h = box
        px, py = pad
        W, H = size(profile)
        require(0 <= px <= x and 0 <= py <= y and w > 0 and h > 0 and
                x+w+px <= W and y+h+py <= H and (w+2*px)*(h+2*py) < W*H, "Bad crop or pad")
        draft = deepcopy(self.data)
        draft_items = draft["items"]
        rule = dict(box=list(box), region=[x-px, y-py, w+2*px, h+2*py], threshold=threshold,
                    tolerance=tolerance, offsets=[list(o) for o in offsets], max_error=max_error,
                    source=str(source), checked={profile: [str(positive), str(negative)]})
        entry = draft_items.setdefault(key, dict(screen=screen, description=description, variants=[]))
        require((entry["screen"], entry["description"]) == (screen, description),
                "Conflicting description or screen")
        self._verify(rule, draft["sources"])
        for previous in entry["variants"]:
            if all(previous[k] == rule[k] for k in rule if k not in ("source", "checked")):
                pair = rule["checked"][profile]
                require(previous["checked"].setdefault(profile, pair) == pair, "Conflicting evidence")
                break
        else:
            entry["variants"].append(rule)
        old = self.data
        self.data = draft
        try:
            self._index()
            write(self.index, (json.dumps(self.data, ensure_ascii=False, indent=2) + "\n").encode())
        except Exception:
            self.data = old
            self._index()
            raise
        write(self.index.with_suffix(".tsv"), self.tsv().encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, default=INDEX)
    parser.add_argument("--store", type=Path, default=STORE)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    commands.add_parser("tsv")
    commands.add_parser("find").add_argument("query")
    add = commands.add_parser("add")
    for arg in ("key", "screen", "description", "profile", "source", "positive", "negative"):
        add.add_argument(arg)
    add.add_argument("--box", nargs=4, type=int, required=True)
    add.add_argument("--pad", nargs=2, type=int, default=(32, 24))
    add.add_argument("--threshold", type=float, default=0.9)
    args = vars(parser.parse_args())
    command = args.pop("command")
    cv.setNumThreads(1)
    catalog = Catalog(args.pop("index"), args.pop("store"), create=command == "add")
    if command == "add":
        catalog.add(**args)
    elif command == "tsv":
        write(catalog.index.with_suffix(".tsv"), catalog.tsv().encode())
    elif command == "build":
        catalog.build()
    else:
        keys = catalog.find(args["query"])
        for key in keys:
            print(key, catalog.items[key]["description"], sep="\t")
        return 0 if keys else 1
    print(len(catalog.items), "keys,", len(catalog.rules), "key/profile pairs")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, cv.error) as error:
        sys.exit(str(error))
