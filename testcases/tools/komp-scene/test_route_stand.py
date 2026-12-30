"""Offline checks for a build-bound stand. No launcher, approvals or live input."""

from datetime import datetime
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_stand as r
from test_game_route import GameRoute, Camera, Forms, D2, CRATE

PRIOR = r.WORK/"coord33/runs/d19ru47a"
OLD = r.WORK/"coord46/paired"
RUN = "d20ru47offline"


def scratch():
    return tempfile.TemporaryDirectory(dir=HERE if HERE.is_relative_to(r.WORK) else r.WORK)


def fake_install(stand, temp):
    """Render inert test data in an isolated tree. No installed paths as write targets."""
    game, copies = temp/"game", temp/"copies"
    doc = r.pre.decode((OLD/"installation.json").read_bytes())
    doc["recipeId"] = stand.recipe
    for row in doc["files"]:
        row["sha256"] = stand.items[row["path"]]["sha256"]
    raw = json.dumps(doc).encode()
    for folder in (copies, game/".komp"):
        folder.mkdir(parents=True)
        for name in r.RECEIPTS:
            (folder/name).write_bytes(raw)
    item = stand.items[r.DATA+r.HEART]
    dest = game/item["path"]
    dest.parent.mkdir(parents=True)
    dest.write_bytes((stand.pack/item["source"]).read_bytes())
    stand.folder = temp/"private"/"test"/"candidates"/stand.run
    return game, copies, r.digest(raw)


