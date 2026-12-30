"""Build aliases and stale receipts must stop before any worker is assigned."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import profile47 as profiles
from replay import Archive


class Profiles(unittest.TestCase):
    def test_explicit_run_kind(self):
        for name,kind in [("d20pair47a","pair"),("d20ru47b","solo")]:
            self.assertEqual(profiles.inputs(name,kind),profiles.inputs("d20","build"))
        for name,kind in [("d19pair47a","pair"),("d20ru47b","pair"),("d20pair47a","solo"),
                          ("../d20","build"),("d2099ru47a","solo")]:
            with self.assertRaises(ValueError):
                profiles.inputs(name,kind)

    def test_two_pinned_archives(self):
        for name in ("d19","d20"):
            a = Archive(Path(".work"))
            b = profiles.inputs(name,"build")
            order = profiles.inspect(a,b)
            self.assertEqual((order[0x6E],order[0x6F]),("OuterSuburbs_AIO.esp","LI_EmpireHeart.esp"))
            for changes in (dict(files=900),dict(slot=110),dict(game_sha="0"*64),dict(heart="1"*64)):
                with self.assertRaises(ValueError):
                    profiles.inspect(a,dict(b,**changes))

    def test_crossed_pair(self):
        a = Archive(Path(".work"))
        old, fresh = [profiles.inputs(k,"build") for k in ("d19","d20")]
        with self.assertRaises(ValueError):
            profiles.inspect(a,dict(fresh,receipts=old["receipts"],receipt=old["receipt"]))
        with self.assertRaises(ValueError):
            profiles.inspect(a,dict(fresh,pack=old["pack"],catalog=old["catalog"]))


if __name__=="__main__":
    unittest.main(verbosity=2)
