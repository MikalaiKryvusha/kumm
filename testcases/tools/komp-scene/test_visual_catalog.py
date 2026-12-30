"""Exercise the visual catalog from KUMM against independent archived frames."""
import json
from pathlib import Path
from statistics import median
import sys
import tempfile
from time import perf_counter_ns
import unittest
from unittest.mock import patch

import cv2 as cv
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import visual_catalog as vc


RU = "d19/ru/1280x720/default/keyboard"
MENU = "d19/ru/1600x900/default/keyboard"
EN = "d19/en/1600x900/default/keyboard"
FRAMES = Path("F:/ai_sandbox/KUMM_TEMP/coord34/d19ru47a")
RUNS = Path(".work/coord33/runs")


def read(path):
    return cv.imread(str(path))


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        vc.STORE.parent.mkdir(parents=True, exist_ok=True)
        cls.tmp = tempfile.TemporaryDirectory(dir=vc.STORE.parent)
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.folder = Path(cls.tmp.name)
        cls.catalog = vc.Catalog(store=cls.folder / "images")
        cls.catalog.build()

    def test_owner_queries_and_tsv(self):
        c = self.catalog
        for query in ("Замок", "СУНДУК", "заперт", "container.lock", "замок сундук"):
            self.assertEqual(c.find(query), ["container.lock"])
        self.assertIn("load.folded", c.find("СВЕРНУТА"))
        self.assertEqual(c.find("свёрнута"), c.find("свернута"))
        self.assertEqual(c.find("несуществующий"), [])
        self.assertEqual(c.tsv(), vc.INDEX.with_suffix(".tsv").read_text("utf8"))
        lines = [line.split("\t") for line in c.tsv().splitlines()]
        self.assertTrue(all(len(line) == 4 for line in lines))
        self.assertEqual([line[0] for line in lines], sorted(c.items))
        self.assertEqual(c.find("Кнопка «Да»"), ["exit.yes"])

    def test_shared_arrow_exact_profiles(self):
        c = self.catalog
        self.assertEqual(len(c.items["load.folded"]["variants"]), 1)
        self.assertEqual(c.path(c.rules["load.folded", MENU]), c.path(c.rules["load.folded", EN]))
        self.assertEqual(len(set(c.path(rule) for rule in c.rules.values())),
                         len(list(c.store.glob("*.webp"))))
        for profile, run in ((MENU, "d19ru47a"), (EN, "d19en46c")):
            arrow = c.part("load.folded", profile)
            hit = arrow.inspect(vc.cut(read(RUNS / run / "rows_open_0.webp"), arrow.region))
            self.assertEqual(hit.kind, "match")
            self.assertEqual(hit.dx, 0 if profile == MENU else 40)
        for key, profile in (("bad.key", RU), ("container.lock", EN),
                             ("exit.yes", MENU.replace("keyboard", "gamepad")),
                             ("exit.no", MENU.replace("default", "150"))):
            with self.assertRaises(ValueError):
                c.part(key, profile)

    def test_region_only_and_duplicate(self):
        c = vc.Catalog(store=self.catalog.store)
        ref = read(FRAMES / "2266.webp")
        lock = c.part("container.lock", RU)
        area = vc.cut(ref, lock.region).copy()
        with patch.object(Path, "read_bytes", side_effect=AssertionError("unexpected file read")), \
                patch.object(cv, "imdecode", side_effect=AssertionError("unexpected decode")):
            self.assertIs(c.part("container.lock", RU), lock)
            self.assertEqual(lock.inspect(area).kind, "match")
            self.assertEqual(lock.inspect(ref).kind, "invalid_frame")
            self.assertEqual(lock.inspect(area[:-1]).kind, "invalid_frame")
            self.assertEqual(lock.inspect(np.zeros_like(area)).kind, "unknown")
            area[44:61, 4:19] = area[44:61, 96:111]
            self.assertEqual(lock.inspect(area).kind, "ambiguous")

    def test_add_and_repair_in_private_store(self):
        index = self.folder / "scratch.json"
        c = vc.Catalog(index, self.folder / "private", create=True)
        args = ("container.lock", "HUD", self.catalog.items["container.lock"]["description"],
                RU, FRAMES/"1111.webp", FRAMES/"2266.webp", FRAMES/"2375.webp", (607, 464, 15, 17))
        c.add(*args)
        saved = index.read_bytes()
        path = c.path(c.rules["container.lock", RU])
        lossless = path.read_bytes()
        self.assertEqual(lossless[12:16], b"VP8L")
        self.assertTrue(np.array_equal(read(path), read(FRAMES / "1111.webp")[464:481, 607:622]))
        path.write_bytes(b"damaged")
        with self.assertRaises(ValueError):
            c.part("container.lock", RU)
        c.build()
        self.assertEqual(path.read_bytes(), lossless)
        for change in ({"threshold": 0.99}, {"pad": (5000, 0)}):
            with self.assertRaises(ValueError):
                c.add(*args, **change)
        with self.assertRaises(ValueError):
            c.add(*args[:2], "Иное описание", *args[3:])
        with self.assertRaises(ValueError):
            c.add(*args[:6], args[5], args[7])
        c.add(*args)
        self.assertEqual(index.read_bytes(), saved)
        self.assertEqual(index.with_suffix(".tsv").read_text("utf8"), c.tsv())

    def test_reject_ambiguous_metadata_and_stale_evidence(self):
        path = self.folder / "invalid.json"
        c = self.catalog
        path.write_text('{"version":1,"version":1}', "utf8")
        with self.assertRaises(ValueError):
            vc.Catalog(path)
        doc = json.loads(vc.INDEX.read_text("utf8"))
        rule = doc["items"]["container.lock"]["variants"][0]
        rule["description"] = "Лишняя подпись"
        path.write_text(json.dumps(doc), "utf8")
        with self.assertRaises(ValueError):
            vc.Catalog(path)
        del rule["description"]
        doc["sources"][rule["source"]] = "0"*64
        path.write_text(json.dumps(doc), "utf8")
        with self.assertRaisesRegex(ValueError, "Changed evidence"):
            vc.Catalog(path, c.store).build()

    def test_hot_lookup(self):
        c = self.catalog
        for key, profile, source in [("container.lock", RU, FRAMES/"2266.webp"),
                                     ("exit.warning", MENU, RUNS/"d19ru47a/menu44_confirm.webp")]:
            area = vc.cut(read(source), c.part(key, profile).region).copy()
            times = []
            for _ in range(32):
                start = perf_counter_ns()
                result = c.part(key, profile).inspect(area)
                times.append((perf_counter_ns() - start) / 1e6)
                self.assertEqual(result.kind, "match")
            print(key, "BGR", area.shape, "median ms", round(median(times[1:]), 3))


if __name__ == "__main__":
    cv.setNumThreads(1)
    unittest.main()