class StandTests(unittest.TestCase):
    def test_profile_matrix(self):
        for lang, voice, count, slot in (("ru", "SynthVoiceRu", 901, 111), ("en", "original", 806, 107),
                                         ("en", "SynthVoiceRu", 878, 108), ("ru", "original", 829, 110)):
            stand = r.Stand(f"d20{lang}47offline", lang, voice)
            self.assertEqual((stand.count, stand.slot), (count, slot))
            files = stand.template()
            self.assertEqual(len(files), 7)
            self.assertIn(b"REVIEW_REQUIRED", files["manual19.py"])
            self.assertIn(f"=={count}".encode(), files["start19.ps1"])
            self.assertIn(r.stack.STACK.rstrip(), r.stack.body(files["menu19.py"]))
            self.assertIn(r.digest(files["manual19.py"]).encode(), files["stand19.py"])
            self.assertIn(stand.run.encode(), files["start19.ps1"])
            self.assertIn(b"komp051/d20", files["manual19.py"])
            for raw in files.values():
                self.assertNotIn(r.stack.base.D19.encode(), raw)
                self.assertNotIn(b"komp051/d19", raw)

    def test_later_build_uses_current_order_and_count(self):
        cat = r.pre.decode((r.WORK/"komp051/d20/catalog.json").read_bytes())
        profile, = [p for p in cat["profiles"] if p["id"] == "full" and p["language"] == "ru"]
        profile["plugins"].insert(20, "TestPlugin.esp")
        key = "test/new"
        cat["artifacts"][key] = dict(path=r.DATA + "TestPlugin.esp", source="payload/" + "12"*32,
                                     sha256="12"*32, size=1, original=None)
        profile["artifacts"].append(key)
        raw = json.dumps(cat).encode()
        with scratch() as tmp, patch.object(r, "WORK", Path(tmp)):
            pack = Path(tmp)/"komp051/d21"
            pack.mkdir(parents=True)
            (pack/"catalog.json").write_bytes(raw)
            stand = r.Stand("d21ru47test", "ru", catalog_sha=r.digest(raw))
            self.assertEqual((stand.count, stand.slot), (902, 112))
            files = stand.template()
            self.assertIn(b"==902", files["start19.ps1"])
            self.assertIn(b"komp051/d21", files["manual19.py"])
            self.assertIn(stand.recipe.encode(), files["base19.py"])
            self.assertEqual(stand.post.clients("ru", stand.voice, None).recipe, stand.recipe)
            with self.assertRaisesRegex(ValueError, "changed catalog"):
                r.Stand("d21ru47test", "ru", catalog_sha="12"*32)
            # The digest beside an accepted build stands for the argument. Without it, or with another one, the build is refused.
            with self.assertRaisesRegex(ValueError, "no accepted digest"):
                r.Stand("d21ru47test", "ru")
            (pack/"accepted.sha256").write_text("12"*32, "ascii")
            with self.assertRaisesRegex(ValueError, "changed catalog"):
                r.Stand("d21ru47test", "ru")
            (pack/"accepted.sha256").write_text(r.digest(raw) + chr(10), "ascii")
            self.assertEqual(r.Stand("d21ru47test", "ru").recipe, r.digest(raw))

    def test_new_and_obsolete_real_receipts(self):
        copies = r.WORK/"coord47/pair20"
        sha = "ca0c82373de1be77af9b3bf7b1e08bc9d2baaaa00aec7a371087a5f067d7c825"
        stand = r.Stand(RUN, "ru")
        raw = r._pair(copies)
        doc, rows = r.pre.validate(stand.pack, raw, stand.recipe, sha)
        self.assertEqual((doc["language"], doc["voice"], len(rows)), ("ru", "SynthVoiceRu", 901))
        with self.assertRaisesRegex(ValueError, "Receipt identity"):
            r.pre.validate(r.WORK/"komp051/d19", raw, r.stack.base.D19, sha)

    def test_wrong_recipe_and_spent_names(self):
        for name, recipe in (("d19ru47a", None), ("d20en47a", None), ("d20ru../xx", None),
                             ("d20ru47demo", r.stack.base.D19), ("d99ru47test", None),
                             ("d21ru47test", r.D20)):
            with self.assertRaises(ValueError):
                r.Stand(name, "ru", catalog_sha=recipe)
        with self.assertRaisesRegex(ValueError, "Receipt identity"):
            r.Stand(RUN, "ru").installed(OLD, r.digest((OLD/"installation.json").read_bytes()))

    def test_bound_once_and_recheck(self):
        stand = r.Stand(RUN, "ru")
        with scratch() as tmp:
            root = Path(tmp)
            game, copies, sha = fake_install(stand, root)
            with patch.object(r, "GAME", game), patch.object(r, "WORK", root):
                folder, files = stand.bound(copies, sha, stage=True)
                self.assertEqual(stand.post.bound(RUN, "ru", stand.voice, copies, sha), (folder, files))
                self.assertEqual(stand.post.D19, stand.recipe)
                self.assertEqual(stand.post.PACK19, stand.pack)
                self.assertIn(sha.encode(), files["manual19.py"])
                with self.assertRaisesRegex(ValueError, "used name"):
                    stand.bound(copies, sha, stage=True)
                with self.assertRaisesRegex(ValueError, "wrong post"):
                    stand.post.bound(RUN, "en", stand.voice, copies, sha)
                (folder/"stand19.py").write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "changed stand"):
                    stand.bound(copies, sha)
                (folder/"stand19.py").write_bytes(files["stand19.py"])
                self.assertEqual(stand.bound(copies, sha), (folder, files))

    def test_independent_receipts_and_live_content(self):
        stand = r.Stand(RUN, "ru")
        with scratch() as tmp:
            root = Path(tmp)
            game, copies, sha = fake_install(stand, root)
            with patch.object(r, "GAME", game):
                with self.assertRaisesRegex(ValueError, "pin"):
                    stand.installed(copies, "1" + sha[1:] if sha[0] != "1" else "0" + sha[1:])
                for folder in (game/".komp", copies):
                    for name in r.RECEIPTS:
                        p = folder/name
                        raw = p.read_bytes()
                        p.write_bytes(raw + b" ")
                        with self.assertRaisesRegex(ValueError, "pair differs"):
                            stand.installed(copies, sha)
                        p.write_bytes(raw)
                with self.assertRaisesRegex(ValueError, "wrong Full"):
                    r.Stand("d20en47demo", "en").installed(copies, sha)
                with self.assertRaisesRegex(ValueError, "wrong Full"):
                    r.Stand(RUN, "ru", "original").installed(copies, sha)
                (game/r.DATA/r.HEART).write_bytes(b"old placement")
                with self.assertRaisesRegex(ValueError, "settlement"):
                    stand.installed(copies, sha)
                self.assertFalse(stand.folder.exists())

    def test_lease_change_and_expiry(self):
        saved = (r.WORK/"coord33/control/d19ru47a.lease").read_bytes()
        doc = dict(who="kumm-pack15", what="KOMP_d19ru47a", since="2026-12-30T14:55:47+03:00",
                   until="2026-12-30T15:55:47+03:00")
        end = datetime.fromisoformat(doc["until"]).timestamp()
        with scratch() as tmp, patch.object(r.time, "time", return_value=end-0.01) as now:
            path = Path(tmp)/"lease"
            path.write_text(json.dumps(doc))
            check = r._lease_check(path, PRIOR.name, saved)
            self.assertEqual(check(), saved)
            with self.assertRaises(ValueError):
                r._lease_check(path, RUN, saved)
            with self.assertRaises(ValueError):
                r._lease_check(path, PRIOR.name, saved+b"!")
            now.return_value = end
            with self.assertRaises(ValueError):
                check()
            now.return_value = end - 1
            path.write_text(json.dumps(doc | {"pid": 47}))
            with self.assertRaises(ValueError):
                check()

    def test_history_and_terminal_rejection(self):
        stand = r.Stand(RUN, "ru")
        who = r.pre.decode((PRIOR/"channel-identity.json").read_bytes())
        log = r.WORK/"komp_remote"/(who["session"] + ".jsonl")
        before_exit = b"".join(log.read_bytes().splitlines(keepends=True)[:-2])
        read = Path.read_bytes
        with patch.object(Path, "read_bytes", lambda p: before_exit if p == log else read(p)):
            rows, pin = stand.post.history(PRIOR, who, 31, 36)
            self.assertEqual(len(rows), 5)
            self.assertEqual(pin, "55550196a4ba0784213b7e08820d0de9302888e0c086ffacb42bf8cdb32c6ea8")
            api = stand.post.clients("ru", stand.voice, None)
            self.assertEqual(api.prefix(who, 31, rows)[-1], rows[-1][-1])
            with self.assertRaises(ValueError):
                api.o.entry(PRIOR)
        with self.assertRaisesRegex(ValueError, "unmatched dispatch"):
            stand.post.history(PRIOR, who, 31, 36)

    def test_reuse_actual_camera_body(self):
        class Replay:
            def __init__(self):
                self.inputs = iter([Camera(), Camera(29)])

            def ready(self):
                pass

            def call(self, op, args):
                if op != "lua":
                    raise AssertionError(op)
                return next(self.inputs).lua(*args)

        route = GameRoute(r.desk.client.Camera(Replay(), None))
        self.assertEqual(route.target(Forms(D2), **D2)["state"], "locked")
        self.assertEqual(route.target(Forms(CRATE), **CRATE)["state"], "ready")
        self.assertEqual(len(route.calls), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
