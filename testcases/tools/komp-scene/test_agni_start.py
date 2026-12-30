"""Replay the setup with isolated forms, the protected Lua readers and a simulated clock."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_agni_start as start
from test_route_agni import Stand, probe
from test_game_route import QuestCamera


class Timer:
    def __init__(self):
        self.elapsed = 0

    def now(self):
        return self.elapsed

    def sleep(self, seconds):
        self.elapsed += seconds


def scenario(fault="", stage=30):
    stand = Stand("d20ru47replay", "ru")
    seed = probe("direct")
    cam, f, prefix = seed.route.cam, seed.forms, seed.prefix
    d = cam.desk
    q = f.form(prefix | 0x4772)
    diary = f.put(prefix | 0x477A,0x31)
    f.words[diary+80] = f.put(prefix | 0x4779,0x15)
    corpse = f.form(prefix | 0x4775)
    hero = f.form(20)
    room = f.put(0x151,0x30)
    f.words[room+121] = 1
    f.words[hero+128] = room
    f.words[q+184] = 0
    f.words[corpse+12] = f.words[diary+12] = 0xC00
    if fault == "key":
        f.carried = 1
    d.sent = []
    def submit(op, args):
        assert op == "send" and args[0] == "kcscmd"
        line = args[1]
        d.sent.append(line)
        d.n += 1
        if fault == "lost":
            raise TimeoutError("lost reply")
        if line == "SetStage 6F004772 10":
            f.words[q+184] = 10
            if fault != "diary":
                f.words[diary+12] = 0x400
        elif line == "SetStage 6F004772 30":
            f.words[q+184] = 30
            if fault != "disabled":
                f.words[corpse+12] = 0x400
        elif line == "coc DzonotCave02":
            if fault != "room":
                f.words[hero+128] = f.form(start.ag.CAVE)
            f.words[q+184] = stage
        else:
            raise AssertionError(line)
        return "submitted"

    d.call = submit
    real = cam.lua
    cam.ui = []
    def lua(body, arg=""):
        if body == start.desk.client.STATE:
            d.n += 1
            return "ready"
        if "WBP_ModernMenu_QuestAdded_C" in body:
            words = start.TEXT["ru"]
            mode = arg.split()[1]
            cam.ui.append(mode)
            event = "absent" if mode == "verify" else "updated" if f.words[q+184] == 30 else ""
            title = "Unexpected" if fault == "popup" else words["title"]
            quest = dict(title=title, body=words[str(f.words[q+184])])
            d.n += 1
            return QuestCamera([event], quest).lua(body,arg)
        if body == start.APPROACH:
            cam.fault = fault if arg.startswith("place") else "near"
        else:
            cam.fault = "closer" if fault == "blocked" else ""
        return real(body,arg)
    cam.lua = lua
    return start.Preparation(cam, f, stand), cam


def trip(d, send):
    send()
    return dict(travel_s=45, still_s=41)


class Cases(unittest.TestCase):
    def test_update_heading_is_opt_in(self):
        cam = QuestCamera(["updated"])
        text = dict(title="Победит лучший вор", body="Other")
        from test_game_route import QUEST
        result = start.ag.GameRoute(cam).continue_quest(**QUEST)
        self.assertEqual((result["state"], cam.clicks), ("changed", 0))
        cam = QuestCamera(["updated"])
        result = start.ag.GameRoute(cam).continue_quest(**text, allow_update=True)
        self.assertEqual((result["state"], cam.clicks), ("changed", 0))

    def test_setup_and_stop(self):
        for stage in (30,40):
            route, cam = scenario(stage=stage)
            with patch.object(start, "travel", trip), patch.object(start.time, "sleep") as pause:
                result = route.run(reposition=True)
            pause.assert_called_once_with(30)
            self.assertEqual(cam.desk.sent, ["SetStage 6F004772 10","SetStage 6F004772 30","coc DzonotCave02"])
            self.assertEqual(cam.inputs, ["place","aim"])
            self.assertEqual(cam.ui, ["read","continue","verify"] * 2)
            self.assertEqual(result["focus"]["native"]["stage"],stage)
            self.assertFalse(result["focus"]["activation_allowed"])
            with self.assertRaises(ValueError):
                route.run()

    def test_refusals(self):
        for fault in ("key","diary","disabled","popup","lost","room","collision","void","blocked"):
            with self.subTest(fault=fault):
                route, cam = scenario(fault)
                with patch.object(start, "travel", trip), patch.object(start.time, "sleep"), \
                     self.assertRaises((ValueError,TimeoutError)):
                    route.run(reposition=True)
                self.assertEqual(len(set(cam.desk.sent)), len(cam.desk.sent))
                self.assertNotIn("open", cam.inputs)
                if fault in ("diary","lost","popup","key","disabled"):
                    self.assertNotIn("coc DzonotCave02", cam.desk.sent)
                if fault == "popup":
                    self.assertEqual(cam.ui, ["read"])

    def test_timing_and_boot(self):
        gate, cam = scenario()
        d = cam.desk
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            path = Path(tmp)/"UE4SS.log"
            log = start.WORK/"coord33/runs/d20ru47a/logs/UE4SS.log"
            live = log.read_bytes()
            boot = start.pre.decode((log.parent.parent/"channel-identity.json").read_bytes())["session"]
            d.identity["session"] = boot
            marker = next(x for x in live.splitlines(keepends=True) if start.LOADED in x)
            for delay in (1, 15, 25, 120, None, "restart", "double"):
                path.write_bytes(start.BOOT+boot.encode()+b"\n"+marker)
                timer = Timer()
                sent = []
                loaded = []
                def sleep(length):
                    timer.sleep(length)
                    if delay is None or loaded or (isinstance(delay,int) and timer.now()<delay):
                        return
                    loaded.append(timer.now())
                    with path.open("ab") as out:
                        out.write(start.BOOT+b"bad\n" if delay == "restart" else marker*(2 if delay=="double" else 1))
                def travel():
                    return start.travel(d,lambda:sent.append(1),path=path,clock=timer.now,sleep=sleep)
                if isinstance(delay,int) and delay < 120:
                    result = travel()
                    self.assertGreaterEqual(result["still_s"],30)
                    self.assertAlmostEqual(result["travel_s"],max(45,loaded[0]+30))
                else:
                    with self.assertRaises((TimeoutError,ValueError)):
                        travel()
                self.assertEqual(sent, [1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
