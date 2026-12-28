"""E11 read-only role calibration, tied to one live menu. [NOT-TESTED] in game."""
import re

PROBE = r"""
local wc=StaticFindObject("/Script/UMG.Widget")
local uc=StaticFindObject("/Script/UMG.UserWidget")
if not valid(wc) or not valid(uc) or type(displayed)~="function" then return "HOLD viewport" end
local screen
for _,w in ipairs(FindAllOf("WBP_ModernMenu_EnchantmentMenu_C") or {}) do
    if valid(w) and displayed(w,wc,uc) and w:GetRenderOpacity()>0 then
        if screen then return "HOLD duplicate altar" end
        screen=w
    end
end
if not screen then return "HOLD missing altar" end
local root=screen:GetFName():ToString()
local g=FindFirstOf("VEnchantmentMenuViewModel")
local m=FindFirstOf("VSpellMakingEnchantingViewModel")
local box=screen.EnchantedItem_NameBox
if not valid(g) or not valid(m) or not valid(box) or not box:IsVisible() then return "HOLD no model or field" end
local function read()
    local name=box:GetTextValue():ToString()
    local gem=g.SoulGemInfo.Name:ToString()
    local fee=m:GetGoldCost()
    local wallet=g:GetPlayerGold()
    if name=="" or gem=="" or name:find("[%c]") or gem:find("[%c]") or m.GoldCost~=fee
       or g.PlayerGold~=wallet then return nil end
    return table.concat({root,name,gem,tostring(g.SoulGemInfo.Power),tostring(fee),tostring(wallet),
        g:GetFullName(),m:GetFullName()},"\t")
end
local before=read()
if not before then return "HOLD inconsistent view" end
local labels=actions.widgets(root)
if read()~=before or not displayed(screen,wc,uc) then return "HOLD changed view" end
return before.."\n"..labels
"""


def snapshot(raw, ring, gem, page):
    """Only numeric text in the confirmed root. Instance suffixes of descendants remain significant."""
    header, sep, body = raw.partition("\n")
    if not sep or header.startswith("HOLD"):
        raise ValueError(header)
    root, title, stone, power, price, purse, menu, model = header.split("\t")
    if not re.fullmatch(r"WBP_ModernMenu_EnchantmentMenu_C_\d+", root) or not menu or not model:
        raise ValueError("Unbound altar root")
    if (title, stone, int(power), int(price), int(purse)) != (ring, gem, page["power"], page["fee"], page["purse"]):
        raise ValueError("Another ring, gem, price or wallet")
    labels = {}
    for row in body.splitlines():
        path, sep, text = row.partition("\t")
        path = path.partition(" ")[-1] if " " in path else path
        if not sep or path.count(root+".") != 1:
            raise ValueError("Crossed visible tree")
        head, _, key = path.partition(root+".")
        if not key or (head and head[-1] not in "/.:") or key in labels:
            raise ValueError("Ambiguous amount path")
        labels[key] = text.strip()
    values = {}
    for path, text in labels.items():
        if re.fullmatch(r"(?:0|[1-9]\d*|[1-9]\d{0,2}([ ,\u00a0\u202f])\d{3}(?:\1\d{3})*)", text, re.ASCII):
            values[path] = int(re.sub(r"\D", "", text))
    if len(values)<2:
        raise ValueError("Need distinct visible fields")
    return dict(view=(root,menu,model), ring=title, gem=stone, power=int(power),
                fee=int(price), wallet=int(purse), values=values)


def calibrate(groups):
    """Identify by response to gem and wallet changes, never by position among visible numbers."""
    if len(groups)!=3 or [tuple(x["power"] for x in group) for group in groups]!=[
            (1600,800,150),(1600,800,150),(150,800,1600)]:
        raise ValueError("Missing gem transition or reverse order")
    for group in groups:
        if len({x["view"] for x in group})!=1 or len({x["wallet"] for x in group})!=1:
            raise ValueError("Screen, model or wallet changed mid-series")
    rows=[row for group in groups for row in group]
    if len({x["ring"] for x in rows})!=1 or len({x["wallet"] for x in rows})<2:
        raise ValueError("Need one selected ring and independent purse values")
    for power in (1600,800,150):
        if len({x["gem"] for x in rows if x["power"]==power})!=1:
            raise ValueError("Different gem in repeated recipe")
    def identify(role):
        possible=set.intersection(*({path for path,v in row["values"].items() if v==row[role]} for row in rows))
        if len(possible)!=1:
            raise ValueError("No unique stable "+role+" field")
        return possible.pop()
    pair=(identify("fee"),identify("wallet"))
    if pair[0]==pair[1]:
        raise ValueError("One widget cannot prove both fields")
    return pair


def verify(pair, row):
    price,wallet=pair
    if price==wallet or row["values"].get(price)!=row["fee"] or row["values"].get(wallet)!=row["wallet"]:
        raise ValueError("Expected price and purse missing at their calibrated paths")
