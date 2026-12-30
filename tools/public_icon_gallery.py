"""Export browser-only inventory pages from a reviewed snapshot and a matching Full release.

Keep the reviewed numbering and other pictures. Bug 314 requires the
actual cooked text-specific pictures, not the voice or UI translation.
No game access, owner decisions, network or installation.
[TESTED: 2026-12-30 · both versions and languages, testcases/reports/2026-12-30_coord46.md]
"""
import argparse
import base64
import copy
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

from icon_review import SOURCE, WORK, dump

# The private report predates 29 approved changes. Bind all metadata and
# embedded WebP bytes to the reviewed export before opening any output.
PAGE = WORK / "current.html"
SNAPSHOT = "095fa2a64f5973d67ae19255641e46afdc280699d2996e6ccaba80ef8dac540b"

EN = {
    'Значки инвентаря': 'Inventory icons', 'Просмотрено': 'Reviewed',
    'Скачать файл с решениями и комментариями': 'Download your choices and comments',
    'Загружаю значки…': 'Loading icons…', 'Разделы инвентаря': 'Inventory categories',
    'Нажмите на рисунок, чтобы рассмотреть его крупнее. Повторное нажатие на выбранную кнопку снимает отметку.':
    'Select an icon to enlarge it. Select the same choice again to clear it.',
    'Найти предмет или номер': 'Search items or numbers', 'Поиск по названию или номеру': 'Search by name or number',
    'Раздел инвентаря': 'Inventory category', 'Размер рисунка': 'Icon size',
    'Число значков на странице': 'Icons per page', 'По 48': '48 per page', 'По 96': '96 per page', 'Все сразу': 'Show all',
    'В этой выборке нет значков': 'No matching icons', 'Попробуйте другое название или снимите фильтры.':
    'Try another name or clear the filters.', 'Показать все значки': 'Show all icons', 'Крупный план': 'Full view',
    'Все значки': 'All icons', 'Оружие': 'Weapons', 'Луки и стрелы': 'Bows and arrows', 'Доспехи': 'Armor',
    'Щиты': 'Shields', 'Одежда': 'Clothing', 'Кольца': 'Rings', 'Амулеты': 'Amulets', 'Камни': 'Gems',
    'Ингредиенты': 'Ingredients', 'Алхимия': 'Alchemy', 'Книги и свитки': 'Books and scrolls', 'Ключи': 'Keys',
    'Разное': 'Miscellaneous', 'Без решения': 'Undecided', 'Принято': 'Accept', 'Заменить': 'Replace',
    'С комментарием': 'With comments', "'Все'": "'All'", 'Сохранено в браузере': 'Saved in this browser',
    'Скачайте решения': 'Download your choices', 'Скачать решения': 'Download choices', 'Отменить': 'Undo',
    'Сведения о значке': 'Icon details', 'Рисунок есть в архиве, но в перечне вещей он не встретился.':
    'This icon is in the archive but no item in the current inventory list uses it.',
    'Увеличить': 'Enlarge', 'Комментарий': 'Comment', 'предыдущий': 'previous',
    'Предыдущая страница': 'Previous page', 'Следующая страница': 'Next page',
    'Страница': 'Page', 'Отметка снята': 'Choice cleared', 'Предыдущий': 'Previous',
    'Следующий': 'Next', 'Закрыть': 'Close', 'Ширина значка': 'Icon width', ' пикселей': ' pixels',
    'Отметки и комментарии остаются в вашем браузере. Вы можете скачать их в виде файла.':
    'Your choices and comments stay in this browser. Download a copy to keep them.',
    'Хранилище браузера недоступно. Скачайте решения перед закрытием.':
    'Browser storage is unavailable. Download your choices before closing.',
    ' из ': ' of ', 'ru-RU': 'en-US', 'lang="ru"': 'lang="en"',
    "all:'All',todo:'Undecided',yes:'Accept',no:'Replace'": "all:'All',todo:'Undecided',yes:'Accepted',no:'Replace'",
    'Женский вариант':'Female variant', 'Мужской вариант':'Male variant', 'Запасной значок':'Spare icon',
    'Тяжёлые доспехи':'Heavy armor','Лёгкие доспехи':'Light armor',
}
SPARE = {"t_curiass": "Imperial Palace Cuirass", "t_boots": "Imperial Watch Boots",
         "t_cuirass": "Imperial Watch Cuirass", "t_gauntlets": "Imperial Watch Gauntlets",
         "t_greaves": "Imperial Watch Greaves"}


