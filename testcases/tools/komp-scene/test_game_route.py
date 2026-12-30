"""Replay actual d19ru47a fields through the operator API and the Lua bodies."""

import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from game_route import GameRoute

CASES = json.loads((HERE / "game_route_cases.json").read_bytes())
# Transcribed from d19ru47a frame 0882. Op005 was truncated before the labels.
QUEST = dict(title="Победит лучший вор",
             body="Мне удалось обставить Метредель и Амузая и заполучить дневник Амантия "
                  "Аллекта. Теперь нужно вернуться к Арманду в Сад Дарелота в полночь.")
D0 = dict(ref=0x3566E, native=0x1E116, mounted=0x159835, cell=0x3563D, caption="Сундук Метредель")
D2 = dict(ref=0x6F002138, native=0x6F00B4FA, mounted=0x1E116, cell=0x6F002102, caption=D0["caption"])
# REFR 00303A NAME 739d0200 in LI_EmpireHeart.esp per coord47. Process pointer still simulated.
CRATE = dict(ref=0x6F00303A, native=0x29D73, mounted=0x29D73, cell=D2["cell"], caption="Ящик")


class Forms:
    base = 0x100000

    def __init__(self, case):
        self.map = dict(zip((0x14, case["cell"], case["ref"], case["native"]), (1000, 2000, 3000, 4000)))
        self.mem = {addr + 16: n for n, addr in self.map.items()}
        self.mem.update({self.base + 0x941F708: 1000, 1000+128: 2000, 3000+128: 2000,
                         3000+80: 4000, 3000+12: 0, 2000+121: 1})
        self.kinds = {1000: 0x32, 3000: 0x31, 4000: 0x17}

    def form(self, n):
        return self.map.get(n, 0)

    def kind(self, addr):
        return self.kinds[addr]

    def read(self, addr, size):
        assert size == 1
        return bytes([self.mem[addr]])

    def u32(self, addr):
        return self.mem[addr]

    u64 = u32


class Camera:
    def __init__(self, target=25, focus=None, fault=""):
        self.fault = fault
        self.calls = []
        self.traces = self.clicks = 0
        # 009 and 013 lack a companion ray. The synthetic point is never asserted for them.
        focus = focus or target
        hit = {25: CASES["26"], 29: CASES["30"]}.get(focus)
        if not hit:
            hit = "first 1 2 3 " + CASES[str(focus)].split()[3]
        self.data = ["target", CASES[str(target)], CASES[str(focus)], hit]

    def lua(self, body, arg):
        self.calls.append(arg)
        source = "\n".join([*self.data, body])
        run = subprocess.run(["lua", HERE/"game_route_fixture.lua", HERE/"actions.lua", arg, self.fault],
                             input=source, encoding="utf-8", capture_output=True, timeout=4)
        if run.returncode:
            raise AssertionError(run.stderr)
        traces, clicks = map(int, run.stderr.split())
        self.traces += traces
        self.clicks += clicks
        return run.stdout


class QuestCamera(Camera):
    def __init__(self, faults=("", "", "absent"), quest=QUEST, lose=None, over_list=False):
        super().__init__()
        self.data = ["questlist" if over_list else "quest", CASES["5"], CASES["event"], quest["title"], quest["body"]]
        self.faults, self.lose = iter(faults), lose

    def lua(self, body, arg):
        self.fault = next(self.faults)
        result = super().lua(body, arg)
        if self.lose == len(self.calls):
            raise TimeoutError("simulated lost reply")
        return result


