"""Offline checks for the common player's decisions. From KUMM: python -B -I -X utf8 PATH/test_play.py -v.

The optional --scene DIR selects a private copy for revision or mutation checks.
No receiver, installation, saves, ledger, foreground input, sleeps or game process.
"""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("KUMM_ROOT") or Path.cwd())
SCENE = HERE if (HERE / "play.py").exists() else Path.cwd() / "testcases/tools/komp-scene"
if "--scene" in sys.argv:
    i = sys.argv.index("--scene")
    SCENE = Path(sys.argv[i + 1]).resolve()
    del sys.argv[i:i+2]
sys.path[:0] = [str(SCENE), str(SCENE.parent)]
import play


def marker_player():
    """When the coordinator has not integrated M42 yet, exercise its actual diff in isolation."""
    if hasattr(play.Player, "do_markers"):
        return play.Player
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        path = Path(tmp)/"testcases/tools/komp-scene"
        path.mkdir(parents=True)
        for name in ("play.py", "screen.lua"):
            shutil.copyfile(SCENE/name, path/name)
        subprocess.run(["git", "apply", str(HERE/"plays/M42.patch")], cwd=tmp, check=True, timeout=5)
        ns = dict(__file__=str(path/"play.py"), __name__="marker_test")
        exec(compile((path/"play.py").read_bytes(), ns["__file__"], "exec"), ns)
        return ns["Player"]


class Forms:
    """A player, a chest with a default stack and a single placed change."""
    def form(self, number):
        return {20: 1000, 0x3566E: 2000, 0x355E1: 5000}.get(number, 0)

    def kind(self, address):
        return {3000: 0x23, 4000: 0x17, 5000: 0x3B}[address]

    def read(self, address, length):
        assert length == 1
        return bytes([{5000+0x78: 5, 5000+0xB8: 40}[address]])

    def u64(self, address):
        return {1000+0x50: 3000, 2000+0x50: 4000}[address]

    def container(self, base):
        assert base == 3000
        return [(15, 90)]

    def rows(self, address, count, item):
        assert (address, count, item) == (4000+0x58, 0, 8)
        return [(15, 3)]

    def holds(self, address):
        return {1000: [(15, 10)], 2000: [(15, -1)]}[address]


USE = "use Oblivion:3566E | Сундук Метредель | Открыть | loot"
WORLD = dict(window="world", free=True, world="L_Tamriel", at=[0, 0, 0])
KEY = dict(name="Key", n=1, i=4, worn=False)
LOOT = dict(window="loot", free=False, active=True, box="7.8", expanded=False, tab="container", inside=[KEY], mine=[])


def chest(label="Сундук Метредель", ref="0003566E", red=False, lock=None):
    words = ["E", "Открыть", label] + ([lock] if lock else [])
    return dict(WORLD, focus=dict(words=words, ref=ref, door="", steal=red, known=True, fresh=True))


class Camera:
    """Read the real ticket and payload. The last passive screen persists for deadline tests."""
    def __init__(self, *views, lost="", late="", map_rows=None):
        self.views = list(views)
        self.lost, self.late, self.map_rows = lost, late, map_rows
        self.desk = SimpleNamespace(n=1)
        self.sent, self.now = [], 0.0

    def sleep(self, seconds):
        self.now += seconds

    def lua(self, body, selector):
        ticket, verb, one, two = selector.split()
        assert len(ticket) == 32 and body
        value = bytes.fromhex(one).decode() if one != "-" else ""
        self.desk.n += 1
        self.now += 60 if self.late == verb else 0.01
        if verb == "read":
            data = self.views.pop(0) if len(self.views) > 1 else self.views[0]
        elif verb == "rays":
            data = dict(WORLD, rays=[1, 1])
        elif verb == "markers" and value in ("hud", "map"):
            data = dict(WORLD, owner="1.2.3", compass=[[3, "Town", 1200]], menu="1.2.3.4",
                        zoom=1, map=self.map_rows)
        else:
            self.sent.append((verb, value))
            if self.lost == verb:
                raise TimeoutError("missing receipt")
            if self.lost == "ticket":
                ticket = "0" * 32
            data = dict(self.views[0], state="sent")
        return "\t".join(("screen", ticket, json.dumps(dict({"state": "ok"}, **data)), "end"))