# Only these verified releases have reviewed item routes. A new one
# needs its own route check before it can advertise different artwork.
RELEASES = {
    "0.5.0": ("trial047/f17", "b27f6a4bcaabb3b549e92d6960a0ecccfa873ba3272de68b451e9b4aefe04238"),
    "0.6.0": ("komp051/d19", "c233b69b7ffeaddb37c66d0dfadd29448fde06adb5175a0b8a89eae331ef1288"),
}
CLUTTER = "menus/icons/clutter/"
TEXT = {CLUTTER + "t_icon" + name + ".uasset" for name in ("flour", "beer", "broadsheet")}
BOTTLES = {
    "DrinkAle": "menus/icons/clothes/ring/t_ki096906ceb2e3c37e_.uasset",
    "DrinkMead": "menus/icons/clothes/ring/t_ki7792eef9aa6a6e89_.uasset",
}
COMMON = "KrinikOblivionIcons_P"
ENGLISH = "KrinikOblivionIcons_English_P"
ITEM_ART = "KrinikOblivionItemArt_P"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def identity(items):
    return sha(dump([(i["key"], i["sha"]) for i in items]).encode())


def static_template(language):
    # This is the static gh-pages template. Never strip parts of a
    # private review page at runtime: its save and fetch paths change.
    template = Path(__file__).with_suffix(".html").read_text("utf8")
    require(template.count("__CATALOG__") == template.count("__ITEMS__") == 1
            and "online=false" in template, "unexpected static template")
    if any(key in template for key in ("fetch(", "127.0.0.1", "/decision", "XMLHttpRequest",
                                       "WebSocket", "pending.set(", "flush(")):
        raise ValueError("Public build still includes a network save path")
    if language == "en":
        for old, new in sorted(EN.items(), key=lambda entry: -len(entry[0])):
            template = template.replace(old, new)
        template = template.replace("all:'All',todo:'Undecided',yes:'Accept',no:'Replace'",
                                    "all:'All',todo:'Undecided',yes:'Accepted',no:'Replace'")
        template = template.replace('href="index.html" lang="en">RU', 'href="index.html" lang="ru">RU')
        require(not re.search("[а-яА-Я]", template.replace("replace(/ё/g,'е')", "")), "Check English template")
    return template


def sources(catalog):
    """Match both voices, and refuse a missing overlay instead of falling back to Russian."""
    matrix = {}
    for p in catalog["profiles"] + catalog["voiceVariants"]:
        ident = p["id"], p["language"], p["voice"]
        require(ident not in matrix, "duplicate profile")
        files = [catalog["artifacts"][k] for k in p["artifacts"]]
        paths = {f["path"].casefold(): f for f in files}
        require(len(files) == len(paths), "duplicate destination")
        archives = {}
        for stem in (COMMON, ENGLISH, ITEM_ART):
            prefix = "OblivionRemastered/Content/Paks/~mods/" + stem
            parts = {ext: paths.get((prefix + ext).casefold()) for ext in (".pak", ".utoc", ".ucas")}
            wanted = p["id"] == "full" and (stem != ENGLISH or p["language"] == "en")
            require(all(bool(f) == wanted for f in parts.values()), "wrong archive for " + str(ident))
            if wanted:
                archives[stem] = parts
        matrix[ident] = archives
    require(set(matrix) == {(e, lang, v) for e in ("full", "fixed") for lang in ("ru", "en")
                            for v in ("original", "SynthVoiceRu")}, "wrong profile set")
    result = {}
    for lang in ("ru", "en"):
        result[lang] = matrix["full", lang, "original"]
        require(result[lang] == matrix["full", lang, "SynthVoiceRu"], "voice changes text art")
    require(result["ru"][COMMON] == result["en"][COMMON], "different shared base")
    return result


