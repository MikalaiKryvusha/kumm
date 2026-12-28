"""Read the selected item independently of the rename editor.

[TESTED: 2026-12-28 · installed d10, testcases/reports/2026-12-28_coord33.md]
"""
import re
import ring75


# The previous calibration is pinned in the portable replay. Preserve its duplicate
# root, viewport and model consistency checks. Empty is legal only before naming.
_old = 'if name=="" or gem==""'
if ring75.PROBE.count(_old) != 1:
    raise RuntimeError("Review the original altar observer")
PROBE = ring75.PROBE.replace(_old, 'if gem==""')

_TREE = r"WidgetTree_\d+\."
_FIELDS = {
    role: re.compile(_TREE + path + _TREE + "text_block")
    for role, path in {
        "item": r"ItemToEnchant_Text\.",
        "gem": r"SoulGem_Text\.",
        "price": r"Enchantment_Stats\." + _TREE + r"GoldCost_Value\.",
        "wallet": r"PlayerGold_Value\.",
    }.items()
}


def snapshot(raw, ring, gem, page, name=None):
    """Verify one named path per role under the same root, even for equal numbers."""
    header, _, labels = raw.partition("\n")
    if header.startswith("HOLD"):
        raise ValueError(header)
    root, editor, *_ = header.split("\t")
    unexpected = editor not in ("", ring) if name is None else not name or editor != name
    if not ring or not gem or unexpected:
        raise ValueError("Unexpected editor value")
    # actions.widgets includes the screen itself, with no text. Its children
    # must all belong to that same instance, including non-numeric captions.
    prefix = "WBP_ModernMenu_EnchantmentMenu_C "
    screens = [row for row in labels.splitlines() if row.startswith(prefix)]
    if len(screens) != 1 or not screens[0].endswith("." + root + "\t"):
        raise ValueError("Unexpected screen identity")
    parent = screens[0][len(prefix):-1]
    children = [row for row in labels.splitlines() if row != screens[0]]
    for row in children:
        path = row.partition("\t")[0].partition(" ")[2]
        if not path.startswith(parent + "."):
            raise ValueError("Label belongs to another window")
    result = ring75.snapshot(header + "\n" + "\n".join(children), editor, gem, page)
    fields = {}
    for line in children:
        path, _, text = line.partition("\t")
        key = path.partition(root + ".")[2]
        for role, pattern in _FIELDS.items():
            if pattern.fullmatch(key):
                if role in fields:
                    raise ValueError("Duplicate " + role)
                fields[role] = (key, text.strip())
    if fields.keys() != _FIELDS.keys():
        raise ValueError("Missing selected item, gem or amount labels")
    if fields["item"][1] != ring or fields["gem"][1] != gem:
        raise ValueError("Selected labels changed")
    amounts = {role: result["values"].get(fields[role][0]) for role in ("price", "wallet")}
    if amounts != dict(price=page["fee"], wallet=page["purse"]):
        raise ValueError("Price or purse differs from its caption")
    return dict(result, ring=ring, editor=editor, values=amounts, paths=fields)
