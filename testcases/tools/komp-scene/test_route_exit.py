"""Exercise the desk on archived data only. No live receiver or active run."""

import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_exit as tool
import route_stand as r

RUN = r.WORK/"coord33/runs/d19ru47a"
COPIES = r.WORK/"coord45/quality45/release/switch314/lang46c-back"
SHA = "8383df477df948835b9bbf08af5b806d9f2bb5779fc5574654c36869956f073f"
WHO = r.pre.decode((RUN/"channel-identity.json").read_bytes())
LOG = r.WORK/"komp_remote"/(WHO["session"] + ".jsonl")
EVENTS = LOG.read_bytes().splitlines(keepends=True)
EXISTS, READ = Path.exists, Path.read_bytes
# A real NTFS tick where st_mtime rounds below st_mtime_ns / 1e9.
EPOCH_NS = 1_798_633_200_000_001_700


def stamp(path, instant):
    os.utime(path, ns=(instant, instant))
    if path.stat().st_mtime_ns != instant:
        raise AssertionError("cannot reproduce the fixture chronology")


class Replay:
    archive, recipe, lang, voice = RUN, r.stack.base.D19, "ru", "SynthVoiceRu"

    def __init__(self):
        self.cursor = 31
        self.sent = []
        self.post = r.Stand("d20ru47replay", self.lang).post
        self.api = self.post.clients(self.lang, self.voice, SHA)
        self.api.o.identity = lambda *args: WHO
        self.api.operate = self.publish
        self.api.guard = self.guard
        self.post.clients = lambda *args: self.api
        self.bad = None

    def bound(self, copies, sha):
        r.need(copies == COPIES and sha == SHA, "binding")
        return COPIES, {name: READ(COPIES/name) for name in r.RECEIPTS}

    def guard(self, folder, actor, start, n):
        r.need(folder == RUN and actor == WHO and start == 31 and n == self.cursor, "partial or spent")

    def read(self, path):
        if path == LOG:
            return b"".join(EVENTS[:len(EVENTS) - 2*(37-self.cursor)])
        if path == self.bad:
            return READ(path)[:-1]
        return READ(path)

    def exists(self, path):
        if path == RUN/tool.PAGE:
            return self.cursor > 33
        if path == RUN/tool.QUESTION:
            return self.cursor > 35
        return EXISTS(path)

    def publish(self, job, verified):
        self.guard(RUN, WHO, job.start, job.index)
        verified(RUN, WHO)
        rows, pin = self.post.history(RUN, WHO, 31, self.cursor)
        r.need(pin == job.history_sha, "history changed")
        arg = self.api.next_args(WHO, 31, self.cursor, job.op, rows, job.approve_review, job.approve_dialog)
        raw = READ(RUN/f"op{self.cursor:03}.json")
        r.need(r.pre.decode(raw) == dict(op=job.op, identity=WHO, arg=arg), "archived job mismatch")
        self.sent.append(job.op)
        self.cursor += 1

    def invoke(self, phase, **approval):
        args = tool.parse([phase, RUN.name, "ru", WHO["session"], str(WHO["pid"]), WHO["started"],
                           "31", "--copies", str(COPIES), "--sha", SHA])
        vars(args).update(approval)
        with patch.object(Path, "exists", lambda p: self.exists(p)), \
                patch.object(Path, "read_bytes", lambda p: self.read(p)):
            return tool.run(self, args)


