"""Build the offline KrinikOblivionIcons acceptance page from a Full trial.
[TESTED: 2026-12-25, Chrome, testcases/reports/2026-12-25_komp050_icon_review.md] See testcases/TC_komp050_icon_review.md. No installed files are changed.
python -B -X utf8 tools/icon_review.py [--trial .work/trial047/t9] [--extract]
"""
import argparse
import base64
import collections
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work/icon_review"
TOOLS = ROOT / ".work/ft_047/tools"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
PAGE = ROOT / "reports/komp050_icon_review.html"
SOURCE = TOOLS / "pack050"
INDEX = ROOT / ".work/ki050/catalog.json"
EXTRA = {"armor/imperialpalace/m/t_curiass": "Кираса императорского дворца",
         "armor/imperialwatch/m/t_boots": "Сапоги имперской стражи",
         "armor/imperialwatch/m/t_cuirass": "Кираса имперской стражи",
         "armor/imperialwatch/m/t_greaves": "Поножи имперской стражи",
         "armor/imperialwatch/m/t_gauntlets": "Перчатки имперской стражи"}


def group(key, kind):
    if "/ring/" in key or "ring" in key.rsplit("/", 1)[-1] and key.startswith("clothes/"):
        return "rings"
    if "/amulet/" in key or "amulet" in key and key.startswith(("clothes/", "armor/")):
        return "jewels"
    if "shield" in key:
        return "shields"
    if key.startswith("armor/"):
        return "armor"
    if key.startswith("clothes/"):
        return "clothes"
    if key.startswith("weapons/") or kind in ("weapons", "ammo"):
        return "bows" if re.search("arrow|quiver|bow|ruinsedge", key) or kind == "ammo" else "weapons"
    if "/gems/" in key or "soulgem" in key or "sigilstone" in key:
        return "gems"
    if "/potions/" in key or kind in ("apparatus", "potion"):
        return "alchemy"
    if kind == "ingredient":
        return "ingredients"
    if kind == "book" and "welkynd" not in key:
        return "books"
    if kind == "key" or "/key/" in key:
        return "keys"
    return "misc"


def read_sources(trial, cat):
    """Reuse the pack's translation reader and texture codec. Verify each container before unpacking."""
    texture = runpy.run_path(str(SOURCE / "oblivion_ui.py"))
    tables = runpy.run_path(str(TOOLS / "pack043/table.py"))
    with tempfile.TemporaryDirectory(dir=WORK) as tmp:
        tmp = Path(tmp)
        local = tables["tables"](cat, trial, tmp / "strings")
        names = {k[7:].casefold(): v for k, v in local["ru"].items() if k.startswith("LOC_FN_")}
        items = []
        for mod in ("KrinikOblivionIcons", "KrinikOblivionRings"):
            folder = tmp / mod
            folder.mkdir()
            for ext in (".pak", ".ucas", ".utoc"):
                name = mod + "_P" + ext
                record, = (v for v in cat["artifacts"].values() if v["path"].endswith("/" + name))
                data = (trial / record["source"]).read_bytes()
                if hashlib.sha256(data).hexdigest() != record["sha256"]:
                    raise ValueError(f"Bad digest for {name}")
                (folder / name).write_bytes(data)
            for ext in (".utoc", ".ucas"):
                shutil.copyfile(GAME / texture["PAKS"] / ("global" + ext), folder / ("global" + ext))
            target = tmp / (mod + "_out")
            texture["retoc"]("to-legacy", "--no-shaders", "--no-script-objects", "--no-parallel", folder, target)
            for key, file in sorted(texture["assets"](target).items()):
                _, width, height, payload = texture["levels"](file)[0]
                picture = texture["image"](width, height, payload)
                if picture.getchannel("A").getextrema() != (0, 255):
                    raise ValueError(f"Invalid mask for {key}")
                stream = io.BytesIO()
                picture.save(stream, format="WEBP", lossless=True, method=2)
                items.append(dict(key=key, sha=hashlib.sha256(payload).hexdigest(), size=width,
                                  image=base64.b64encode(stream.getvalue()).decode()))
    return names, items