class QuestTests(unittest.TestCase):
    def test_inspect_only(self):
        cam = QuestCamera()
        view = GameRoute(cam).quest_added()
        self.assertIn(QUEST["title"], view["text"])
        self.assertEqual(view["button"], ["Продолжить"])
        self.assertIn(view["popup"] + ".", CASES["5"])
        self.assertEqual((len(cam.calls), cam.clicks), (1, 0))

    def test_continue_and_verify(self):
        english = dict(title="Another quest", body="A different journal.", language="en")
        for quest, mode in ((QUEST, ""), (english, "en")):
            cam = QuestCamera((mode, mode, "absent"), quest)
            route = GameRoute(cam)
            result = route.continue_quest(**quest)
            self.assertEqual(result["state"], "closed")
            self.assertEqual(cam.clicks, 1)
            self.assertEqual([x.split()[1] for x in cam.calls], ["read", CASES["6"], "verify"])
            self.assertEqual([x["state"] for x in route.calls], ["visible", "submitted", "absent"])

    def test_no_submission(self):
        for fault in ("duplicate", "absent", "disabled", "hidden", "noText", "wrongText",
                      "twoButtons", "duplicateTitle", "foreignButton", "overlay", "newText"):
            with self.subTest(fault=fault):
                cam = QuestCamera([fault])
                result = GameRoute(cam).continue_quest(**QUEST)
                self.assertIn(result["state"], ("absent", "changed", "ambiguous"))
                self.assertEqual((len(cam.calls), cam.clicks), (1, 0))
        for field in ("title", "body"):
            cam = QuestCamera()
            result = GameRoute(cam).continue_quest(**dict(QUEST, **{field: "different"}))
            self.assertEqual(result["state"], "changed")
            self.assertEqual((len(cam.calls), cam.clicks), (1, 0))

    def test_changed_at_dispatch(self):
        for fault in ("otherButton", "otherPopup", "newText", "disabled", "absent",
                      "overlay", "duplicate", "twoButtons"):
            with self.subTest(fault=fault):
                cam = QuestCamera(["", fault])
                result = GameRoute(cam).continue_quest(**QUEST)
                self.assertIn(result["state"], ("absent", "changed", "ambiguous"))
                self.assertEqual((len(cam.calls), cam.clicks), (2, 0))

    def test_receipt_alone_never_confirms_or_retries(self):
        for fault in ("", "noHUD", "otherLayout", "otherPopup", "duplicate", "overlay"):
            with self.subTest(fault=fault):
                cam = QuestCamera(["", "", fault])
                route = GameRoute(cam)
                self.assertEqual(route.continue_quest(**QUEST)["state"], "unconfirmed")
                with self.assertRaises(RuntimeError):
                    route.continue_quest(**QUEST)
                self.assertEqual((len(cam.calls), cam.clicks), (3, 1))

    def test_lost_reply_and_clean_run(self):
        for lost in (1, 2, 3):
            cam = QuestCamera(lose=lost)
            route = GameRoute(cam)
            with self.assertRaises(TimeoutError):
                route.continue_quest(**QUEST)
            with self.assertRaises(RuntimeError):
                route.continue_quest(**QUEST)
            self.assertEqual((len(cam.calls), cam.clicks), (lost, int(lost >= 2)))
        self.assertEqual(GameRoute(QuestCamera()).continue_quest(**QUEST)["state"], "closed")

    def test_update_above_an_open_list(self):
        """The layers of Full RU d20ru60a op018: the loot list below, the quest update above it."""
        over = dict(QUEST, over_list=True)
        cam = QuestCamera(over_list=True)
        self.assertEqual(GameRoute(cam).continue_quest(**over)["state"], "closed")
        self.assertEqual((len(cam.calls), cam.clicks), (3, 1))
        # The reader for the open world refuses these layers, as it did live before this case existed.
        cam = QuestCamera([""], over_list=True)
        self.assertEqual(GameRoute(cam).continue_quest(**QUEST), dict(state="ambiguous", reason="another menu"))
        self.assertEqual(cam.clicks, 0)
        # No list below, or a second menu beside it: nothing is submitted.
        for fault, lies in (("", False), ("listGone", True), ("overlay", True), ("absent", True)):
            cam = QuestCamera([fault], over_list=lies)
            self.assertIn(GameRoute(cam).continue_quest(**over)["state"], ("changed", "ambiguous", "absent"))
            self.assertEqual((len(cam.calls), cam.clicks), (1, 0), fault)
        # Another list at the moment of the press.
        cam = QuestCamera(["", "listOther"], over_list=True)
        self.assertEqual(GameRoute(cam).continue_quest(**over)["state"], "changed")
        self.assertEqual(cam.clicks, 0)

    def test_the_same_list_has_to_come_back(self):
        class Last(QuestCamera):
            """The popup is gone in the third reply, and the list has the given fault."""
            def lua(self, body, arg):
                if len(self.calls) == 2:
                    body = body.replace('FindAllOf("WBP_ModernMenu_QuestAdded_C")', "{}")
                    body = body.replace('"ModalStack",', "")
                return super().lua(body, arg)

        over = dict(QUEST, over_list=True)
        self.assertEqual(GameRoute(Last(["", "", ""], over_list=True)).continue_quest(**over)["state"], "closed")
        for fault in ("listAsleep", "listOther", "listGone"):
            cam = Last(["", "", fault], over_list=True)
            route = GameRoute(cam)
            self.assertEqual(route.continue_quest(**over)["state"], "unconfirmed", fault)
            with self.assertRaises(RuntimeError):
                route.continue_quest(**over)
            self.assertEqual(cam.clicks, 1)