def read_textures(pack, codec, parts, wanted):
    """Read only the requested export chunks, exactly as the ItemArt checker does."""
    with tempfile.TemporaryDirectory() as work:
        toc = Path(work) / "pictures.utoc"
        for end in (".utoc", ".ucas"):
            f = parts[end]
            require(re.fullmatch("[0-9a-f]{64}", f["sha256"]) and
                    f["source"] == "payload/" + f["sha256"], "invalid object path")
            raw = (pack / f["source"]).read_bytes()
            require(len(raw) == f["size"] and sha(raw) == f["sha256"], "wrong object bytes")
            toc.with_suffix(end).write_bytes(raw)
        root = "../../../" + codec["ICONS"].lower()
        result = {}
        for line in codec["retoc"]("list", "--all", "--hash", "--path", toc).splitlines():
            if " ExportBundleData " not in line:
                continue
            _, chunk, _, _, path = line.split(None, 4)
            key = path.lower().removeprefix(root)
            if key not in wanted:
                continue
            require(key not in result, "duplicate artwork " + key)
            data = subprocess.check_output([codec["RETOC"], "get", toc, chunk], cwd=work)
            _, width, height, payload = codec["mips"](data)[0]
            require(width == height == 256 and len(payload) == 65536, "unexpected art size")
            image = codec["image"](width, height, payload)
            require(image.getchannel("A").getextrema() == (0, 255), "wrong alpha")
            stream = io.BytesIO()
            image.save(stream, format="WEBP", lossless=True, method=2)
            result[key] = sha(payload), stream.getvalue()
        require(result.keys() == wanted, "missing texture " + str(wanted - result.keys()))
        return result


def localized(pack, version):
    require(version in RELEASES, "unsupported gallery release")
    raw = (pack / "catalog.json").read_bytes()
    require(sha(raw) == RELEASES[version][1], "unapproved release inventory")
    catalog = json.loads(raw)
    require(catalog["release"] == version, "different pack version")
    matrix = sources(catalog)
    codec = runpy.run_path(str(SOURCE / "oblivion_ui.py"))
    art = {}
    for lang, stem in (("ru", COMMON), ("en", ENGLISH)):
        art[lang] = read_textures(pack, codec, matrix[lang][stem], TEXT)
        if version == "0.6.0":
            art[lang].update(read_textures(pack, codec, matrix[lang][ITEM_ART], set(BOTTLES.values())))
    require(all(art["en"][k][0] != art["ru"][k][0] for k in art["ru"]), "identical localized pictures")
    return art


def english(items, eng, rus):
    for item in items:
        keys = [ref.casefold() for ref in item["refs"] if eng.get(ref.casefold())]
        keys.sort(key=lambda k: rus.get(k, "").strip() != item["title"])
        item["names"] = list(dict.fromkeys(eng[k].strip() for k in keys))
        item["title"] = item["names"][0] if keys else SPARE[Path(item["key"]).stem]
        if item["key"].endswith("/t_icongold.uasset"):
            item["title"] = "Gold Coin"
        if item["part"]:
            item["part"] = EN[item["part"]]


def bottles(items, labels):
    # Move only the standard drinks, leaving the similarly named
    # SE39DrinkMead and other aliases with the original beer path.
    beer, = [i for i in items if i["key"] == CLUTTER + "t_iconbeer.uasset"]
    require(all(beer["refs"].count(key) == 1 for key in BOTTLES), "unexpected beer references")
    beer["refs"] = [ref for ref in beer["refs"] if ref not in BOTTLES]
    beer["title"] = labels["drinkbeer"].strip()
    retained = {labels[ref.casefold()].strip() for ref in beer["refs"]}
    beer["names"] = [beer["title"]] + [s for s in beer["names"] if s in retained and s != beer["title"]]
    require(set(beer["names"]) == retained, "lost a remaining bottle")
    for ref, key in BOTTLES.items():
        name = labels[ref.casefold()].strip()
        require(name and not any(i["key"] == key for i in items), "unexpected new drink card")
        items.append(dict(key=key, sha="", size=256, image="", title=name, group="alchemy",
                          part="", names=[name], refs=[ref], n=len(items)+1))