class Tests(unittest.TestCase):
    def setUp(self):
        self.replay = Replay()

    def test_two_independent_decisions(self):
        r = self.replay
        page = r.invoke("page")
        self.assertEqual(page, r.invoke("review-page"))
        self.assertEqual(r.sent, ["menu_world", "menu_pause", "menu_page"])
        for approval in ({}, {"approve_page": "a1"*32}, {"approve_page": page["page"], "approve_review": 35}):
            with self.assertRaises(ValueError):
                r.invoke("question", **approval)
        self.assertEqual(len(r.sent), 3)
        question = r.invoke("question", approve_page=page["page"])
        self.assertEqual(question, r.invoke("review-question"))
        self.assertEqual(r.sent[3:], ["menu_open", "menu_review"])
        consent = {"approve_" + k: question[k] for k in ("page", "question", "dialog", "review")}
        for key, wrong in (("page", "1f"*32), ("question", None), ("question", "2e"*32),
                           ("dialog", question["dialog"] + "!"), ("review", 34)):
            with self.assertRaises(ValueError):
                r.invoke("exit", **(consent | {"approve_" + key: wrong}))
        self.assertEqual(len(r.sent), 5)
        self.assertEqual(r.invoke("exit", **consent)["state"], "submitted")
        with self.assertRaises(ValueError):
            r.invoke("exit", **consent)
        self.assertEqual(r.sent.count("menu_exit"), 1)

    def test_bad_frame_or_partial_phase(self):
        r = self.replay
        r.bad = RUN/tool.PAGE
        with self.assertRaisesRegex(ValueError, "frame"):
            r.invoke("page")
        self.assertEqual(len(r.sent), 3)
        with self.assertRaisesRegex(ValueError, "spent"):
            r.invoke("page")
        self.assertEqual(len(r.sent), 3)

    def test_no_replay_after_unknown_step(self):
        r = self.replay
        r.bad = RUN/"op032.out"
        with self.assertRaises(ValueError):
            r.invoke("page")
        self.assertEqual(len(r.sent), 2)
        with self.assertRaises(ValueError):
            r.invoke("page")
        self.assertEqual(len(r.sent), 2)

    def test_changed_question(self):
        r = self.replay
        page = r.invoke("page")
        q = r.invoke("question", approve_page=page["page"])
        r.bad = RUN/tool.QUESTION
        with self.assertRaisesRegex(ValueError, "frame"):
            r.invoke("exit", approve_page=q["page"], approve_question=q["question"],
                     approve_review=q["review"], approve_dialog=q["dialog"])
        self.assertEqual(len(r.sent), 5)

    def test_real_english_dialog_and_wrong_language(self):
        folder = r.WORK/"coord33/runs/d19en46c"
        who = r.pre.decode((folder/"channel-identity.json").read_bytes())
        log = r.WORK/"komp_remote"/(who["session"] + ".jsonl")
        events = b"".join(READ(log).splitlines(keepends=True)[:-2])
        receipt = r.pre.decode((folder/"labels_requested.json").read_bytes())["receipt"]
        stand = r.Stand("d20en47replay", "en")
        api = stand.post.clients("en", stand.voice, receipt)
        with patch.object(Path, "read_bytes", lambda p: events if p == log else READ(p)):
            rows, prefix = stand.post.history(folder, who, 39, 44)
            proof = tool.reviews(folder, 39, rows, prefix, r.stack.base.D19, receipt)
            self.assertEqual(set(proof), {"page", "question"})
            token = api.prefix(who, 39, rows)[-1]
            self.assertTrue(token.endswith("|Yes|No|#"))
            arg = api.next_args(who, 39, 44, "menu_exit", rows, 43, token)
            self.assertEqual(arg, r.pre.decode(READ(folder/"op044.json"))["arg"])
            with self.assertRaises(ValueError):
                self.replay.api.prefix(who, 39, rows)
            with self.assertRaises(ValueError):
                api.guard(folder, who, 39, 44)

    def test_journal_rejects_dispatch_before_intent(self):
        boot = WHO["session"]
        event = dict(session=boot, id="a"*32, action="tempmenu")
        chain = [(("lua", []), "answer", EPOCH_NS, EPOCH_NS + 30_000_000, 1)]
        reply = dict(event, stage="reply", at=(EPOCH_NS + 20_000_000)/1e9, late=False, status="OK")
        journal = self.replay.post.o.journal
        for too_early in (1798633200.0000017, (EPOCH_NS - 1_000_000)/1e9):
            with self.assertRaisesRegex(ValueError, "mismatched receiver record"):
                journal([dict(event, stage="dispatch", at=too_early), reply], chain, boot)
        journal([dict(event, stage="dispatch", at=(EPOCH_NS + 10_000_000)/1e9), reply], chain, boot)

    def test_existing_publisher_in_isolated_directory(self):
        # Test the original publisher and guards with a private host, directory and journal.
        with tempfile.TemporaryDirectory(dir=HERE if HERE.is_relative_to(r.WORK) else r.WORK) as tmp:
            root = Path(tmp).resolve()
            name = "d20ru47replay"
            folder = root/"coord33/runs"/name
            folder.mkdir(parents=True)
            actor = dict(WHO, folder=str(folder), session="0123456789abcdef")
            (folder/"channel-identity.json").write_text(json.dumps(actor), "utf8")
            (folder/"active").write_text("replay", "utf8")
            stamp(folder/"active", EPOCH_NS - 20_000_000)
            journal = root/"komp_remote"/(actor["session"] + ".jsonl")
            journal.parent.mkdir()
            journal.touch()
            stand = r.Stand(name, "ru")
            api = stand.post.clients("ru", stand.voice, SHA)
            stand.archive = folder
            stand.bound = self.replay.bound
            stand.post.clients = lambda *a: api
            api.o.identity = lambda *a: actor
            api.o.entry = lambda p: r.need(p == folder, "foreign entry")
            host = SimpleNamespace(current=lambda: None, i=SimpleNamespace(identity=lambda p: actor),
                                   sha=lambda p: "test", MAIN=None, NEW="test")
            published = []

            def receive(stage, job):
                self.assertEqual(stage.parent, folder)
                self.assertEqual(job.parent, folder)
                self.assertFalse(job.exists())
                os.rename(stage, job)
                raw = job.read_bytes()
                row = r.pre.decode(raw)
                index = len(published)
                self.assertEqual(job.name, f"op{index+1:03}.json")
                self.assertEqual(row["op"], api.ORDER[index])
                self.assertEqual(row["identity"], actor)
                published.append(row["op"])
                # The receiver and filesystem clocks are simulated. Give each event its own
                # instant inside the intent/output interval, independent of host timing.
                intent = EPOCH_NS + index * 100_000_000
                stamp(job, intent - 10_000_000)
                job.with_suffix(".intent").write_bytes(raw)
                stamp(job.with_suffix(".intent"), intent)
                if index == 5:
                    self.assertEqual(row["arg"]["review"], 5)
                    return
                event = dict(session=actor["session"], id=f"{index:032x}", action="tempmenu")
                with journal.open("a", encoding="utf8") as log:
                    print(json.dumps(dict(event, stage="dispatch", at=(intent+10_000_000)/1e9)), file=log)
                    print(json.dumps(dict(event, stage="reply", at=(intent+20_000_000)/1e9,
                                          late=False, status="OK")), file=log)
                if index in (2, 4):
                    image = tool.PAGE if index == 2 else tool.QUESTION
                    # Preserve the archived compressed stream byte for byte. Never re-encode.
                    (folder/image).write_bytes((RUN/image).read_bytes())
                    stamp(folder/image, intent + 30_000_000)
                job.with_suffix(".out").write_bytes((RUN/f"op{31+index:03}.out").read_bytes())
                stamp(job.with_suffix(".out"), intent + 40_000_000)

            def invoke(phase, **approval):
                args = tool.parse([phase, name, "ru", actor["session"], str(actor["pid"]), actor["started"],
                                   "1", "--copies", str(COPIES), "--sha", SHA])
                vars(args).update(approval)
                return tool.run(stand, args)

            virtual_os = SimpleNamespace(name="nt", path=os.path, rename=receive)
            with patch.dict(sys.modules, {"shore_route44": host}), \
                 patch.dict(api.operate.__globals__, {"W": root, "os": virtual_os}), \
                 patch.dict(stand.post.history.__globals__, {"W": root}), \
                 patch.object(sys, "path", sys.path.copy()), contextlib.redirect_stdout(io.StringIO()):
                page = invoke("page")
                self.assertEqual(len(published), 3)
                question = invoke("question", approve_page=page["page"])
                self.assertEqual(len(published), 5)
                result = invoke("exit", **{"approve_"+k: question[k] for k in ("page","question","dialog","review")})
                self.assertEqual(result["state"], "submitted")
                self.assertEqual(len(published), 6)
                self.assertFalse((folder/"op006.out").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
