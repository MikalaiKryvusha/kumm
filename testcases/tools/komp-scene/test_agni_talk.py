"""Run read, click, subtitle and archived checks on isolated fictional sessions."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_agni_talk as talk
from test_route_agni import Stand, probe, archive

PIN = "ab"*32


class Scene:
    def __init__(self, base, branch, *, lang="ru", fault=""):
        self.branch = branch
        self.fault = fault
        self.stand = Stand("d20" + lang + "47" + branch, lang)
        self.stand.archive = root = base/self.stand.run
        root.mkdir()
        self.probe = probe("nokey" if branch == "control" else "choice", lang=lang)
        self.camera = self.probe.route.cam
        self.camera.desk.run = root
        arm = list(talk.TOPICS).index(branch)
        self.probe.who.update(folder=str(root),session=f"{arm+1:016x}",pid=2100+arm,started=(100.+arm).hex())
        self.camera.desk.identity = dict(self.probe.who)
        (root/"channel-identity.json").write_text(json.dumps(self.probe.who), "utf8")
        (root/"labels_requested.json").write_text(json.dumps({"receipt":PIN}), "utf8")
        lines = talk.ag.agni326.dialogue()
        self.words = {n: lines[lang,n]["choice"] for n in (0x55E0,0x55E2,0x55E4,0x55E6)}
        self.answer = lines[lang,talk.TOPICS[branch]]["responses"].split(" / ")
        self.selected = []
        self.camera.lua = self.lua
        self.dialogue = talk.Talk(self.probe, self.stand, branch, PIN)

    def complete(self):
        f = self.probe.forms
        q = f.form(self.probe.prefix | 0x4772)
        f.words[q+0xB8] = 100
        f.words[q+0x78] = 3

    def lua(self, body, arg):
        phase = len(self.selected)
        verb = arg.split()[2]
        question, choices = self.probe.question, self.words
        if not phase:
            subtitle, immediate = "Hello", question
            options = ["Other", choices[0x55E2]]
        else:
            subtitle = question if phase == 1 else self.answer[-1]
            immediate = self.answer[-1] if self.fault == "skip" else self.answer[0]
            options = [choices[0x55E0]]
            if self.branch != "control" or self.fault == "early":
                options += [choices[0x55E6], choices[0x55E4]]
            if self.fault == "changed" and verb == "choose":
                options.reverse()
        if self.fault == "stale" and phase == 2:
            subtitle = self.answer[0]
        if self.fault == "offer" and phase == 1:
            immediate = archive(31).split("\t")[3]
        if self.fault == "hold" and verb == "choose":
            immediate = subtitle
        inputs = [f"{self.probe.prefix|0x20DC:08X}", self.probe.agni, subtitle, immediate,
                  talk.ag.agni326.END[self.stand.lang], str(len(options)), *options, body]
        result = subprocess.run(["lua", HERE/"agni_talk_fixture.lua", arg, self.fault], encoding="utf8",
                                input="\n".join(inputs), capture_output=True, timeout=5)
        if result.returncode:
            raise AssertionError(result.stderr)
        n = self.camera.desk.n
        self.camera.desk.n += 1
        stem = self.stand.archive/f"op{n:03}"
        job = dict(identity=self.probe.who, op="lua", arg=talk.ag_stand.desk.o.lua(body,arg)[1])
        for ext in (".json",".intent"):
            stem.with_suffix(ext).write_text(json.dumps(job), "utf8")
        if result.stderr:
            self.selected.append(result.stderr)
            if self.fault == "lost":
                raise TimeoutError("no response")
            if phase and self.branch != "control":
                self.complete()
            if self.fault == "lostKey":
                self.probe.forms.carried = 0
        stem.with_suffix(".out").write_text(json.dumps("OK "+result.stdout), "utf8")
        return result.stdout

    def finish(self):
        report = self.dialogue.run(lambda review: review["decision"])
        journal = talk.Talk(self.probe, self.stand, self.branch, PIN).journal()
        return self.stand, report, journal


class Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def test_control(self):
        scene = Scene(self.root, "control")
        result = scene.dialogue.run(lambda row: row["decision"])
        self.assertEqual(scene.selected, ["Насчёт Ремана…","Пока нет."])
        self.assertEqual(result["operations"][-1]["native"]["phase"], "nokey")
        self.assertEqual(talk.replay(scene.stand, result), result["answers"])

    def test_both_languages_and_arms(self):
        for lang in ("ru", "en"):
            pairs = [Scene(self.root, branch, lang=lang).finish() for branch in ("truth","comfort")]
            result = talk.compare(pairs)
            self.assertEqual(result["journal"], talk.ag.agni326.END[lang])
            self.assertEqual([len(x["subtitles"]) for x in result["replies"]], [2,2])
            self.assertNotEqual(result["replies"][0]["subtitles"], result["replies"][1]["subtitles"])
            self.assertEqual([pair[1]["operations"][-1]["native"]["carried"] for pair in pairs], [1,1])

    def test_approval_and_uncertainty(self):
        for fault in ("lost","lostKey","other","hidden","duplicateID","changed","skip","stale","wrongDecision"):
            (self.root/fault).mkdir()
            scene = Scene(self.root/fault, "truth", fault=fault)
            with self.subTest(fault=fault), self.assertRaises((TimeoutError,ValueError)):
                scene.dialogue.run(lambda row: "wrong" if fault == "wrongDecision" else row["decision"])
            with self.assertRaises(ValueError):
                scene.dialogue.run(lambda row: row["decision"])
            self.assertEqual(len(scene.selected), len(set(scene.selected)))
            if fault == "lost":
                self.assertEqual(len(scene.selected), 1)
            if fault == "wrongDecision":
                self.assertFalse(scene.selected)

    def test_no_ending_when_key_missing(self):
        scene = Scene(self.root, "control", fault="early")
        with self.assertRaisesRegex(ValueError, "ending without"):
            scene.dialogue.run(lambda row: row["decision"])
        self.assertEqual(scene.selected, ["Насчёт Ремана…"])

    def test_archived_evidence_and_tampering(self):
        left, right = [Scene(self.root, branch).finish() for branch in ("truth","comfort")]
        s, report, journal = left
        self.assertEqual(talk.compare([left,right])["state"], "matched")
        for key in ("ticket", "n", "native"):
            changed = deepcopy(report)
            last = changed["operations"][-1]
            if key == "native":
                last[key]["carried"] = 0
            else:
                last[key] = changed["operations"][0][key]
            with self.assertRaises(ValueError):
                talk.replay(s, changed)
        with self.assertRaises(ValueError):
            talk.compare([left,left])
        with self.assertRaises(ValueError):
            talk.compare([(s,report,right[2]),right])
        with self.assertRaises(ValueError):
            talk.compare([(s,report,dict(journal,journal="different")),right])
        intent = s.archive/"op002.intent"
        intent.write_bytes(intent.read_bytes()+b" ")
        with self.assertRaises(ValueError):
            talk.replay(s, report)

    def test_earlier_conversation_cannot_pass(self):
        recorded = archive(29).split("\t")
        clicked = archive(30)
        previous = archive(31).split("\t")
        self.assertEqual(clicked, "answered "+recorded[-1])
        self.assertIn("лекаря", previous[3])
        self.assertNotIn(previous[3], talk.ag.agni326.dialogue()["ru",0x55E4]["responses"])
        scene = Scene(self.root, "truth", fault="offer")
        with self.assertRaisesRegex(ValueError, "missed, wrong or reordered"):
            scene.dialogue.run(lambda row: row["decision"])
        self.assertEqual(len(scene.selected), 2)

    def test_journal_needs_one_actual_entry(self):
        for fault in ("popup", "duplicate"):
            (self.root/fault).mkdir()
            scene = Scene(self.root/fault, "comfort", fault=fault)
            with self.assertRaises(ValueError):
                scene.finish()


if __name__ == "__main__":
    unittest.main(verbosity=2)
