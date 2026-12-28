"""Reproduce the unnamed-ring refusal and ambiguous caption controls on d10.

Pass --replay RUN to recheck the application-level evidence from a protected E11 run.
"""
import json
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import ring_view

RING = "Золотое кольцо"
GEM = "Великий камень душ"
PAGE = dict(fee=6100, purse=9000, power=1600)
ROOT = "WBP_ModernMenu_EnchantmentMenu_C_2147469829"


def recorded():
    # Selected paths from d1033ring1. The inventory includes a second copy of the label.
    prefix = "VAltarTextBlock UI." + ROOT + ".WidgetTree_2147469828."
    rows = (
        ("Enchantment_ListView.WidgetTree_12.Entry_Name.WidgetTree_1.text_block", RING),
        ("Enchantment_Stats.WidgetTree_2147469509.GoldCost_Value.WidgetTree_2147469502.text_block", "6\u00a0100"),
        ("ItemToEnchant_Text.WidgetTree_2147469706.text_block", RING),
        ("PlayerGold_Value.WidgetTree_2147469724.text_block", "9\u00a0000"),
        ("SoulGem_Text.WidgetTree_2147469702.text_block", GEM),
    )
    return "\n".join([f"{ROOT}\t\t{GEM}\t1600\t6100\t9000\tmenu\tmodel",
                      *(f"{prefix}{path}\t{text}" for path,text in rows),
                      f"WBP_ModernMenu_EnchantmentMenu_C UI.{ROOT}\t"])


def read(raw, name=None):
    return ring_view.snapshot(raw,RING,GEM,PAGE,name)


class Ring(unittest.TestCase):
    def test_selected_before_and_after_name(self):
        body = recorded()
        view = read(body)
        self.assertEqual(view["ring"],RING)
        self.assertEqual(view["values"],dict(price=6100,wallet=9000))
        after = body.replace("\t\t","\tNew ring\t")
        self.assertEqual(read(after,"New ring")["view"],view["view"])
        for raw,name in ((after,None),(body,"New ring"),(after,"Old ring")):
            with self.assertRaises(ValueError):
                read(raw,name)

    def test_refusals(self):
        body = recorded()
        for bad in (body.replace("ItemToEnchant_Text","Unused"),body.replace(GEM,"Other",1),
                    body.replace("706.text_block\t"+RING,"706.text_block\tДругое"),
                    body.replace("702.text_block\t"+GEM,"702.text_block\tДругой"),
                    body.replace("6\u00a0100","9 000"),body.replace("PlayerGold_Value","Stale"),
                    body.replace(ROOT,ROOT+"1",1),body+"\n"+body.splitlines()[3],
                    body.replace(" UI.", " Duplicate.", 1),body.rsplit("\n",1)[0],
                    body+"\n"+body.splitlines()[-1],body+"stray",
                    body+"\n"+body.splitlines()[2].replace("9502","9503")):
            with self.subTest(bad=bad[-80:]),self.assertRaises(ValueError):
                read(bad)

    def test_rebuilt_root(self):
        first = read(recorded())
        second = read(re.sub(r"WidgetTree_\d+", "WidgetTree_33", recorded().replace(ROOT,ROOT+"2")))
        self.assertEqual(first["values"],second["values"])
        self.assertNotEqual(first["view"],second["view"])


def replay(run):
    """Recheck the captured Full RU menu fields, in their original order."""
    if not __debug__:
        raise ValueError("Checks must be enabled")
    assert not any((run/k).exists() for k in ("altar.failed","altar.pending"))
    evidence, verdict = json.loads((run/"ring_payment.json").read_bytes())
    actor,pid,start,boot,receipt,phase = json.loads(evidence)
    session = json.loads((run/"channel-identity.json").read_bytes())
    assert phase=="ring_payment" and Path(session["folder"])==run.resolve()
    assert (pid,start,boot)==(session["pid"],session["started"],session["session"])
    assert actor.startswith("OK BP_OblivionPlayerCharacter_C ") and re.fullmatch("[a-f0-9]{64}",receipt)
    assert verdict["E11"][0] is True and verdict["E11 debit"][0] is True
    files = sorted(run.glob("ring_fields_*.txt"))
    assert len(files)==11
    prices = (6100,3100,600,1525,775,150,150,775,1525,1525,1525)
    wallets = [9000]*3+[8301]*3+[7311]*3+[1525]*2
    gems = {1600:GEM,800:"Обычный камень душ",150:"Крохотный камень душ"}
    charges = (1600,800,150,1600,800,150,150,800,1600,1600,1600)
    rows = []
    for pos,(path,charge,price,wallet) in enumerate(zip(files,charges,prices,wallets,strict=True)):
        text=path.read_text("utf8")
        name=None
        if pos==10:
            name=text.partition("\n")[0].split("\t")[1]
            assert re.fullmatch(r"Kring[0-9a-f]{10}",name)
        page=dict(power=charge,fee=price,purse=wallet)
        rows.append(ring_view.snapshot(text,RING,gems[charge],page,name))
    roles=ring_view.ring75.calibrate([rows[:3],rows[3:6],rows[6:9]])
    for row in rows[9:]:
        ring_view.ring75.verify(roles,row)
    assert rows[-2]["view"]==rows[-1]["view"]
    print("Verified 11 bound RU caption readings including rename.", verdict["E11 debit"][1])


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--replay":
        replay(Path(sys.argv[2]))
    else:
        unittest.main(verbosity=2)
