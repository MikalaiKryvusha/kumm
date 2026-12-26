"""Audit review captions against the recorded models for every offered view on page five.
Rebuild the local, catalogue-specific caption overlay. Never write decisions or replace the live HTML.
"""
from pathlib import Path
import collections
import json
import re
import runpy
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / ".work"
REDO = WORK / "redo050"
sys.path.insert(0, str(REDO))
import put7  # noqa: E402


def load(path):
    return json.loads(path.read_bytes())


def captures(materials=None):
    recipes = collections.defaultdict(dict)
    for home in (WORK / "ki050", REDO, WORK / "icons047", WORK / "cx050"):
        for path in home.glob("*.json"):
            if path.stat().st_size > 10_000_000:
                continue
            rows = load(path)
            if not isinstance(rows, list):
                continue
            for row in rows:
                if not isinstance(row, dict) or not {"label", "parts", "pictures"} <= row.keys():
                    continue
                for key in row["pictures"]:
                    tag = row["label"]
                    if materials is not None and len(row["parts"]) == 1:
                        mesh, overrides, *_ = row["parts"][0]
                        slot = key, tag, mesh.lower()
                        refs = tuple(sorted(x for x in overrides if x))
                        if materials.setdefault(slot, refs) != refs:
                            materials[slot] = None
                    parts = frozenset(x[0].lower() for x in row["parts"])
                    if recipes[key].setdefault(tag, parts) != parts:
                        recipes[key][tag] = None
    return recipes


def caption(card, options, recipes, records, names):
    """Only call a model by name if every view agrees. Keep unresolved shared uses explicit."""
    matches = set(card["names"])
    for tag in options:
        models = recipes.get(tag)
        if not models:
            return None
        matches &= {names.get(r["edid"].casefold()) for r in records
                    if models.intersection(m.lower() for m in r["models"])}
    if card["title"] in matches:
        return card["title"]
    return next(iter(matches)) if len(matches) == 1 else None


def audit(pack):
    table = runpy.run_path(str(WORK / "ft_047/tools/pack043/table.py"))
    with tempfile.TemporaryDirectory(dir=WORK / "tmp") as tmp:
        texts = table["tables"](load(pack / "catalog.json"), pack, tmp)
    names = {k[7:].casefold(): v.strip() for k, v in texts["ru"].items() if k.startswith("LOC_FN_")}
    index = load(WORK / "ki050/catalog.json")
    recipes = captures()
    base = put7.Tree(WORK / "ft_047", put7.BASE)
    page = (ROOT / "reports/KrinikOblivionIcons_5.html").read_text("utf8")
    catalog = re.search("const catalog='([a-f0-9]{64})'", page)[1]
    cards = json.loads(page.split('<script id="data" type="application/json">')[1].split('</script>')[0])
    picks = load(REDO / "picks_left.json")
    tags = put7.labels(REDO, put7.Snapshot().load)
    result = {}
    for card in cards:
        key = card["key"]
        if len(card["names"]) < 2:
            continue
        row = picks[key[12:-7]]
        assert row["n"] == card["n"]
        assert [x[2] for x in row["picks"]] == [x["k"] for x in card["picks"]]
        def tag(kind):
            if kind == "old":
                return base.index.get(key)
            return kind[1:] if kind.startswith("=") else tags[kind].get(key)
        labels = [tag(x[3]) for x in row["picks"]]
        title = caption(card, labels, recipes[key], index[key]["records"], names)
        if card["n"] == 8:
            title = card["title"]
        result[key] = {"sha": card["sha"], "title": title}
        if title != card["title"]:
            print(card["n"], card["title"], "=>", title)
    print("Shared names", len(result), "of", len(cards))
    return catalog, result


if __name__ == "__main__":
    catalog, rows = audit(Path(sys.argv[1]).resolve())
    target = WORK / "icon_review" / (catalog + ".captions.json")
    tmp = target.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=1), "utf8")
    tmp.replace(target)
