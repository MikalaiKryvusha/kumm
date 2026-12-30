"""Offline transitions for Agni. No body activation, item transfer or dialogue selection."""

import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_agni as ag
from route_stand import Stand

EARLIER = ag.WORK/"coord33/runs/d19ru46b"


def archive(n):
    base = EARLIER/f"op{n:03}"
    assert base.with_suffix(".json").read_bytes() == base.with_suffix(".intent").read_bytes()
    return json.loads(base.with_suffix(".out").read_bytes()).removeprefix("OK ")


class Desk:
    def __init__(self, stand):
        self.identity = {"session": "replay"}
        self.run = stand.archive
        self.n = 1

    def ready(self):
        pass


class Replay:
    def __init__(self, stand, phase, fault=""):
        self.desk = Desk(stand)
        self.fault = fault
        self.calls = []
        self.inputs = []
        self.lang = stand.lang
        self.actor = "body" if phase in ("direct", "before", "untaken", "taken") else "speaker"
        self.ref = stand.slot << 24 | (0x4775 if self.actor == "body" else 0x20DC)
        self.mounted = 0x3B302 if self.actor == "body" else 0x234B7

    def lua(self, body, arg):
        self.calls.append(arg)
        lines = ag.agni326.dialogue()
        title, action, key, speaker, talk = ag.WORDS[self.lang]
        if self.actor == "speaker":
            title, action = speaker, talk
        fields = archive(24).split()
        assert fields[0] == "clear" and fields[5:7] == ["274.80", "431.21"]
        headers = [label.split("\t")[0] for label in archive(23).split("|")]
        values = [str(x) for x in (f"{self.ref:08X}", f"{self.mounted:08X}", title, action, key, speaker,
                  lines[self.lang, 0x55E2]["responses"], lines[self.lang, 0x55E0]["choice"],
                  lines[self.lang, 0x55E4]["choice"], lines[self.lang, 0x55E6]["choice"],
                  *headers, *fields[5:7])]
        result = subprocess.run(["lua", HERE/"agni_fixture.lua", arg, self.fault],
                                input="\n".join([*values, body]), capture_output=True, encoding="utf8", timeout=5)
        if result.returncode:
            raise AssertionError(result.stderr)
        self.inputs.extend(result.stderr.splitlines())
        self.desk.n += 1
        return result.stdout


def probe(phase, fault="", lang="ru", voice="SynthVoiceRu"):
    stand = Stand("d20" + lang + "47replay", lang, voice)
    order = ag.pre.variants(ag.pre.decode((stand.pack/"catalog.json").read_bytes()))["full",lang,voice]["plugins"]
    forms, loc = ag.agni326.fixture(order, phase)
    forms.base = 0x900000
    forms.words[forms.base + 0x941F708] = loc["player"]
    forms.words[loc["player"] + 0x80] = forms.form(loc["cell"])
    forms.words[forms.form(loc["cell"]) + 0x79] = 1
    return ag.AgniRoute(Replay(stand, phase, fault), forms, stand)