def client(camera, cls=None):
    return (cls or play.Player)(camera, Forms(), ["Oblivion.esm"], travel=lambda desk, send: send(),
                                log=lambda record: None, clock=lambda: camera.now, sleep=camera.sleep)


class PlayerChecks(unittest.TestCase):
    def test_screen_lua(self):
        for variant in ("clean", "roof", "body", "red", "stale", "faded", "ambiguous", "buy", "unnamed", "single",
                        "magic", "inventory", "duplicate", "back", "transfer", "rider", "riderless"):
            with self.subTest(variant=variant):
                result = subprocess.run(["lua", str(HERE/"test_screen_play.lua"), str(SCENE/"screen.lua"), variant],
                                        capture_output=True, timeout=4)
                self.assertEqual(result.returncode, 0, result.stderr.decode("utf8", "replace"))

    def verify(self, camera, steps, success, actions):
        with redirect_stdout(StringIO()):
            result = client(camera).play(play.parse(steps))
        self.assertEqual(camera.sent, actions)
        self.assertIs(result, success)

    def test_once(self):
        self.verify(Camera(chest(), chest(), LOOT), USE+"\nwindow loot", True, [("use", "0003566E")])

    def test_lost(self):
        cam = Camera(chest(), LOOT, lost="use")
        with self.assertRaises((TimeoutError, play.Stop)):
            client(cam).do_use(USE[4:])
        self.assertEqual(cam.sent, [("use", "0003566E")])

    def test_crossed_ticket(self):
        self.verify(Camera(chest(), LOOT, lost="ticket"), USE, False, [("use", "0003566E")])

    def test_late_prompt(self):
        self.verify(Camera(chest(), LOOT, late="read"), USE, False, [])

    def test_one_late_observation(self):
        for second, allowed in ((chest(), True), (chest(red=True), False)):
            cam = Camera(chest(), second, LOOT)
            send = cam.lua
            def slow_first(body, selector):
                if cam.desk.n == 1:
                    cam.now += 8.498
                return send(body, selector)
            cam.lua = slow_first
            self.verify(cam, USE, allowed, [("use", "0003566E")] if allowed else [])
            self.assertEqual(cam.desk.n, 5 if allowed else 3)

    def test_second_late_read(self):
        cam = Camera(chest(), chest(), LOOT, late="read")
        send = cam.lua
        def at_most_two(body, selector):
            self.assertLessEqual(cam.desk.n, 2, "repeated late reads")
            return send(body, selector)
        cam.lua = Mock(side_effect=at_most_two)
        self.verify(cam, USE, False, [])
        self.assertEqual(cam.lua.call_count, 2)
        self.assertEqual(cam.desk.n, 3)

    def test_slow_logged(self):
        cam, log = Camera(WORLD), []
        p = client(cam)
        p.log = log.append
        out = StringIO()
        with redirect_stdout(out):
            self.assertTrue(p.play(play.parse("limits window=0.005\nwindow world")))
        self.assertIn("SLOW", out.getvalue())
        self.assertEqual((log[-1]["timing"], log[-1]["limit_s"]), ("SLOW", 0.005))

    def test_late_action(self):
        self.verify(Camera(chest(), LOOT, late="use"), USE, False, [("use", "0003566E")])

    def test_other_caption(self):
        self.verify(Camera(chest(label="Ящик")), USE, False, [])

    def test_other_reference(self):
        self.verify(Camera(chest(ref="6F00303A")), USE, False, [])

    def test_door_without_destination(self):
        inn = chest("Door to The Broken Barrel")
        inn["focus"]["door"] = "The Broken Barrel"
        self.verify(Camera(inn, WORLD), "enter Oblivion:3566E | Door to The Broken Barrel | Открыть", True,
                    [("use", "0003566E")])
        half = chest("Дверь")
        half["focus"]["door"] = "Дом"
        self.verify(Camera(half, WORLD), "enter Oblivion:3566E | Дом | Открыть", False, [])
        self.verify(Camera(half, WORLD), "enter Oblivion:3566E | Дверь: Дом | Открыть", False, [])
        # d31rudaedra54a op198: the title lost the inn, the model kept it. Only the word short lets it through, and never without a destination.
        half["focus"]["label"] = "Дверь"
        self.verify(Camera(half, WORLD), "enter Oblivion:3566E | Дверь | Открыть", False, [])
        self.verify(Camera(half, WORLD), "enter Oblivion:3566E | Дверь | Открыть | short", True, [("use", "0003566E")])
        nowhere = chest("Дверь")
        nowhere["focus"].update(label="Дверь", door="")
        self.verify(Camera(nowhere, WORLD), "enter Oblivion:3566E | Дверь | Открыть | short", False, [])
        wrong = chest("Дверь: Дом")
        wrong["focus"]["door"] = "Other"
        self.verify(Camera(wrong, WORLD), "enter Oblivion:3566E | Дверь: Дом | Открыть", False, [])

    def test_use_requires_outcome(self):
        for state in (WORLD, dict(WORLD, dead=True), dict(window="message"), dict(LOOT, active=False)):
            self.verify(Camera(chest(), state), USE, False, [("use", "0003566E")])
        self.verify(Camera(chest(), LOOT), USE.rsplit(" | ", 1)[0], False, [])

    def test_a_ladder_moves_the_hero_and_gives_him_back(self):
        # Bug 356: behind a door of the same world the screen stayed for good. Only another place AND a free hero is a pass.
        line, press = USE.rsplit(" | ", 1)[0] + " | moved", [("use", "0003566E")]
        away = dict(WORLD, at=[0, 900, 0])
        screen = dict(away, window="other WBP_AltarHud_Fade_C", free=False)
        self.verify(Camera(chest(), chest(), chest(), screen, screen, away), line, True, press)
        for last in (screen, chest(), dict(away, world="L_Other"), dict(WORLD, at=[0, 60, 0])):
            self.verify(Camera(chest(), chest(), chest(), screen, last), line, False, press)

    def test_no_truncated_count(self):
        p = client(Camera())
        p.forms.holds = lambda _: [(0x500+i, 1) for i in range(200)]
        with self.assertRaisesRegex(play.Stop, "truncated"):
            p.do_have("player Oblivion:F 90")

    def test_move_required(self):
        start = dict(WORLD, at=[5, 5, 5])
        for moved in (False, True):
            cam = Camera(start, dict(start, at=[105, 5, 5]) if moved else start)
            cam.desk.call = Mock(return_value="submitted")
            self.verify(cam, "jump player.positionworld 1 2 3 0 Tamriel", moved, [])
            cam.desk.call.assert_called_once()

    def test_hidden_actor(self):
        actor = dict(ref="00000014", base="00000001", hidden=True, away=400)
        p = client(Camera(dict(WORLD, people=[actor])))
        p.forms.u32 = lambda _: 1
        with self.assertRaises(play.Stop):
            p.do_who("8 | Oblivion:1")

    def test_walk_sends_seconds_and_every_frame(self):
        cam = Camera()
        cam.lua = Mock(side_effect=["0 0 0 1 true false", "walking", "50 0 0 1 true false"])
        self.verify(cam, "walk 0.3", True, [])
        self.assertEqual(cam.lua.call_args_list[1].args, (play.STEP, "0.3"))
        self.assertIn("LoopInGameThreadAfterFrames(1,", play.STEP)
        self.assertNotIn("LoopAsync", play.STEP)

    def test_wet_walk(self):
        cam = Camera()
        cam.lua = Mock(side_effect=["0 0 0 1 true false", "walking", "50 0 0 4 false true"])
        self.verify(cam, "walk 0.3", False, [])

    def test_error_journal(self):
        for failure in (ValueError, AssertionError, RuntimeError, OSError):
            cam, log = Camera(), []
            cam.lua = Mock(side_effect=failure("unbound"))
            p = client(cam)
            p.log = log.append
            with redirect_stdout(StringIO()):
                self.assertFalse(p.play(play.parse("window world")))
            self.assertEqual((log[-1]["line"], log[-1]["next"], log[-1]["stopped"]), (1, 1, "unbound"))

    def test_hero_menu(self):
        for page in ("Inventory", "Magic", "Map", "Journal"):
            menu = dict(window="hero", page=page, menu="100", free=False)
            self.verify(Camera(menu, menu, menu, WORLD), f"menu {page}\nwindow hero\nback", True,
                        [("menu", page), ("back", page)])

    def test_pick(self):
        page = dict(window="hero", page="Magic", menu="1")
        for same in (True, False):
            p = client(Camera(page))
            p.act = Mock(side_effect=[dict(state="sent", item="10"),
                                     dict(page="Magic", item="10" if same else "11", row="Spell", selected=True)])
            if same:
                self.assertEqual(p.do_pick("Spell"), "Spell")
            else:
                with self.assertRaises(play.Stop):
                    p.do_pick("Spell")
            self.assertEqual([x.args[0] for x in p.act.call_args_list], ["pick", "picked"])

    def test_spell_cancel_only(self):
        hero = dict(window="hero", page="Magic", menu="1")
        for answer, right in (("Maybe", True), ("No", False), ("No", True)):
            subject = "Starlight" if right else "Flare"
            msg = dict(window="message", labels=[f"Delete the spell “{subject}”?", "No", "Yes"])
            p = client(Camera(hero, msg, hero))
            p.checked_rays = True
            p.do_shot = Mock()
            p.act = Mock(side_effect=[dict(state="sent", item="7"), {}, dict(item="7")])
            if answer == "No" and right:
                self.assertEqual(p.do_delete("Starlight | No"), msg["labels"][0])
                p.do_shot.assert_called_once_with("magic_delete_en")
                self.assertEqual(p.act.call_args_list[1].args, ("cancel", msg["labels"][0], "No"))
            else:
                with self.assertRaises(play.Stop):
                    p.do_delete(f"Starlight | {answer}")
                self.assertLessEqual(p.act.call_count, int(answer == "No"))
                p.do_shot.assert_not_called()

    def test_spell_confirmed_and_left(self):
        hero = dict(window="hero", page="Magic", menu="1")
        p = client(Camera(hero, dict(window="message", labels=["Удалить заклинание «Свет»?", "Нет", "Да"]), hero, hero, WORLD))
        p.act = Mock(side_effect=lambda verb, *_: dict(state="sent", item="7"))
        p.do_delete("Свет | Да | leave")
        self.assertEqual([x.args[0] for x in p.act.call_args_list], ["delete", "press", "back"])

    def test_spell_confirmed(self):
        hero = dict(window="hero", page="Magic", menu="1")
        for answer, question, gone in (("Да", "Удалить заклинание «Свет»?", True), ("Yes", "Delete the spell “Свет”?", True),
                                       ("Да", "Удалить заклинание «Тьма»?", True), ("Да", "Удалить заклинание «Свет»?", False)):
            p = client(Camera(hero, dict(window="message", labels=[question, "Нет", "No", answer]), *[hero] * 400))
            p.act = Mock(side_effect=lambda verb, *_: dict(state="sent", item="7") if verb == "delete" else {} if verb == "press" or gone else dict(item="7"))
            if "Свет" in question and gone:
                self.assertEqual(p.do_delete("Свет | " + answer), question)
                self.assertEqual(p.act.call_args_list[1].args, ("press", answer, question))
            else:
                with self.assertRaises(play.Stop):
                    p.do_delete("Свет | " + answer)
                self.assertEqual(any(x.args[0] == "press" for x in p.act.call_args_list), "Свет" in question)

    def test_red(self):
        self.verify(Camera(chest(red=True)), USE, False, [])

    def test_lock(self):
        self.verify(Camera(chest(lock="Легкий")), USE, False, [])

    def test_door(self):
        for lock, red, allowed in ((None, False, True), ("Easy", False, False), (None, True, False)):
            gate = chest("Дверь: Дом", red=red, lock=lock)
            gate["focus"]["door"] = "Дом"
            self.verify(Camera(gate, WORLD), "enter Oblivion:3566E | Дверь: Дом | Открыть", allowed,
                        [("use", "0003566E")] if allowed else [])

    def test_have(self):
        self.verify(Camera(), "running Oblivion:355E1 1\nstage Oblivion:355E1 40\n"
                    "have player Oblivion:F 100\nhave Oblivion:3566E Oblivion:F 2", True, [])
        self.verify(Camera(), "have player Oblivion:F 99", False, [])

    def test_wrong_count(self):
        self.verify(Camera(LOOT), "take Key 2", False, [])

    def test_transfer(self):
        other = dict(LOOT, inside=[], mine=[KEY])
        self.verify(Camera(LOOT, other), "take Key", True, [("take", "Key")])
        self.verify(Camera(dict(other, tab="hero"), dict(LOOT, tab="hero")), "put Key", True, [("put", "Key")])
        self.verify(Camera(LOOT, dict(other, mine=[])), "take Key", False, [("take", "Key")])

    def test_closed_instead_of_transfer(self):
        self.verify(Camera(LOOT, WORLD), "take Key", False, [("take", "Key")])

    def test_transfer_panels(self):
        closed = dict(LOOT, inside=[], mine=[KEY])
        opened = dict(closed, expanded=True)
        hero = dict(opened, tab="hero")
        moved = dict(LOOT, expanded=True, tab="hero")
        self.verify(Camera(closed, closed, opened, hero, moved), "put Key", True,
                    [("expand", "hero"), ("tab", "hero"), ("put", "Key")])
        self.verify(Camera(moved, dict(moved, tab="container"), opened), "take Key", True,
                    [("tab", "container"), ("take", "Key")])
        self.verify(Camera(closed, closed), "put Key", False, [("expand", "hero")])
        self.verify(Camera(closed, dict(opened, box="7.9")), "put Key", False, [("expand", "hero")])
        self.verify(Camera(closed, hero, moved), "put Key", True, [("expand", "hero"), ("put", "Key")])

    def test_transfer_actions(self):
        script = play.SCREEN
        self.assertNotIn("RegisterSendButtonSwitchToInventoryHandler", script)
        for n in (40, 46):
            root = ROOT/".work/coord33/runs/d1234desk2"
            command = json.loads((root/f"op{n:03}.json").read_bytes())["arg"][0]
            result = json.loads((root/f"op{n:03}.out").read_bytes())
            prefix = "/Game/Dev/Input/UserInterface/InputActions/Specific/ContainerMenu/"
            action = result.removeprefix("OK ")
            self.assertIn(prefix+"IA_UI_Specific_ContainerMenu_"+action, command)
            self.assertIn(prefix, script)
            self.assertIn('"'+action+'"', script)

    def test_closed_with_unrelated_count(self):
        self.verify(Camera(LOOT, WORLD), "take Key\nhave player Oblivion:F 100", False, [("take", "Key")])

    def test_missing_reply(self):
        talk = dict(window="dialogue", speaker="Alice", speaking=False, line="Hi", options=["No"])
        self.verify(Camera(talk), "say Alice | Yes", False, [])

    def test_no_spoken_answer(self):
        talk = dict(window="dialogue", speaker="Alice", speaking=False, line="Hi", options=["Yes"])
        for window in ("world", "quest", "message", "loot"):
            self.verify(Camera(talk, dict(WORLD, window=window)), "say Alice | Yes", False, [("say", "Yes")])

    def test_notice_queue(self):
        cam = Camera()
        def notice(script, arg):
            self.assertIn('"none"', script)
            self.assertEqual(arg, "Bought")
            return "none" if cam.now < 7 else "path\tBought"
        cam.lua = notice
        self.verify(cam, "toast Bought", True, [])
        self.assertGreaterEqual(cam.now, 7)

    def test_stale(self):
        stale = chest()
        stale["focus"]["fresh"] = False
        self.verify(Camera(stale), USE, False, [])
        self.verify(Camera(stale, chest(), LOOT), USE, True, [("use", "0003566E")])

    def test_reject(self):
        self.verify(Camera(chest(red=True)), "reject "+USE+" => red", True, [])
        self.verify(Camera(chest(red=True, lock="Easy")), "reject "+USE+" => locked", True, [])
        self.verify(Camera(chest(red=True, lock="Easy")), "reject "+USE+" => red", True, [])
        self.verify(Camera(chest(lock="Easy")), "reject "+USE+" => red", False, [])
        self.verify(Camera(chest()), "reject "+USE+" => red", False, [])
        self.verify(Camera(chest(label="Other")), "reject "+USE+" => wrong caption", True, [])
        self.verify(Camera(dict(window="dialogue", speaker="Alice", speaking=False, line="Hi", options=["No"])),
                    "reject say Alice | Yes => not offered", True, [])

    def test_host_limits(self):
        for deadline, n in ((99, 1), (200, 490)):
            cam = Camera(WORLD)
            cam.desk.n = n
            p = client(cam)
            p.deadline = deadline
            with self.assertRaises(play.Stop):
                p.fit_case(play.parse("go coc FortMagia02"))
            self.assertEqual(cam.desk.n, n)
        p.deadline, cam.desk.n = 100, 489
        p.fit_case(play.parse("go coc FortMagia02"))

    def test_kit_offer_and_running(self):
        source = ROOT/".work/coord33/runs/d19ru46b"
        ru = json.loads((source/"op026.out").read_bytes()).split("\t")[-1].partition("=")[2]
        reply = json.loads((source/"op031.out").read_bytes()).split("\t")[3]
        en = ROOT/".work/plays/d20enfull61a/WATERFRONT_EN_22.jsonl"
        state = [json.loads(row).get("screen", {}) for row in en.read_text("utf8").splitlines()]
        initial = next(row for row in state if row.get("window") == "dialogue" and not row["speaking"] and row["options"])
        for file, choices in (("KIT", initial["options"]), ("KIT_RU", [ru])):
            script = play.parse((HERE/"plays"/(file+".play")).read_text("utf8"))
            commands = {v: arg for _, v, arg in script}
            self.assertEqual(commands["running"], "LI_EmpireHeart:4772 1")
            self.assertEqual(commands["stage"], "LI_EmpireHeart:4772 10")
            self.assertIn(commands["say"].split(" | ")[1], choices)
            if file == "KIT_RU":
                self.assertIn(commands["heard"], reply)
            talk = dict(window="dialogue", speaking=False, options=choices)
            self.verify(Camera(talk), "offer "+commands["offer"], True, [])
            self.verify(Camera(dict(talk, options=choices+["Extra"])), "offer "+commands["offer"], False, [])
            p = client(Camera())
            p.order.append("li_empireheart")
            p.forms.form = lambda n: 5000 if n == 0x01004772 else 0
            p.do_running(commands["running"])
            p.forms.read = lambda a, size: bytes([4])
            with self.assertRaises(play.Stop):
                p.do_running(commands["running"])

    def test_say(self):
        talk = dict(window="dialogue", speaker="Alice", speaking=False, line="Hi", options=["Yes", "No"])
        self.verify(Camera(talk, talk, dict(talk, line="Thank you")), "offer No | Yes\nsay Alice | Yes\nheard Thank",
                    True, [("say", "Yes")])

    def test_other_speaker(self):
        talk = dict(window="dialogue", speaker="Alice", speaking=False, line="Hi", options=["Yes"])
        self.verify(Camera(talk, dict(talk, line="OK")), "say Bob | Yes", False, [])

    def test_heard_other_talk(self):
        talk = dict(window="dialogue", speaker="Alice", conversation="11", speaking=False, line="Hi", options=["Yes"])
        self.verify(Camera(talk, dict(talk, line="OK"), dict(talk, conversation="12")),
                    "say Alice | Yes\nheard OK", False, [("say", "Yes")])

    def test_message(self):
        sale = dict(window="message", labels=["40000", "Buy", "Cancel"])
        self.verify(Camera(sale, WORLD), "message 40000 | Buy", True, [("press", "Buy")])
        self.verify(Camera(sale, WORLD), "message 25000 | Buy", False, [])

    def test_update_over_loot(self):
        quest = dict(window="quest", labels=["Задание обновлено", "TG01"])
        self.verify(Camera(quest, quest, LOOT, LOOT, LOOT, WORLD), "continue? TG01\nwindow loot\nclose",
                    True, [("continue", "TG01"), ("close", "")])

    def test_empty_map(self):
        cls = marker_player()
        for rows in ([], [[14, "", 3, 5]]):
            cam = Camera(WORLD, map_rows=rows)
            with self.assertRaisesRegex(cls.do_markers.__globals__["Stop"], "no world map|incomplete map controls"):
                client(cam, cls).do_markers("before")
            self.assertEqual(cam.sent.count(("markers", "open")), 1)


