"""Two independent operator simulations. Never publish to a live channel."""

from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from test_route_agni import Stand, probe
from route_agni_visit import AgniVisit


def simulation(branch, phase="direct", *, lang="ru", lost=None, unchanged=None, after=None):
    stand = Stand("d20" + lang + "47replay", lang)
    seed = probe(phase, lang=lang)
    camera, forms = seed.route.cam, seed.forms
    invoke = camera.lua

    def request(body, arg):
        initial = len(camera.inputs)
        text = invoke(body, arg)
        if len(camera.inputs) != initial:
            action = camera.inputs[-1]
            if action != unchanged:
                if action == "open":
                    forms.words[forms.form(seed.prefix|0x4772)+0xB8] = 50
                elif action == "take":
                    forms.delta, forms.carried = -1, 1
            if lost == action:
                raise TimeoutError("receipt lost")
            if after and after[0] == action:
                camera.fault = after[1]
        return text

    camera.lua = request
    return AgniVisit(camera, forms, stand, branch), camera


class Tests(unittest.TestCase):
    def test_old_verb_cannot_authorize_open(self):
        visit, cam = simulation("inspect")
        from unittest.mock import patch
        import route_agni as ag
        words = list(ag.WORDS["ru"])
        words[1] = "Обыскать"
        with patch.dict(ag.WORDS, {"ru":tuple(words)}), self.assertRaisesRegex(ValueError, "wrong actor or action"):
            visit.start()
        self.assertFalse(cam.inputs)

    def test_two_branches(self):
        for phase in ("direct", "before"):
            for branch in ("inspect", "take"):
                with self.subTest(phase=phase, branch=branch):
                    session, cam = simulation(branch, phase, lang="en" if phase == "before" else "ru")
                    initial = session.start()
                    self.assertEqual(cam.inputs, [])
                    self.assertEqual(initial["native"]["stage"], 30 if phase == "direct" else 40)
                    seen = session.confirm(initial["decision"])
                    self.assertEqual(cam.inputs, ["open"])
                    self.assertEqual((seen["native"]["phase"], seen["detail"]["index"]), ("untaken", "17"))
                    if branch == "take":
                        self.assertEqual(seen["action"], "take")
                        seen = session.confirm(seen["decision"])
                        self.assertEqual(seen["action"], "finish")
                        self.assertEqual(cam.inputs, ["open", "take"])
                    else:
                        self.assertEqual(seen["action"], "leave")
                    final = session.confirm(seen["decision"])
                    self.assertEqual(final["state"], "control")
                    self.assertEqual(final["native"]["stage"], 50)
                    self.assertEqual((final["native"]["carried"], final["native"]["remaining"]),
                                     (1, 0) if branch == "take" else (0, 1))
                    self.assertEqual(cam.inputs, ["open","take","close"] if branch == "take" else ["open","close"])
                    self.assertEqual(len(cam.calls), 7 if branch == "take" else 5)
                    with self.assertRaises(ValueError):
                        session.confirm(seen["decision"])

    def test_no_decision_or_interleaving(self):
        for fault in ("wrong", "interleaved", "changed"):
            session, cam = simulation("inspect")
            key = session.start()["decision"]
            if fault == "interleaved":
                cam.desk.n += 1
            elif fault == "changed":
                f = session.probe.forms
                f.words[f.form(session.probe.prefix | 0x4772) + 0xB8] = 40
            with self.assertRaises(ValueError):
                session.confirm("guess" if fault == "wrong" else key)
            self.assertFalse(cam.inputs)
            with self.assertRaises(ValueError):
                session.confirm(key)

    def test_unsafe_actor_or_overlay(self):
        for fault in ("unknown","red","closer","neighbor","mapped","alive","popup","modal"):
            with self.subTest(fault=fault):
                session, cam = simulation("inspect")
                review = session.start()
                cam.fault = fault
                with self.assertRaises(ValueError):
                    session.confirm(review["decision"])
                self.assertEqual(cam.inputs, [])

    def test_no_second_input_on_mismatch(self):
        for fault in ("otherBox","badIndex","heroSide","wrongCount","already","invisible","popup"):
            session, cam = simulation("take")
            take = session.confirm(session.start()["decision"])
            cam.fault = fault
            with self.assertRaises(ValueError):
                session.confirm(take["decision"])
            self.assertEqual(cam.inputs, ["open"])

    def test_lost_receipt_and_failed_effect(self):
        for action in ("open","take","close"):
            for args in ({"lost":action}, {"unchanged":action} if action != "close" else {"after":("close","modal")}):
                session, cam = simulation("take", **args)
                review = session.start()
                with self.assertRaises((TimeoutError, ValueError)):
                    for _ in range(3):
                        review = session.confirm(review["decision"])
                self.assertEqual(cam.inputs.count(action), 1)
                with self.assertRaises(ValueError):
                    session.confirm(review["decision"])
                self.assertEqual(cam.inputs.count(action), 1)

    def test_no_start_from_fifty(self):
        for phase in ("untaken", "taken","nokey","choice"):
            session, cam = simulation("inspect", phase)
            with self.assertRaises(ValueError):
                session.start()
            self.assertFalse(cam.calls)


if __name__ == "__main__":
    unittest.main(verbosity=2)
