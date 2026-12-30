"""Reproduce the closed Full d20 RU transcript. Never open a live desk or an approval."""

import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_stand as stand
from game_route import GameRoute
from route_exit import reviews
from test_game_route import CRATE, D2, Forms, QUEST
from test_route_load import Prompt

RUN = stand.WORK/"coord33/runs/d20ru47a"
WHO = stand.pre.decode((RUN/"channel-identity.json").read_bytes())
SHA = "ca0c82373de1be77af9b3bf7b1e08bc9d2baaaa00aec7a371087a5f067d7c825"


def request(n):
    path = RUN/f"op{n:03}.json"
    raw = path.read_bytes()
    if raw != path.with_suffix(".intent").read_bytes():
        raise ValueError("unconfirmed request")
    return stand.pre.decode(raw)


class Archive:
    def __init__(self):
        self.numbers = iter((5, 6, 7, 9, 11))

    def ready(self):
        pass

    def call(self, op, args):
        n = next(self.numbers)
        if request(n) != dict(op=op, arg=args, identity=WHO):
            raise ValueError(f"request {n} differs")
        reply = json.loads((RUN/f"op{n:03}.out").read_bytes())
        if not reply.startswith("OK "):
            raise ValueError("unconfirmed reply")
        return reply[3:]


class Tests(unittest.TestCase):
    def test_receipts_and_live_route(self):
        ids = [request(n)["arg"][1].split()[0] for n in (5,6,7,9,11)]
        self.assertEqual(len(set(ids)), 5)
        route = GameRoute(stand.desk.client.Camera(Archive(), None))
        with patch("game_route.uuid.uuid4", side_effect=[SimpleNamespace(hex=x) for x in ids]):
            self.assertEqual(route.continue_quest(**QUEST)["state"], "closed")
            chest = route.target(Forms(D2), **D2)
            crate = route.target(Forms(CRATE), **CRATE)
        self.assertEqual((chest["state"], chest["lock"], chest["hit"]["point"]),
                         ("locked", "Легкий", (3219.9, -3829.5, 8319.8)))
        self.assertEqual((crate["state"], crate["lock"], crate["hit"]["point"]),
                         ("ready", None, (2853.6, -3764.9, 8359.9)))
        self.assertEqual(chest["player"], crate["player"])
        self.assertNotEqual(chest["focus"]["owner"], crate["focus"]["owner"])
        for sample in (chest, crate):
            self.assertFalse(sample["activation_allowed"])
            self.assertEqual(sample["stealing"], "true")
            self.assertEqual(sample["focus"]["owner"], sample["hit"]["owner"])

    def test_both_original_reviews(self):
        with tempfile.TemporaryDirectory(dir=HERE if HERE.is_relative_to(stand.WORK) else stand.WORK) as tmp:
            prompt = Prompt(Path(tmp).resolve(), RUN.name)
            self.assertEqual(prompt.sha, SHA)
            first, data = prompt.read("labels")
            self.assertEqual(data, (RUN/"labels_approved.json").read_bytes())
            prompt.advance()
            second, answer = prompt.read("dialog")
            self.assertEqual(answer, (RUN/"approved.txt").read_bytes())
            self.assertNotEqual(first["decision"], second["decision"])

    def test_terminal_history(self):
        s = stand.Stand(RUN.name, "ru")
        api = s.post.clients("ru", s.voice, SHA)
        api.o.entry(RUN)
        log = stand.WORK/"komp_remote"/(WHO["session"] + ".jsonl")
        before = b"".join(log.read_bytes().splitlines(keepends=True)[:-2])
        read = Path.read_bytes
        with patch.object(Path, "read_bytes", lambda p: before if p == log else read(p)):
            rows, pin = s.post.history(RUN, WHO, 13, 18)
        self.assertEqual(pin, "9d7233083037220b1511aa919b233eeca26620ac47d61ee2fd915ffdac579645")
        self.assertEqual(set(reviews(RUN, 13, rows, pin, s.recipe, SHA)), {"page", "question"})
        dialog = api.prefix(WHO, 13, rows)[-1]
        job = api.next_args(WHO, 13, 18, "menu_exit", rows, 17, dialog)
        self.assertEqual(request(18), dict(op="menu_exit", identity=WHO, arg=job))
        result = stand.pre.decode((RUN/"menu_exit.result").read_bytes())
        self.assertEqual((result["reply"], result["guard"], result["restored"]), ("ACK", 0, 64))
        self.assertEqual((result["process"]["code"], result["process"]["pid"]), (0, WHO["pid"]))
        self.assertEqual(result["process"]["birth"]/10_000_000 - 11644473600, float.fromhex(WHO["started"]))
        with self.assertRaises(ValueError):
            api.guard(RUN, WHO, 13, 18)


if __name__ == "__main__":
    unittest.main(verbosity=2)
