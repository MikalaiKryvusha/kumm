"""Use a disposable copy of a real card in the routing tests. No changes to the game or reviews."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

import komp_distinct_art as d


class Routing(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=d.a.WORK/"tmp")
        self.addCleanup(tmp.cleanup)
        self.out=Path(tmp.name)
        self.page=self.out/"page.html"
        self.votes=self.out/"votes.json"
        self.dest=self.out/"new"
        self.key="menus/icons/clothes/ring/t_ki0123456789abcdef_.uasset"
        self.old="menus/icons/clutter/t_iconvenisonsteak.uasset"
        self.label="T_KI0123456789abcdef_"
        self.routes=[["oblivion.esm",0x03365F,self.old,"Beef",self.label]]
        self.save("routes.json",self.routes)
        self.save("reuse.json",{})
        self.picks=[]
        for letter,stem in (("А","t_iconvenisonsteak"),("Б","t_iconbone01")):
            data=(d.a.SRC/f"own_icons/clutter/{stem}.webp").read_bytes()
            self.picks.append(dict(k=letter,image=d.base64.b64encode(data).decode()))
        self.card=dict(key=self.key,n=1,title="Test item",picks=self.picks,sha=d.digest(json.dumps(self.picks,sort_keys=True).encode()),
                       image=self.picks[0]["image"])
        self.refresh()

    def save(self,name,body):
        (self.out/name).write_text(json.dumps(body),"utf8")

    def refresh(self):
        text=json.dumps([self.card])
        catalog=d.digest(text.encode())
        self.page.write_text('<script id="data" type="application/json">'+text+
                             "</script><script>const catalog='"+catalog+"'</script>","utf8")
        self.answers=dict(catalog=catalog,total=1,choices={self.key:dict(n=1,title="Test item",sha=self.card["sha"],choice="yes",pick="Б")})
        self.save("votes.json",self.answers)

    def test_choice_and_no_side_effects(self):
        proposed=d.review(self.page,self.votes)
        self.assertNotEqual(proposed,d.review(self.page,None,pilot=True))
        d.stage(self.out,self.dest,proposed)
        self.assertEqual(d.review(self.page,self.votes),proposed)
        with self.assertRaisesRegex(ValueError,"absent stage"):
            d.stage(self.out,self.dest,proposed)
        paths,images=d.a.ART["sources"](self.dest)
        self.assertEqual(len(paths),1)
        self.assertEqual(images[self.label].read_bytes(),proposed[self.key])
        images[self.label].write_bytes(b"bad")
        with self.assertRaisesRegex(ValueError,"image changed"):
            d.a.ART["sources"](self.dest)

    def test_stale_vote_and_refusal(self):
        for update in (dict(sha="stale"),dict(n=2),dict(pick="В"),dict(choice="no"),dict(choice="")):
            data=copy.deepcopy(self.answers)
            data["choices"][self.key].update(update)
            self.save("votes.json",data)
            with self.assertRaises(ValueError):
                d.review(self.page,self.votes)
        for update in (dict(choices={}),dict(catalog="elsewhere")):
            self.save("votes.json",self.answers|update)
            with self.assertRaises(ValueError):
                d.review(self.page,self.votes)
        self.refresh()
        self.assertEqual(len(d.review(self.page,self.votes)),1)
        self.assertFalse(self.dest.exists())

    def test_missing_and_duplicate_route(self):
        with self.assertRaisesRegex(ValueError,"unknown"):
            d.stage(self.out,self.dest,{"bad":b"fake"})
        self.save("routes.json",self.routes*2)
        with self.assertRaisesRegex(ValueError,"duplicate"):
            d.stage(self.out,self.dest,d.review(self.page,self.votes))
        self.assertFalse(self.dest.exists())

    def test_reject_lost_letter_and_mismatched_title(self):
        for field in ("pick","title"):
            with self.subTest(field=field):
                copy_of_vote=copy.deepcopy(self.answers)
                del copy_of_vote["choices"][self.key][field]
                self.save("votes.json",copy_of_vote)
                with self.assertRaises(ValueError):
                    d.review(self.page,self.votes,partial=True)
        self.answers["choices"][self.key]["title"]="Other item"
        self.save("votes.json",self.answers)
        with self.assertRaises(ValueError):
            d.review(self.page,self.votes,partial=True)

    def test_reference_is_not_a_selectable_picture(self):
        chosen=self.picks[1]["image"]
        body=d.base64.b64decode(chosen)
        del self.card["picks"]
        self.card.update(reference=True,old=self.picks[0]["image"],image=chosen,sha=d.digest(body))
        self.refresh()
        with self.assertRaises(ValueError):
            d.review(self.page,self.votes)
        del self.answers["choices"][self.key]["pick"]
        self.save("votes.json",self.answers)
        self.assertEqual(d.review(self.page,self.votes),{self.key:body})
        self.card["image"]=self.card["old"]
        self.refresh()
        with self.assertRaisesRegex(ValueError,"reference"):
            d.review(self.page,self.votes)

    def test_explicit_partial_keeps_comments_without_selecting_anything(self):
        for choice in ("no",""):
            self.answers["choices"][self.key].update(choice=choice,pick="",comment="Плохо все три")
            self.save("votes.json",self.answers)
            self.assertEqual(d.review(self.page,self.votes,partial=True),{})
        self.answers["choices"][self.key].update(choice="yes",pick="А")
        self.save("votes.json",self.answers)
        self.assertEqual(d.review(self.page,self.votes,partial=True)[self.key],d.base64.b64decode(self.picks[0]["image"]))
        self.answers["choices"][self.key]["choice"]="no"
        self.save("votes.json",self.answers)
        with self.assertRaisesRegex(ValueError,"withdrawn"):
            d.review(self.page,self.votes,partial=True)


if __name__=="__main__":
    unittest.main()
