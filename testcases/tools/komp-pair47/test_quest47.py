"""Pinned command bytes, real guild reader and test-only process doubles."""
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent))
import quest47 as q
from replay import Archive, HERE, decode

a = Archive(Path(".work"))
settings = decode((HERE/"d20.json").read_bytes())
pack = a.obj("komp051/d20/catalog.json",settings["catalog"])
order, = [v["plugins"] for v in pack["profiles"] if v["id"]=="full" and v["language"]=="ru"]
a.raw("coord47/check.py","45de8cbbdf9958805c1bb642f55cc943431825a21f5266dbeec5468dfc081629")
sys.path.insert(0,str(a.work/"coord47"))
import check as guild


class Quest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base, cls.blocks = q.archive()

    def model(self,case,flags=(1,)):
        # Observe uses the project's inventory reader and real d20 load order.
        f = guild.Fixture(case,order)
        f.base = self.base
        raw = f.read
        remaining = list(flags)
        def read(addr,size):
            if addr>=self.base:
                return self.blocks[addr-self.base,size]
            if addr==f.quest+0x78:
                return bytes([remaining.pop(0) if len(remaining)>1 else remaining[0]])
            return raw(addr,size)
        f.read = read
        return f

    def before(self,forms,role):
        return q.prepare(forms,dict(pid=4,stand=role),lambda:None,order,exe_sha=q.PIN,
                         location=lambda f:f.loc,observe=guild.observe)

    def test_build_and_controls(self):
        with self.assertRaisesRegex(ValueError,"executable SHA"):
            q.archive(HERE/"d20.json")
        with self.assertRaisesRegex(ValueError,"unsupported"):
            q.state(self.model("B0"),lambda:None,exe_sha="0"*64)
        for key in [(q.ROW+64,8),(q.EVAL,0x4F),(q.EXECUTE,0x73)]:
            block = self.blocks[key]
            self.blocks[key] = bytes(len(block))
            try:
                with self.assertRaises(ValueError):
                    self.before(self.model("B0"),"A")
            finally:
                self.blocks[key] = block

    def test_raw_flags_and_completed(self):
        for flags in range(256):
            row = q.predicate(flags)
            self.assertEqual(row["running"],flags%2==1)
            self.assertEqual(row["completed"],flags%4>=2)
        for flags in (0,2,3,4,7,255):
            with self.assertRaisesRegex(ValueError,"no active"):
                self.before(self.model("B0",(flags,)),"A")
        for flags in (1,5,129):
            row = self.before(self.model("B0",(flags,)),"A")
            self.assertTrue(row["quest"]["running"])
            self.assertFalse(row["activation_allowed"])
        with self.assertRaisesRegex(ValueError,"changed"):
            self.before(self.model("B0",(0,1)),"A")

    def test_two_cases_and_wrong_room_or_count(self):
        for role,case in (("A","B0"),("B","B3")):
            f = self.model(case)
            f.stage = 0
            self.assertEqual(self.before(f,role)["case"],case)
            f.items[f.loc["player"]] = [(0x8032,2)]
            with self.assertRaises(ValueError):
                self.before(f,role)
            f = self.model(case)
            f.stage = 60
            with self.assertRaises(ValueError):
                self.before(f,role)
            with self.assertRaisesRegex(ValueError,"wrong room"):
                self.before(self.model(case),"A" if role=="B" else "B")
        f = self.model("B3")
        f.items[f.recipient] = [(0x8032,1)]
        with self.assertRaises(ValueError):
            self.before(f,"B")
        f = self.model("B0")
        f.types[f.quest] = 0x31
        with self.assertRaisesRegex(ValueError,"QUST"):
            self.before(f,"A")

    def test_immutable_console_refusal_and_another_quest(self):
        old = a.obj("coord47/d19ru47a-ok-D0-empty.json")
        self.assertEqual((old["quest"],old["raw_flags"],old["stage"]),("000355E1",5,0))
        self.assertTrue(q.predicate(old["raw_flags"])["running"])
        path = "coord33/runs/d20ru47a/op012"
        self.assertEqual(a.raw(path+".intent"),a.raw(path+".json"))
        self.assertEqual(a.obj(path+".json")["identity"]["pid"],25984)
        self.assertEqual(a.obj(path+".out"),"OK CONSOLE47 unavailable")
        with self.assertRaisesRegex(ValueError,"no active"):
            q.active(dict(quest=old["quest"],stage=0,**q.predicate(5)))

    def test_operator_job_wiring(self):
        with patch.dict(sys.modules,{"bound20":SimpleNamespace(BUILD=settings)}):
            for role,case in (("A","B0"),("B","B3")):
                proc = dict(pid=4,stand=role)
                cam = SimpleNamespace(process=proc,live=SimpleNamespace(pid=4))
                f = self.model(case)
                player = f.loc["player"]
                cell = f.form(f.loc["cell"])
                f.words[f.base+0x941F708] = player
                f.words[player+0x80] = cell
                read = f.read
                f.read = lambda a,n:bytes([1]) if a==cell+0x79 and n==1 else read(a,n)
                row = q.job(cam,f,proc,lambda:None)
                self.assertEqual(row["case"],case)
                self.assertFalse(row["activation_allowed"])
                with self.assertRaisesRegex(ValueError,"no active"):
                    q.job(cam,self.model(case,(0,)),proc,lambda:None)
                with self.assertRaisesRegex(ValueError,"wrong private"):
                    q.job(cam,f,dict(proc,pid=8),lambda:None)


if __name__=="__main__":
    unittest.main(verbosity=2)