class PictureChecks(unittest.TestCase):
    """Use a real closed host output, never the active operator directory."""
    def setUp(self):
        trial = tempfile.TemporaryDirectory(dir=ROOT/".work/tmp")
        self.addCleanup(trial.cleanup)
        root = Path(trial.name)
        self.p = client(Camera())
        self.p.checked_rays = True
        self.p.film, self.p.folder = root/"film", root/"out"
        self.desk = self.p.cam.desk
        self.desk.run, self.desk.n, self.desk.blocked = root/"run", 48, False
        for folder in (self.p.film, self.p.folder, self.desk.run):
            folder.mkdir()
        self.frame = (ROOT/".work/coord33/runs/d20ru60a/op048.webp").read_bytes()
        self.assertEqual(self.frame[8:12], b"WEBP")
        self.assertEqual(int.from_bytes(self.frame[4:8], "little")+8, len(self.frame))

    def frame_at(self, stamp, body):
        path = self.p.film/f"{stamp}.webp"
        path.write_bytes(body)
        os.utime(path, (stamp, stamp))

    def test_view_whole(self):
        self.frame_at(103, b"")
        self.frame_at(102, self.frame[:-1])
        self.frame_at(101, self.frame)
        self.frame_at(100, self.frame)
        with patch.object(play.time, "time", return_value=100), patch.object(play.time, "sleep"):
            self.assertEqual(self.p.do_view("proof"), "101.webp")
        self.assertEqual((self.p.folder/"proof.webp").read_bytes(), self.frame)
        self.assertEqual(self.desk.n, 48)

    def test_view_stale(self):
        self.frame_at(99, self.frame)
        with patch.object(play.time, "time", return_value=100), patch.object(play.time, "sleep"):
            with self.assertRaises(play.Stop):
                self.p.do_view("old")
        self.assertFalse(any(self.p.folder.iterdir()))

    def shot(self, body, error):
        def capture(*args):
            self.desk.blocked = True
            (self.desk.run/"op048.webp").write_bytes(body)
            raise ValueError(error)
        self.desk.call = Mock(side_effect=capture)
        try:
            self.p.do_shot("proof")
        finally:
            self.desk.call.assert_called_once_with("view", [])

    def test_shot_once(self):
        self.shot(self.frame, "refused operation captured")
        self.assertEqual((self.desk.n, self.desk.blocked), (49, False))
        self.assertEqual((self.p.folder/"proof.webp").read_bytes(), self.frame)
        self.assertEqual(self.p.look, ["proof.webp"])

    def test_shot_lost(self):
        with self.assertRaises(play.Stop):
            self.shot(self.frame, "timeout")
        self.assertEqual((self.desk.n, self.desk.blocked), (48, True))
        self.assertFalse(any(self.p.folder.iterdir()))

    def test_shot_empty(self):
        with self.assertRaises(play.Stop):
            self.shot(b"", "refused operation captured")
        self.assertEqual((self.desk.n, self.desk.blocked), (48, True))

    def test_shot_partial(self):
        with self.assertRaises(play.Stop):
            self.shot(self.frame[:-1], "refused operation captured")

    def test_clock_arrives_and_gives_the_speed_back(self):
        p = client(Camera())
        state = dict(at=1*24+11.8, speed=30.0, tick=0.0)
        p.clock_now = lambda: (state["at"], state["speed"])
        lines = []
        def cmd(line):
            lines.append(line)
            state["speed"] = float(line.split()[-1])
        def sleep(seconds):
            state["tick"] += seconds
            state["at"] += seconds * state["speed"] / 3600
        p.do_cmd, p.sleep, p.clock = cmd, sleep, lambda: state["tick"]
        self.assertTrue(p.do_clock("7 2").startswith("day 7, 2"))
        self.assertEqual(lines, ["set timescale to 20000", "set timescale to 3000", "set timescale to 30"])
        with self.assertRaises(play.Stop):
            p.do_clock("6 0")

    def test_camera_turns_the_numbers(self):
        cam = Camera()
        cam.lua = Mock(side_effect=["moved", "still", "invalid"])
        cam.desk.call = Mock()  # The journal of the stand reads only console lines among the sends, d20rufull62a op138.
        p = client(cam)
        p.do_camera("100 -200 10 180 -5")
        self.assertEqual(cam.lua.call_args_list[0].args, ("return actions.wcam(arg)", "143 286 14 90.0 -5.0"))
        cam.desk.call.assert_not_called()
        with self.assertRaises(play.Stop):
            p.do_camera("1 2 3 0 0")

    def test_shot_requires_rays(self):
        self.p.checked_rays = False
        self.p.act = Mock(return_value=dict(rays=[1, 0]))
        self.desk.call = Mock()
        with self.assertRaises(play.Stop):
            self.p.do_shot("blocked")
        self.p.act.assert_called_once_with("rays")
        self.desk.call.assert_not_called()