class TargetTests(unittest.TestCase):
    def test_recorded_aims(self):
        for case, target, focus, state in ((D0, 9, 9, "locked"), (D2, 25, 13, "blocked"),
                                           (D2, 25, 25, "locked"), (CRATE, 29, 29, "ready")):
            with self.subTest(op=focus):
                cam = Camera(target, focus)
                result = GameRoute(cam).target(Forms(case), **case)
                self.assertEqual(result["state"], state)
                self.assertEqual((len(cam.calls), cam.traces, cam.clicks), (1, 1, 0))
                self.assertEqual(result["lock"], "Легкий" if state == "locked" else None)
                self.assertEqual(result["focus"]["ref"], CASES[str(focus)].split()[1])
                self.assertEqual(len(result["pose"]), 8)
                self.assertIs(result["activation_allowed"], False)
                if focus in (25, 29):
                    point = tuple(map(float, CASES[str(focus + 1)].split()[1:4]))
                    self.assertEqual(result["hit"]["point"], point)

    def test_ue_alternatives(self):
        for fault, expected in {
            "ignored": "changed", "pawn": "changed", "frozen": "changed", "drift": "changed",
            "collision": "changed", "hidden": "changed", "stale": "changed", "absent": "absent",
            "miss": "absent", "unloaded": "absent", "empty": "absent", "neighbor": "blocked",
            "models": "ambiguous", "duplicate": "ambiguous", "extra": "ambiguous",
            "roots": "ambiguous", "labels": "ambiguous", "old": "ready"
        }.items():
            with self.subTest(fault=fault):
                cam = Camera(29, fault=fault)
                self.assertEqual(GameRoute(cam).target(Forms(CRATE), **CRATE)["state"], expected)
                self.assertEqual((len(cam.calls), cam.clicks), (1, 0))

    def test_stolen_and_neutral_aim_never_activate(self):
        for fault, warning in (("", "true"), ("neutral", "false"), ("unknown", "unknown"),
                               ("noGetter", "unknown"), ("noClass", "unknown")):
            for case, op, state in ((D2, 25, "locked"), (CRATE, 29, "ready")):
                cam = Camera(op, fault=fault)
                result = GameRoute(cam).target(Forms(case), **case)
                self.assertEqual(result["state"], state)
                self.assertEqual(result["stealing"], warning)
                self.assertIs(result["activation_allowed"], False)
                self.assertEqual((len(cam.calls), cam.clicks), (1, 0))
        for fault, state in (("warningDrift", "changed"), ("reticles", "ambiguous")):
            cam = Camera(29, fault=fault)
            self.assertEqual(GameRoute(cam).target(Forms(CRATE), **CRATE)["state"], state)

    def test_native_rejections_and_drift(self):
        for at, wrong in ((1000+128, 0), (3000+80, 999), (3000+128, 0), (3000+12, 0x20),
                          (2000+121, 0), (4000+16, 0), (Forms.base+0x941F708, 0)):
            forms = Forms(D2)
            forms.mem[at] = wrong
            cam = Camera()
            self.assertEqual(GameRoute(cam).target(forms, **D2)["state"], "changed")
            self.assertFalse(cam.calls)
        forms = Forms(D2)
        forms.map.pop(D2["ref"])
        self.assertEqual(GameRoute(Camera()).target(forms, **D2)["state"], "absent")
        forms = Forms(D2)
        cam = Camera()
        original = cam.lua

        def drift(body, arg):
            forms.mem[3000+80] = 999
            return original(body, arg)

        cam.lua = drift
        self.assertEqual(GameRoute(cam).target(forms, **D2)["reason"], "native drift")

    def test_separate_bases(self):
        cam = Camera()
        for field in ("native", "mounted"):
            wrong = dict(D2, **{field: 1})
            self.assertEqual(GameRoute(cam).target(Forms(D2), **wrong)["state"], "changed")
        self.assertEqual(len(cam.calls), 1)


class TimingTests(unittest.TestCase):
    def test_deadline_is_exclusive(self):
        for end in (9.999, 10.0, 10.001):
            route = GameRoute(Camera())
            with patch("game_route.time.monotonic", side_effect=[0, 0, end, end, end, end]):
                if end < 10:
                    self.assertEqual(route.target(Forms(D2), **D2)["state"], "locked")
                else:
                    with self.assertRaises(TimeoutError):
                        route.target(Forms(D2), **D2)
                    with self.assertRaises(RuntimeError):
                        route.quest_added()
                self.assertEqual(len(route.calls), 1)

    def test_rejected_receipts_stop_route(self):
        for bad in (None, "ERROR", "old ticket", "missing end", "wrong binding"):
            cam = QuestCamera()
            original = cam.lua

            def damage(body, arg):
                reply = original(body, arg)
                if len(cam.calls) != 2:
                    return reply
                if bad == "old ticket":
                    return reply.replace(arg.split()[0], cam.calls[0].split()[0])
                if bad == "missing end":
                    return reply[:-4]
                if bad == "wrong binding":
                    return reply.replace("2,3,1,50", "2,3,1,51")
                return bad

            cam.lua = damage
            route = GameRoute(cam)
            with self.assertRaises(ValueError):
                route.continue_quest(**QUEST)
            with self.assertRaises(RuntimeError):
                route.quest_added()
            self.assertEqual((len(cam.calls), cam.clicks), (2, 1))


if __name__ == "__main__":
    unittest.main()
