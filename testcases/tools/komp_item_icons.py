"""[TESTED: 2026-12-25, 1006 paths, testcases/reports/2026-12-25_komp050_icons.md] Inventory of KrinikOblivionIcons. See plans/komp050_icons.md.

python -B -X utf8 testcases/tools/komp_item_icons.py <trial> <game> <work> <pack source>
The work folder contains the stock Forms/items assets in forms and the potion
and light forms in extra, unpacked with retoc to-legacy. No game files are changed.
"""
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
import runpy
import sys

from komp_icon_list import Head, DATA, CONTENT, picture, last, side

TYPES = dict(zip("AMMO APPA ARMO BOOK CLOT INGR KEYM MISC SGST SLGM WEAP ALCH LIGH".split(),
                 "ammo apparatus armor book clothing ingredient key miscitem sigilstone soulgem weapons potion light".split()))


def inventory(pack, game, reader):
    """Keep the last record for each form in each language. Parse shared inputs just once."""
    cat = json.loads((pack / "catalog.json").read_bytes())
    all_items, cache = {}, {}
    for profile in cat["profiles"]:
        if profile["id"] != "full":
            continue
        files = {item["path"].casefold(): pack / item["source"] for k in profile["artifacts"] for item in [cat["artifacts"][k]]}
        order = files[(DATA + "Plugins.txt").casefold()].read_text("utf-8-sig").splitlines()
        items = {}
        for name in dict.fromkeys(["Oblivion.esm"] + [s.strip() for s in order if s.strip() and not s.startswith("#")]):
            path = files.get((DATA + name).casefold(), game / DATA / name)
            if (path, name) not in cache:
                chosen = {}
                for r in reader["walk"](path.read_bytes(), name):
                    tag = r.tag.decode("ascii", "replace")
                    if tag not in TYPES:
                        continue
                    v = {k: b for k, b, _ in reader["fields"](r.body)}
                    def word(k):
                        return v.get(k, b"").rstrip(b"\0").decode("cp1252", "replace")
                    flag = int.from_bytes(v.get(b"BMDT", b"")[:4], "little")
                    paths = tuple(dict.fromkeys(picture(word(k)) for k in (b"ICON", b"ICO2") if word(k)))
                    if r.flags & 32 or (tag in ("ARMO", "CLOT") and flag & 0x400000):
                        paths = ()
                    chosen[r.form] = (TYPES[tag], word(b"EDID"), paths, word(b"MODL"))
                cache[path, name] = chosen
            items.update(cache[path, name])
        all_items[profile["language"]] = items
    if not {"ru", "en"} <= all_items.keys():
        raise ValueError("Both Full languages required")
    return all_items


def mesh_reader(work):
    """Read shared assets once for stock and mapped item forms."""
    names = {(p.parent.name.lower(), p.stem.lower()): p for d in ("forms", "extra") for p in (work / d / CONTENT / "Forms").rglob("*.uasset")}
    if not names:
        raise ValueError("Unpack the item forms first")
    parents = {p.stem.lower(): p for p in (work / "kinds" / CONTENT / "Dev").rglob("*.uasset")}
    cache = {}

    def refs(file):
        if file not in cache:
            cache[file] = [s for s in Head(file).names if s.startswith("/Game/")]
        return cache[file]

    def meshes(kind, name):
        path = names.get((kind, name.lower()))
        if path is None:
            return []
        links = refs(path)
        # The worn view is in BP_BDP, the dropped mesh often lies folded or in a sack.
        # Some armour uses a clothing blueprint or vice versa. Follow the actual package.
        parent = [names.get((s.split("/")[-2].lower(), last(s).lower())) for s in links
                  if last(s).startswith(("BP_BDP", "BP_DEA_", "BP_DEM_") if kind in ("armor", "clothing") else "BP_")]
        direct = [s for s in links if last(s).startswith(("SK_", "SM_"))]
        inherited = [s for p in parent if p for s in refs(p) if last(s).startswith(("SK_", "SM_"))]
        if not inherited and kind == "clothing":
            # A hood may specify only its material. The shared parent holds the worn geometry.
            for child in filter(None, parent):
                for link in refs(child):
                    base = parents.get(last(link).lower())
                    if base and link.lower().startswith("/game/dev/clothing/"):
                        inherited.extend(s for s in refs(base) if last(s).startswith(("SK_", "SM_")))
        if not inherited and kind == "armor":
            # Arena colours inherit the armour mesh from Heavy Blue and override the materials.
            for p in filter(None, parent):
                for link in refs(p):
                    base = names.get((kind, last(link).lower()))
                    if base and base != p and last(link).startswith("BP_BDP"):
                        inherited.extend(s for s in refs(base) if last(s).startswith(("SK_", "SM_")))
        candidates = (inherited or direct) if kind in ("armor", "clothing", "weapons") else (direct or inherited)
        # Argonian Bloodwine is a bottle, not a race-specific suit.
        if kind in ("armor", "clothing"):
            candidates = [s for s in candidates if not re.search("argonian|khajiit|kjajiit|_orc$", last(s), re.I)]
        return [s for s in candidates if not re.search("scabbard|splatter|_gnd|_blood$|_vines$", last(s), re.I)]

    return meshes


def study(pack, game, work, source):
    step = source / "tools/pack050"
    reader = runpy.run_path(str(step / "plugin_file.py"))
    known = runpy.run_path(str(step / "oblivion_ui.py"))["ours"]()
    items = inventory(pack, game, reader)
    meshes = mesh_reader(work)
    catalog = defaultdict(list)
    for (owner, form), (kind, edid, paths, old) in sorted(set(items["ru"].items()) | set(items["en"].items())):
        if not paths:
            continue
        models = meshes(kind, edid)
        for i, key in enumerate(paths):
            desired = "hers" if i else "his"
            choices = [s for s in models if side(last(s)) == desired] or [s for s in models if not side(last(s))] or models
            if kind == "ammo":
                choices = [s for s in choices if ("quiver" in key) == ("quiver" in s.lower())]
            catalog[key].append(dict(owner=owner, form=f"{form:06X}", edid=edid, kind=kind, models=choices, legacy=old))
    result = {}
    for key, records in sorted(catalog.items()):
        ranked = Counter(s for r in records for s in r["models"])
        result[key] = dict(kind=records[0]["kind"], models=dict(ranked.most_common()), records=records,
                           own=key in known or key.startswith("menus/icons/clothes/ring/t_ring") and key.endswith("_.uasset"))
    (work / "catalog.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), "utf8")
    print("Forms by language", {l: len(v) for l, v in items.items()}, "paths", len(result))
    for kind in sorted(set(TYPES.values())):
        rows = [v for v in result.values() if v["kind"] == kind]
        print(kind, len(rows), Counter("ready" if v["own"] else ("single" if len(v["models"]) == 1 else "shared" if v["models"] else "missing") for v in rows))


if __name__ == "__main__":
    study(*map(Path, sys.argv[1:]))