class Travel(unittest.TestCase):
    def test_a_travel_is_never_a_plain_line(self):
        """d21rugate63a op029 and op031: two of them within two seconds ended the host while the game stood."""
        for line in ("player.positionworld 1 2 3 4 Tamriel", "player.moveto 1234", "player.setpos x 5", "coc TestHall", "COW Tamriel 1 2"):
            with self.assertRaisesRegex(ValueError, "line 2: a travel goes by go or jump"):
                play.parse("rays\ncmd " + line)
        self.assertEqual(len(play.parse("go coc TestHall\njump player.positionworld 1 2 3 4 Tamriel\ncmd set cost to 1\ncmd player.getpos x")), 4)

    def test_a_travel_of_the_play_before_is_waited_for(self):
        """d60rukey74c: a play was cut behind its travel, the next one travelled at once and the host closed the run."""
        camera = Mock()
        with tempfile.TemporaryDirectory() as folder:
            camera.desk.run = Path(folder)
            player = client(camera)

            def sent(n, age, *arg):
                path = Path(folder) / f"op{n:03}.intent"
                path.write_text(json.dumps({"op": "send", "arg": list(arg)}), "utf8")
                os.utime(path, (1000 - age, 1000 - age))
            self.assertEqual(player.owed(1000), 0)                      # a new run
            sent(3, 90, "kcscmd", "coc TestXenon")
            self.assertEqual(player.owed(1000), 0)                      # long ago
            sent(8, 30, "kcscmd", "coc TestIst4")
            sent(9, 20, "lua", "return 1")
            sent(12, 5, "kcscmd", "player.setlevel 3")
            self.assertEqual(player.owed(1000), play.PAUSE - 30)        # the newest travel, whatever came behind it
            sent(13, 1, "kcscmd", "cow Tamriel -18 24")
            self.assertEqual(player.owed(1000), play.PAUSE - 1)


if __name__ == "__main__":
    unittest.main()