class Tests(unittest.TestCase):
    def test_recorded_reman_verb(self):
        root = ag.WORK/"coord33/runs/d20ru48a"
        request = (root/"op014.json").read_bytes()
        self.assertEqual(request,(root/"op014.intent").read_bytes())
        job = json.loads(request)
        self.assertEqual(job["identity"],json.loads((root/"channel-identity.json").read_bytes()))
        captured = json.loads((root/"op014.out").read_bytes())
        self.assertTrue(captured.startswith("OK agni\t"))
        self.assertIn("\tРеман Капрений\tОсмотреть\t",captured)
        self.assertEqual(ag.WORDS["ru"][2], "Ключ от часовни Аркея")
        ticket = job["arg"][1].split()[0]
        for verb, override, state in (("Осмотреть", None, "ready"), ("Обыскать", None, "changed"),
                                      ("Обыскать", "Обыскать", "changed")):
            session = probe("direct")
            def replay(body, arg):
                self.assertEqual(arg, job["arg"][1])
                self.assertIn(body,job["arg"][0])
                return captured[3:].replace("Осмотреть",verb)
            session.route.cam.lua = replay
            with patch("game_route.uuid.uuid4") as nonce:
                nonce.return_value.hex = ticket
                result = session.focus(action=override)
            self.assertEqual(result["state"],state)
            self.assertEqual(result["actor"],1480243364944)
            self.assertFalse(result["activation_allowed"])

    def test_sites_and_actor_contact(self):
        for phase in ("direct", "before", "untaken", "taken", "accepted", "nokey", "choice"):
            with self.subTest(phase=phase):
                session = probe(phase)
                state = session.state()
                self.assertEqual(state["phase"], phase)
                self.assertFalse(session.route.cam.calls)
                result = session.focus()
                self.assertEqual(result["native"], state)
                self.assertEqual((result["state"], result["depth"], result["obstacle"]), ("ready", 274.8, 431.21))
                self.assertIs(result["activation_allowed"], False)
                self.assertEqual(len(session.route.cam.calls), 1)
        self.assertEqual(probe("enabled").state()["phase"], "enabled")

    def test_native_then_body_then_real_delta(self):
        session = probe("direct")
        f, prefix = session.forms, session.prefix
        self.assertEqual(session.state()["stage"], 30)
        f.words[f.form(prefix|0x4772) + 0xB8] = 50
        self.assertEqual(session.inventory()["state"], "key_visible")
        self.assertEqual((session.state()["carried"], session.state()["remaining"]), (0, 1))
        f.carried = 1
        with self.assertRaisesRegex(ValueError, "body inventory"):
            session.state()
        f.delta = -1
        self.assertEqual(session.state()["phase"], "taken")
        with self.assertRaisesRegex(ValueError, "phase"):
            session.inventory()
        self.assertEqual(len(session.route.cam.calls), 1)

    def test_before_refusals(self):
        for fault, wanted in (("closer","blocked"),("equal","blocked"),("miss","blocked"),
                              ("mapped","changed"),("duplicate","ambiguous"),("neighbor","blocked"),
                              ("alive","changed")):
            with self.subTest(fault=fault):
                self.assertEqual(probe("direct", fault).focus()["state"], wanted)
        self.assertEqual(probe("direct").focus(action="Not Search")["state"], "changed")
        session = probe("enabled")
        session.forms.words[session.forms.form(session.prefix | 0x4775)+12] |= 0x800
        with self.assertRaisesRegex(ValueError, "enabled"):
            session.state()
        session = probe("direct")
        session.forms.types[session.forms.form(session.prefix | 0x4774)] = 0x17
        with self.assertRaises(ValueError):
            session.state()
        session = probe("before")
        session.forms.words[session.forms.form(session.prefix | 0x4772)+0xB8] = 31
        with self.assertRaises(ValueError):
            session.state()
        self.assertFalse(session.route.cam.calls)

    def test_inventory(self):
        self.assertEqual(probe("untaken").inventory()["index"], 17)
        self.assertEqual(probe("untaken", "popup").inventory()["state"], "ambiguous")
        for fault in ("heroSide","badIndex","wrongCount","invisible"):
            session = probe("untaken",fault)
            with self.assertRaises(ValueError):
                session.inventory()
            with self.assertRaises(RuntimeError):
                session.inventory()
            self.assertEqual(len(session.route.cam.calls), 1)

    def test_no_key_control_and_endings(self):
        for lang in ("ru", "en"):
            for voice in ag.pre.VOICES:
                negative = probe("nokey","",lang,voice).dialogue()
                self.assertEqual(negative["state"], "no_endings")
                self.assertEqual(negative["native"]["carried"], 0)
                positive = probe("choice","endings",lang,voice).dialogue()
                self.assertEqual(positive["state"], "endings_visible")
                self.assertEqual(positive["native"]["carried"], 1)
        for fault in ("wrongSpeaker","endings","oneEnding","invisible","ghost","earlier"):
            with self.subTest(fault=fault), self.assertRaises(ValueError):
                probe("nokey", fault).dialogue()
        with self.assertRaises(ValueError):
            probe("choice", "oneEnding").dialogue()

    def test_changed_during_read(self):
        session = probe("direct")
        sample = session.route.cam.lua

        def change(*args):
            value = sample(*args)
            session.forms.words[session.forms.form(session.prefix | 0x4772)+0xB8] = 50
            return value

        session.route.cam.lua = change
        with self.assertRaisesRegex(ValueError, "native state changed"):
            session.focus()
        self.assertEqual(len(session.route.cam.calls), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
