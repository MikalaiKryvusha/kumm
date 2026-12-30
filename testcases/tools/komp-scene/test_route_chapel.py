"""Offline Arkay checks with the actual d20 paired records and the existing Lua reader."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import route_chapel as ch
from test_route_agni import Stand, probe
from test_game_route import Camera


def setup(fault="", lang="ru"):
    s = Stand("d20" + lang + "47replay", lang)
    seed = probe("end", lang=lang)
    f, p = seed.forms, seed.prefix
    hero = f.form(20)
    tamriel = f.put(0x3C, 0x35)
    interior = f.put(p | ch.ROOM, 0x30)
    outside = f.put(0x5F6C, 0x30)
    parent = f.put(0x23777, 0x30)
    f.words[hero+128] = outside
    for cell in (outside,parent):
        f.words[cell+0x79] = 0
        f.words[cell+0xC8] = tamriel
    f.words[interior+0x79] = 1
    f.words[f.form(p|ch.OUT)+128] = parent
    f.words[f.form(p|ch.BACK)+128] = interior
    if fault == "world":
        f.words[parent+0xC8] = 0
    if fault == "key":
        f.carried = 0
    cam = Camera()
    cam.desk = seed.desk
    real = cam.lua

    def request(body, arg):
        entering = f.words[hero+128] == outside
        dest = ch.TEXT[lang]["chapel"] if entering else "Tamriel"
        verb = arg.split()[2]
        prefix, action, lock = ("Дверь: ","Открыть","Очень сложный") if lang=="ru" else ("Door: ","Open","Very Hard")
        actor = p | (ch.OUT if entering else ch.BACK)
        if fault == "wrongDoor":
            actor += 1
        if fault == "title" and entering:
            dest = "Other"
        item = f"focus {actor:08X} 0001DE1F Door_C /Example.Door TESObjectCONT model label {dest} E | {action} | {prefix}{dest}"
        if cam.clicks == 0 and fault != "unlocked":
            item += " | " + lock
        cam.data = ["target",item,item,"first 2990 -3790 8410 Door_C"]
        cam.fault = "neutral"
        if fault in ("red","fall","drift","neighbor","stale") and (verb == "cross" or fault != "drift"):
            cam.fault = "" if fault == "red" else fault
        value = real(body,arg)
        cam.desk.n += 1
        if verb == "cross" and "submitted" in value:
            if fault == "lost":
                raise TimeoutError("no response")
            if fault != "noTravel":
                f.words[hero+128] = interior if entering else outside
            if fault == "consumed":
                f.carried = 0
        return value

    cam.lua = request
    return ch.Chapel(cam, f, s), cam


def load(_, send):
    send()
    return dict(travel_s=45, still_s=38)


def approve(review):
    return review["decision"]


@patch.object(ch, "travel", load)
class Tests(unittest.TestCase):
    def test_round_trip(self):
        for lang in ("ru", "en"):
            with self.subTest(lang=lang):
                route, cam = setup(lang=lang)
                result = route.run(approve)
                self.assertEqual(cam.clicks,3)
                self.assertEqual([x["after"]["cell"] for x in result["steps"]],
                                 [route.probe.prefix | ch.ROOM, 0x5F6C, route.probe.prefix | ch.ROOM])
                self.assertEqual(len(cam.calls),12)
                with self.assertRaises(ValueError):
                    route.run(approve)

    def test_refused_before_input(self):
        for fault in ("world","key","wrongDoor","unlocked","title","red","fall","drift","neighbor","stale"):
            with self.subTest(fault=fault):
                route, cam = setup(fault)
                with self.assertRaises(ValueError):
                    route.run(approve)
                self.assertEqual(cam.clicks,0)

    def test_decisions_are_independent(self):
        route, cam = setup()
        first = []
        def reused(review):
            first.append(review["decision"])
            return first[0]
        with self.assertRaises(ValueError):
            route.run(reused)
        self.assertEqual(cam.clicks, 1)

    def test_no_retry_after_changed_effect(self):
        for fault in ("consumed","noTravel","lost"):
            route, cam = setup(fault)
            with self.assertRaises((ValueError,TimeoutError)):
                route.run(approve)
            with self.assertRaises(ValueError):
                route.run(approve)
            self.assertEqual(cam.clicks,1)

    def test_wrong_lock_or_link(self):
        s = Stand("d20ru47replay", "ru")
        raw = (s.pack/s.items[ch.DATA+ch.HEART]["source"]).read_bytes()
        rows = ch.ag.agni326.records(raw)
        for ref, tag in ((ch.OUT,b"XLOC"),(ch.OUT,b"XTEL"),(ch.BACK,b"XTEL")):
            row = rows[ref]
            value = ch.ag.agni326.one(row,tag)
            bad = row._replace(body=row.body.replace(value,b"!" + value[1:]))
            with self.assertRaises(ValueError):
                ch.check_pair(rows | {ref: bad})


if __name__ == "__main__":
    unittest.main(verbosity=2)
