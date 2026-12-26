"""Negative controls for interview 070. No installed data is edited."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import komp_shared_icons as a

KEY = "menus/icons/clutter/t_iconvenisonsteak.uasset"
VENISON = "/Game/Art/Venison"
BEEF = "/Game/Art/Beef"


def row(n, model):
    return dict(owner="oblivion.esm", form=f"{n:06x}", edid=f"Item{n}", kind="ingredient", models=[model])


def make(records, inspect=lambda r: []):
    return a.plan({KEY: dict(models={x for r in records for x in r["models"]}, records=records)},
                  {KEY: "shot"}, {KEY: {"shot": {VENISON.lower()}}}, inspect)


class Audit(unittest.TestCase):
    def test_share_only_matching_appearance(self):
        rows = [row(1, VENISON), row(2, BEEF), row(3, BEEF), row(4, BEEF)]
        routes, pending, jobs = make(rows, lambda r: ["gold"] if r["edid"] == "Item4" else [])
        self.assertFalse(pending)
        self.assertEqual(len(routes), 3)
        self.assertEqual(len(jobs), 2)
        self.assertEqual(routes["oblivion.esm", 2, KEY][1], routes["oblivion.esm", 3, KEY][1])
        self.assertNotEqual(routes["oblivion.esm", 2, KEY][1], routes["oblivion.esm", 4, KEY][1])
        self.assertEqual(sum("reviewMaterials" in job for job in jobs.values()), 1)
        self.assertEqual(make([row(1, VENISON), row(2, VENISON)]), ({}, [], {}))

    def test_missing_and_retry(self):
        rows = [row(1, VENISON), row(2, BEEF)]
        routes, pending, jobs = make(rows, lambda r: None)
        self.assertTrue(pending)
        self.assertFalse(routes or jobs)
        good = make(rows)
        self.assertEqual(good, make(rows[::-1]))
        self.assertEqual(len(good[0]), 1)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            make(rows+[rows[1]])
        with patch.object(a.hashlib, "sha256") as h:
            h.return_value.hexdigest.return_value="a"*64
            with self.assertRaisesRegex(ValueError,"collision"):
                make(rows+[row(3, "/Game/Art/Boar")])
        self.assertEqual(good, make(rows))

    def test_linked_key_is_not_a_skull_by_default(self):
        rows = [row(1, VENISON), row(2, BEEF)]
        rows[1]["artForm"] = ("miscitem", "another")
        routes, pending, jobs = make(rows)
        self.assertFalse(routes or jobs)
        self.assertIn("another item type", pending[0][2])

    def test_plain_and_ghost_are_distinct(self):
        records = [row(1, VENISON), row(2, VENISON)]
        args = ({KEY: dict(models=[VENISON],records=records)}, {KEY:"shot"},
                {KEY:{"shot":{VENISON.lower()}}}, lambda r: ["ghost"] if r["edid"]=="Item2" else [])
        self.assertFalse(a.plan(*args)[0])
        routes,pending,jobs = a.plan(*args,{(KEY,"shot",VENISON.lower()):()})
        self.assertEqual(list(routes), [("oblivion.esm",2,KEY)])
        self.assertEqual(next(iter(jobs.values()))["reviewMaterials"], ["ghost"])
        self.assertFalse(pending)

    def test_form_links_preserve_record_identity_and_select_worn_mesh(self):
        key="menus/icons/armor/f/t_cuirass.uasset"
        record = row(7,VENISON)
        record["kind"]="armor"
        index={key:dict(records=[record],models=[VENISON])}
        def meshes(kind,name):
            self.assertEqual((kind,name),("armor","Coat"))
            return ["/Game/SK_Coat_M","/Game/SK_Coat_F"]
        result=a.mapped_items(index,{("oblivion.esm",7):"/Game/Forms/items/armor/Coat"},meshes)
        self.assertEqual(result,{1:1})
        self.assertEqual(record["models"],["/Game/SK_Coat_F"])
        self.assertEqual(record["edid"],"Item7")
        self.assertEqual(record["artForm"],("armor","coat"))

    def test_only_localized_text_may_differ(self):
        def patch(name,price):
            return a.S["record"](b"TES4",0,b"")+a.S["record"](b"BOOK",1,
                a.S["field"](b"FULL",name)+a.S["field"](b"DATA",price))
        english=patch(b"Book",b"10")
        self.assertEqual(a.nontext(english),a.nontext(patch(b"LOC_FN_Book",b"10")))
        self.assertNotEqual(a.nontext(english),a.nontext(patch(b"Book",b"11")))

    def test_mapping_files_and_conflicting_languages(self):
        with tempfile.TemporaryDirectory(dir=a.WORK/"tmp") as tmp:
            root=Path(tmp)
            catalog={"artifacts":{}, "profiles":[], "voiceVariants":[]}
            def put(lang, data):
                filename=root/lang
                filename.write_bytes(data)
                catalog["artifacts"][lang]=dict(path=a.DATA+"SyncMap/Example.ini", source=lang,
                                                sha256=hashlib.sha256(data).hexdigest())
            text=(b"[Meshes]\n;000123=/Game/Forms/items/book/Fake.Fake\n"
                  b"000123=/Game/Forms/magic/potion/Red.Red\n")
            for lang in ("ru","en"):
                put(lang,text)
                catalog["profiles"].append(dict(id="full",plugins=["Example.esp"],artifacts=[lang]))
            self.assertEqual(a.mappings(root,catalog),{("example.esp",0x123):"/Game/Forms/magic/potion/Red"})
            put("ru",text.replace(b"Red",b"Blue"))
            with self.assertRaisesRegex(ValueError,"disagree"):
                a.mappings(root,catalog)
            put("ru",text+b"000123=/Game/Forms/items/book/Fake.Fake\n")
            with self.assertRaisesRegex(ValueError,"conflicting forms"):
                a.mappings(root,catalog)
            put("ru",text)
            self.assertEqual(len(a.mappings(root,catalog)),1)

    def test_actual_hood_and_bottle(self):
        meshes=a.mesh_reader(a.WORK/"ki050")
        self.assertEqual({a.last(m).lower() for m in meshes("clothing","BlackHood")},
                         {"sk_standardrobe_hood_f","sk_standardrobe_hood_m"})
        self.assertEqual([a.last(m).lower() for m in meshes("potion","DrinkArgonianBloodwine")],
                         ["sm_argonianbloodwine"])

    def test_last_winner_and_references(self):
        target = ("oblivion.esm", 2, KEY)
        routes = {target: ("Item2", "menus/icons/clutter/t_iconfood.uasset")}
        field = a.S["field"]
        body = (field(b"EDID", b"Item2\0")+field(b"ICON", b"Clutter\\IconVenisonSteak.dds\0")+
                field(b"SCRI", b"\x44\x00\x00\x02")+field(b"DATA", b"keep-price"))
        key = (b"INGR", "oblivion.esm", 2)
        rec = a.FILE["Record"](0,0,b"INGR",key[1:],0,body)
        found = {key: (lambda n: ("magic.esp", n & 0xffffff),rec,"balance.esp")}
        chosen, blocked = a.selections(found, routes)
        self.assertFalse(blocked)
        with self.assertRaisesRegex(ValueError,"masters"):
            a.compile_records(["Oblivion.esm"],chosen)
        plugin = a.compile_records(["Oblivion.esm","Magic.esp"],chosen)
        self.assertEqual(a.verify(plugin,chosen)[key],"Item2")
        self.assertIn(b"\x44\x00\x00\x01",plugin)
        for before, after in ((b"keep-price",b"fake-price"),(b"\x44\x00\x00\x01",b"\x43\x00\x00\x01")):
            with self.assertRaises(ValueError):
                a.verify(plugin.replace(before,after),chosen)
        with self.assertRaisesRegex(ValueError,"changed winners"):
            a.selections({}, routes)
        extra = rec._replace(body=body+field(b"UNKN",b"reference"))
        guarded, blocked = a.selections({key:(None,extra,"unknown")}, routes)
        self.assertFalse(guarded)
        self.assertTrue(blocked)
        self.assertEqual(a.verify(plugin,chosen)[key],"Item2")


if __name__ == "__main__":
    unittest.main()
