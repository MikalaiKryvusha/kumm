"""Mutate E11 price roles and selection on a synthetic altar. [NOT-TESTED] in game."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from types import SimpleNamespace
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from test_altars75 import Stand,a
import ring75 as r

LUA=r"""
local function text(x)return {ToString=function()return x end} end
local screen={GetFName=function()return text("WBP_ModernMenu_EnchantmentMenu_C_11")end,
              GetRenderOpacity=function()return 1 end,
              EnchantedItem_NameBox={IsVisible=function()return true end,GetTextValue=function()return text("Gold ring")end}}
local menu={PlayerGold=9000,GetPlayerGold=function(o)return o.PlayerGold end,GetFullName=function()return "menu"end,
            SoulGemInfo={Name=text("Gem"),Power=1600}}
local model={GoldCost=1525,GetGoldCost=function(o)return o.GoldCost end,GetFullName=function()return "model"end}
local many,drift,hidden=false,false,false
function FindAllOf(n)return many and {screen,screen} or {screen} end
function FindFirstOf(n)return n=="VEnchantmentMenuViewModel" and menu or model end
function StaticFindObject(n)return {} end
function valid(o)return o~=nil end
function displayed(o)return not hidden end
local actions={}
function actions.widgets(root)
 if drift then model.GoldCost=775 end
 return root..".Price\t1,525\n"..root..".Wallet\t9 000"
end
local function read()
"""
POST=r"""
end
print(read())
many=true;assert(read():match("^HOLD"))
many=false;hidden=true;assert(read():match("^HOLD"))
hidden=false;drift=true;assert(read():match("^HOLD"))
"""

class Switch(Stand):
    def ring_reading(self,page,title=None):
        root="WBP_ModernMenu_EnchantmentMenu_C_"+str(self.wallet)
        name=title or "Gold ring"
        price,wallet=page["fee"],page["purse"]
        gem="Gem"+str(self.charge)
        fee=price
        money=wallet
        if self.fault=="wrong ring" and title is None and self.charge==800:name="Other ring"
        if self.fault=="wrong gem label" and self.charge==800:gem="Gem1600"
        if self.fault=="crossed view" and self.charge==800:root+="9"
        if self.fault=="stale gem fee" and self.charge==800:fee=1525
        if self.fault=="other wallet" and self.wallet==8301:money=9000
        if self.fault=="after rename" and title:fee=775
        if self.fault=="new screen" and title:root+="2"
        label=f"{root}\t{name}\t{gem}\t{self.charge}\t{price}\t{wallet}\tmenu\tmodel\n"
        raw=label+f"{root}.Price\t{fee}\n{root}.Wallet\t{money}"
        if fee!=price:raw+=f"\n{root}.Old.Price\t{price}"
        if money!=wallet:raw+=f"\n{root}.Item.Weight\t{wallet}"
        if self.fault=="double price":raw+=f"\n{root}.Other\t{price}"
        if self.fault=="swapped" and self.wallet==7311:
            raw=label+f"{root}.Price\t{money}\n{root}.Wallet\t{fee}"
        return r.snapshot(raw,title or "Gold ring","Gem"+str(self.charge),page)

class Roles(unittest.TestCase):
    def test_exact_probe(self):
        raw=subprocess.check_output(["lua","-"],input=(LUA+r.PROBE+POST).encode()).decode().strip()
        row=r.snapshot(raw,"Gold ring","Gem",dict(power=1600,fee=1525,purse=9000))
        self.assertEqual(row["values"],dict(Price=1525,Wallet=9000))
        for bad in (raw.replace("1,525","15.25"),raw.replace("11.Price","12.Price"),
                    raw.replace("11.Price","11.Wallet"),raw.replace("11.Price","11.Price\t1525\nX.Price")):
            with self.assertRaises(ValueError):r.snapshot(bad,"Gold ring","Gem",dict(power=1600,fee=1525,purse=9000))
    def test_swaps(self):
        for fault in ("wrong ring","wrong gem label","crossed view","stale gem fee","other wallet",
                      "after rename","new screen","double price","swapped",""):
            s=Switch(fault)
            with self.subTest(fault=fault),patch.object(a.time,"sleep"),patch.dict(sys.modules,komp_live=SimpleNamespace(scene=s)):
                if fault:
                    with self.assertRaises(ValueError):s.e11()
                    self.assertEqual(s.spent,[])
                else:
                    s.e11()
                    self.assertEqual(s.spent,[1525])
    def test_nonbinding_numbers(self):
        page=dict(fee=1525,purse=9000)
        for text in ("Price\t999\nOther\t1525\nWallet\t9000","Wallet\t1525\nPrice\t9000"):
            unrelated=a.visible75(text,page)
            with self.assertRaises(ValueError):r.verify(("Price","Wallet"),dict(fee=1525,wallet=9000,values=unrelated))
    def test_same_price_exact_funds(self):
        for wrong in ("Wallet","Price"):
            data=dict(fee=1525,wallet=1525,values=dict(Price=1525,Wallet=1525,Old=1525))
            r.verify(("Price","Wallet"),data)
            data["values"][wrong]=775
            with self.assertRaises(ValueError):r.verify(("Price","Wallet"),data)

if __name__=="__main__":unittest.main(verbosity=2)