def prepare(trial):
    cat = json.loads((trial / "catalog.json").read_bytes())
    index = json.loads(INDEX.read_text("utf8"))
    ring = runpy.run_path(str(SOURCE / "ring_pictures.py"))
    signed = set(json.loads((SOURCE / "item_icons.json").read_bytes()))
    signed.update(ring["FOLDER"] + "t_" + ring["name"](k).lower() + ".uasset" for k in ring["PICTURES"])
    names, items = read_sources(trial, cat)
    actual = {v["key"] for v in items}
    if signed != actual or len(actual) != len(items) or actual - index.keys() != {"menus/icons/" + k + ".uasset" for k in EXTRA} or index.keys() - actual:
        raise ValueError(f"Unexpected inventory. Check {sorted(signed ^ actual)[:8]}")
    for item in items:
        key = item["key"]
        short = key.removeprefix("menus/icons/").removesuffix(".uasset")
        info = index.get(key, {})
        records = info.get("records", [])
        kind = group(short, info.get("kind"))
        # Select a familiar, unenchanted base item for the caption. Other uses stay searchable.
        def score(row):
            name = row["edid"].casefold()
            return (name.startswith(("test", "aaa", "dummy", "ll", "ench", "unenchanted", "replica", "seench", "bound")),
                    row["owner"] != "oblivion.esm", not name.startswith(("weap", "jewelry")),
                    len(name), name)
        variants = list(dict.fromkeys(names[r["edid"].casefold()].strip() for r in sorted(records, key=score)
                                      if names.get(r["edid"].casefold(), "").strip()))
        title = EXTRA.get(short) or variants[0]
        if short == "clutter/t_icongold":
            title = "Золотая монета"
        part = "Женский вариант" if "/f/" in short else "Мужской вариант" if "/m/" in short else ""
        if short.endswith(("heavy", "light")):
            part = "Тяжёлые доспехи" if short.endswith("heavy") else "Лёгкие доспехи"
        if not records:
            part = "Запасной значок"
        item.update(title=title, group=kind, part=part, names=variants, refs=[r["edid"] for r in records])
    # Show the owner-selected examples first, each exactly once in the full index.
    lead = ("armor/daedric/m/t_cuirass", "clothes/ring/t_ringgoldemerald____", "weapons/t_akatoshbow",
            "clothes/upperclass/05/f/t_shirt", "clutter/gems/t_iconrubyflawless", "clutter/t_icondaclavicusdogstatue",
            "armor/grummite/t_grummiteshield", "clutter/t_icongold", "clutter/t_se09head2", "weapons/t_daedricbattleaxe",
            "clutter/t_iconelvenbust", "clutter/t_iconapple")
    rank = {"menus/icons/" + k + ".uasset": n for n, k in enumerate(lead)}
    items.sort(key=lambda i: (rank.get(i["key"], len(lead)), i["key"]))
    for n, item in enumerate(items, 1):
        item["n"] = n
    print(len(items), "paths,", len({v["sha"] for v in items}), "distinct textures", collections.Counter(v["group"] for v in items))
    return items


def dump(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=Path, default=ROOT / ".work/trial047/t9")
    parser.add_argument("--extract", action="store_true", help="Prepare the local gallery cache only")
    parser.add_argument("--reuse", action="store_true", help="Reuse a previous extraction of this catalogue")
    args = parser.parse_args()
    WORK.mkdir(exist_ok=True, parents=True)
    identity = hashlib.sha256((args.trial / "catalog.json").read_bytes()).hexdigest()
    cache = WORK / (identity + ".json")
    if args.reuse:
        items = json.loads(cache.read_bytes())
    else:
        items = prepare(args.trial)
        cache.write_text(dump(items), "utf8")
        (WORK / "captions.json").write_text(dump([{k: v for k, v in i.items() if k != "image"} for i in items]), "utf8")
    if args.extract:
        return
    template = Path(__file__).with_suffix(".html").read_text("utf8")
    doc = template.replace("__CATALOG__", identity).replace("__ITEMS__", dump(items))
    tmp = PAGE.with_suffix(".tmp")
    tmp.write_text(doc, encoding="utf8", newline="\n")
    tmp.replace(PAGE)
    print(PAGE, len(items), PAGE.stat().st_size, identity[:12])


if __name__ == "__main__":
    main()
