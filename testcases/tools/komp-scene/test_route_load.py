"""Replay both reviews from closed archives. Write only in an isolated test folder."""

import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_load as load
import route_stand as stand


class Prompt:
    def __init__(self, path, run="d19ru47a", lang="ru"):
        self.path, self.lang = path, lang
        self.original = stand.WORK/"coord33/runs"/run
        old = stand.pre.decode((self.original/"channel-identity.json").read_bytes())
        self.who = dict(old, folder=str(path))
        self.sha = stand.pre.decode((self.original/"labels_requested.json").read_bytes())["receipt"]
        for name in ("menu.webp", "manual_0_review.txt", "labels_requested.json"):
            self.copy(name)
        binding = path/"channel-identity.json"
        binding.write_bytes(json.dumps(self.who).encode())
        shutil.copystat(self.original/binding.name, binding)
        self.now = (path/"labels_requested.json").stat().st_mtime + 1

    def copy(self, name):
        shutil.copy2(self.original/name, self.path/name)

    def advance(self):
        for p in self.original.iterdir():
            if ((p.name.startswith("manual_") and p.stem.split("_")[1].isdigit()
                 and not p.name.endswith("_confirm.txt")) or p.name.startswith("list_")
                    or p.name in ("choice.webp", "dialog.txt", "labels_approved.json")):
                self.copy(p.name)
        self.now = (self.path/"dialog.txt").stat().st_mtime + 1

    def read(self, gate):
        return load.inspect(self.path, gate, self.who, self.sha, self.lang, "SynthVoiceRu", self.now)


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=HERE if HERE.is_relative_to(stand.WORK) else stand.WORK)
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.prompt = Prompt(self.folder)

    def test_exact_once_each(self):
        for gate in ("labels", "dialog"):
            request, image, dest = load.GATES[gate]
            with patch.object(load.time, "sleep", side_effect=AssertionError("ready gate must not sleep")):
                load.wait(self.folder, gate, 0)
            result, raw = self.prompt.read(gate)
            self.assertEqual(raw, (self.prompt.original/dest).read_bytes())
            self.assertEqual(result["frame"], str(self.folder/image))
            captured = []
            rename = os.rename

            def check(stage, final):
                self.assertEqual(stage.parent, final.parent)
                self.assertFalse(final.exists())
                captured.append(stage.read_bytes())
                rename(stage, final)

            with patch.object(os, "rename", check):
                load.publish(self.folder, gate, result["decision"], lambda: self.prompt.read(gate))
                with self.assertRaises(ValueError):
                    load.publish(self.folder, gate, result["decision"], lambda: self.prompt.read(gate))
            self.assertEqual(captured, [raw])
            self.assertEqual((self.folder/dest).read_bytes(), (self.folder/request).read_bytes())
            if gate == "labels":
                self.prompt.advance()
            else:
                self.assertTrue(raw.endswith(b" "))

    def test_by_words_alone(self):
        """Both steps without a person, and a stop before the approval as soon as one word is another."""
        def waiting(folder, gate, seconds):
            if gate == "dialog":
                self.prompt.advance()
            load.wait(folder, gate, 0)
        load.by_words(self.folder, self.prompt.read, 0, waiting)
        for request, _, dest in load.GATES.values():
            self.assertEqual((self.folder/dest).read_bytes(), (self.folder/request).read_bytes())

    def test_by_words_refuses_another_save(self):
        def waiting(folder, gate, seconds):
            if gate == "dialog":
                self.prompt.advance()
                name, = [p for p in folder.glob("manual_*_select.txt")]
                kept = name.stat()
                name.write_bytes(name.read_bytes().replace(b"komp044 1", b"quicksave"))
                os.utime(name, ns=(kept.st_atime_ns, kept.st_mtime_ns))
        with self.assertRaisesRegex(ValueError, "wrong step"):
            load.by_words(self.folder, self.prompt.read, 0, waiting)
        self.assertFalse((self.folder/load.GATES["dialog"][2]).exists())

    def test_wrong_input_and_expiry(self):
        p = self.prompt
        for key in ("boot", "receipt", "observed", "voice", "slot", "slot_sha"):
            name = "labels_requested.json"
            target = self.folder/name
            doc = stand.pre.decode(target.read_bytes())
            doc[key] += "!"
            target.write_bytes(json.dumps(doc, ensure_ascii=False, sort_keys=True).encode())
            with self.assertRaisesRegex(ValueError, "title review"):
                p.read("labels")
            p.copy(name)
        p.now += 239
        with self.assertRaisesRegex(ValueError, "stale"):
            p.read("labels")
        p.now -= 0.1
        self.assertEqual(p.read("labels")[0]["prompt"], ["Загрузить", "Новая игра"])
        with self.assertRaises(TimeoutError):
            load.wait(self.folder, "dialog", 0)

    def test_replacements_at_dispatch(self):
        p = self.prompt
        decision = p.read("labels")[0]["decision"]
        with self.assertRaisesRegex(ValueError, "wrong review"):
            load.publish(self.folder, "labels", "a1"*32, lambda: p.read("labels"))
        reads = []

        def observe():
            if reads:
                frame = self.folder/"menu.webp"
                data = frame.read_bytes()
                frame.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
                shutil.copystat(p.original/frame.name, frame)
            reads.append(1)
            return p.read("labels")

        with self.assertRaisesRegex(ValueError, "changed prompt"):
            load.publish(self.folder, "labels", decision, observe)
        self.assertFalse((self.folder/"labels_approved.json").exists())
        self.assertTrue((self.folder/"labels_approved.json.prepare").exists())
        p.copy("menu.webp")
        with self.assertRaises(FileExistsError):
            load.publish(self.folder, "labels", decision, lambda: p.read("labels"))

    def test_dialog_history(self):
        p = self.prompt
        key = p.read("labels")[0]["decision"]
        p.advance()
        with self.assertRaisesRegex(ValueError, "wrong review"):
            load.publish(self.folder, "dialog", key, lambda: p.read("dialog"))
        for name in ("labels_approved.json", "manual_5_select.txt", "list_expand_1.txt",
                     "manual_6_dialog.txt", "dialog.txt", "choice.webp"):
            target = self.folder/name
            target.write_bytes(target.read_bytes() + b"!")
            with self.assertRaises(ValueError):
                p.read("dialog")
            p.copy(name)
        self.assertEqual(p.read("dialog")[0]["prompt"][0], load.SLOT)
        (self.folder/"entry.failed").touch()
        with self.assertRaises(ValueError):
            p.read("dialog")

    def test_english_words_with_ru_culture(self):
        en = self.folder/"en"
        en.mkdir()
        prompt = Prompt(en, "d19en46c", "en")
        self.assertEqual(prompt.read("labels")[0]["prompt"], ["Load", "New"])
        prompt.advance()
        self.assertIn("load this game", prompt.read("dialog")[0]["prompt"][1])
        prompt.lang = "ru"
        with self.assertRaises(ValueError):
            prompt.read("dialog")


if __name__ == "__main__":
    unittest.main(verbosity=2)