def render(items, lang, version, art, labels):
    template = static_template(lang)
    previous = [identity(items)]
    by_key = {i["key"]: i for i in items}
    require(len(by_key) == len(items) and TEXT <= by_key.keys(), "missing or repeated base card")

    def assign(item):
        key = item["key"]
        require(key in art, "missing texture " + key)
        digest, raw = art[key]
        item["sha"] = digest
        item["image"] = "img/" + sha(raw) + ".webp"

    for key in TEXT:
        assign(by_key[key])
    if version == "0.6.0":
        previous.append(identity(items))
        bottles(items, labels)
        for item in items[-2:]:
            assign(item)
        template = template.replace("Krinik Oblivion 0.5.0", "Krinik Oblivion 0.6.0")
        template = template.replace("Krinik Oblivion · 0.5.0", "Krinik Oblivion · 0.6.0")
        # Prefer the exact drink name over a partial quest-name match.
        index = " const last=Math.max(1,Math.ceil(matched.length/per));"
        require(template.count(index) == 1, "unexpected search layout")
        template = template.replace(index,
            " if(q){const direct=i=>norm(i.title)===q||i.refs.some(ref=>norm(ref)===q);"
            "matched=matched.filter(direct).concat(matched.filter(i=>!direct(i)))}\n" + index)
    # Fall back to the older page's browser choices. The template checks
    # each picture digest before displaying a recovered choice.
    token = "localStorage.getItem(ns+key)"
    for old in previous:
        template = template.replace(token, token + "??localStorage.getItem('krinik-icons/v1/" + old + "/'+key)", 1)
    search = "for(const i of items)i.search=norm([i.title,i.part,...i.names,...i.refs,i.key].join(' '));"
    require(template.count(search) == 1, "missing gallery search")
    alias = "newspaper" if lang == "en" else "газета"
    template = template.replace(search, search + "\nbyKey.get('" + CLUTTER +
                                "t_iconbroadsheet.uasset').search+=' " + alias + "';")
    return template.replace("__CATALOG__", identity(items)).replace("__ITEMS__", dump(items))


def build(dest, page=PAGE, *, version="0.5.0", pack=None):
    if version not in RELEASES:
        raise ValueError("unsupported gallery release")
    pack = pack or WORK.parent / RELEASES[version][0]
    art = localized(pack, version)
    snapshot = page.read_bytes()
    require(sha(snapshot) == SNAPSHOT, "unreviewed gallery snapshot")
    text = snapshot.decode("utf8")
    data = json.loads(text.split('<script id="data" type="application/json">')[1].split('</script>')[0])
    eng = json.loads((WORK/"en.json").read_text("utf8"))
    rus = json.loads((WORK/"ru.json").read_text("utf8"))
    files = {}
    for item in data:
        require(set(item) == {"key","sha","size","title","group","part","names","refs","image","n"},
                "unexpected metadata")
        payload = base64.b64decode(item["image"], validate=True)
        require(payload[8:12] == b"WEBP", "unexpected asset")
        item["image"] = "img/" + sha(payload) + ".webp"
        if item["key"] not in TEXT:
            files[item["image"]] = payload
    # Validate both pages before writing either one.
    pages = {}
    for lang, name, labels in (("ru", "index.html", rus), ("en", "en.html", eng)):
        rows = copy.deepcopy(data)
        if lang == "en":
            english(rows, eng, rus)
        pages[name] = render(rows, lang, version, art[lang], labels)
        for _,raw in art[lang].values():
            files["img/" + sha(raw) + ".webp"] = raw
    folder = dest/"icons"
    (folder/"img").mkdir(exist_ok=True, parents=True)
    for name,payload in files.items():
        file = folder/name
        if not file.exists() or file.read_bytes()!=payload:
            file.write_bytes(payload)
    for name,body in pages.items():
        (folder/name).write_text(body,"utf8",newline="\n")
    (dest/'.nojekyll').write_text('','utf8')
    (dest/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=icons/"><title>Krinik Oblivion</title><a href="icons/">Krinik Oblivion · Inventory icons</a></html>','utf8')

    print(version, len(rows), "records per language,", len(files), "pictures")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dest", type=Path)
    cli.add_argument("page", type=Path, nargs="?", default=PAGE)
    cli.add_argument("--version", choices=RELEASES, default="0.5.0")
    cli.add_argument("--pack", type=Path)
    args = cli.parse_args()
    build(args.dest,args.page,version=args.version,pack=args.pack)
