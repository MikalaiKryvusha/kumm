"""Build the separate owner review after a fresh guarded capture. No live review edits."""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / ".work"
sys.path.insert(0, str(Path(__file__).parent / "komp-mods045"))
import komp_items_shoot as shoot
import komp_icon_shot as icon

TITLES = {
    522: ("Оловянная чашка", "У керамической чашки и серебряного стакана теперь свои карточки."),
    537: ("Тарелка с зелёной каймой", "В игре называется «Коричневая тарелка». Первая модель."),
    538: ("Тарелка с широким краем", "В игре называется «Коричневая тарелка». Вторая модель."),
    590: ("Кость", "Для руки и ноги Свеньи подготовлены отдельные карточки."),
    765: ("Камень варла", "Вид сбоку, как в выбранном тобой варианте Б."),
    839: ("Серебряная ваза", "Такая же ваза в задании называется «Свадебный подарок»."),
    971: ("Короткий меч Катаклизма", "Все три варианта по яркости между прежними А и Б."),
}
# Stable numbers are independent of capture completion order and future sorting.
EXTRA = {
    "UpperCupCeramic01": (1012, "Керамическая чашка"),
    "UpperSilverGlass01": (1013, "Серебряный стакан"),
    "MiddleClassPewterCup01": (1014, "Оловянная чашка · первая модель"),
    "MiddleClassPewterCup02": (1015, "Оловянная чашка · вторая модель"),
    "SvenjaArm": (1016, "Рука Свеньи"),
    "SvenjaLeg": (1017, "Нога Свеньи"),
    "skelBoneThin01": (1018, "Тонкая кость"),
    "UpperPitcherCeramic01": (1019, "Керамический кувшин · первая модель"),
    "UpperPitcherCeramic02": (1020, "Керамический кувшин · вторая модель"),
}


def read(file):
    return json.loads(file.read_bytes())


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def plan(analysis):
    page = read(ROOT/"interviews/decisions/KrinikOblivionIcons_5.json")["choices"]
    books = read(ROOT/"interviews/decisions/KrinikOblivionIcons_6.json")["choices"]
    returned = {v["n"]: (k,v) for k,v in (page | books).items() if v["choice"]=="no"}
    require(set(returned) == set(TITLES), "Reconcile updated decisions before a reshoot")
    templates = {k:r for f in ("noon1","noon2") for r in read(WORK/"redo050"/(f+".json")) for k in r["pictures"]}
    routes = {(source,edid):label for _,_,source,edid,label in read(analysis/"routes.json")}
    reuse = read(analysis/"reuse.json")
    catalog = read(WORK/"ki050/catalog.json")
    jobs = []
    for parent,(title,why) in TITLES.items():
        key,answer = returned[parent]
        template = templates[key]
        targets = [(parent,title,key,template["parts"],why,answer["comment"])]
        for row in catalog[key]["records"]:
            edid = row["edid"]
            if edid not in EXTRA:
                continue
            n,title = EXTRA[edid]
            mesh, = row["models"]
            label = routes[key,edid]
            dest = reuse.get(label,"menus/icons/clothes/ring/"+label.lower()+".uasset")
            targets.append((n,title,dest,[[mesh,[]]],f"Отдельный предмет из карточки № {parent}.",""))
        for n,title,dest,parts,reason,note in targets:
            angles = [[64,22]] if n==765 else template["views"]
            for number,ev in enumerate(((-5.125,-5.25,-5.375) if n==971 else (-5,-5.25,-5.5)),1):
                jobs.append(dict(label=f"redo_{n}_{number}",parts=parts,kind=template["kind"],views=angles,
                                 zoom=template.get("zoom",1),turn=template.get("turn",0),warm=30,exposure=ev,
                                 pictures=[dest],n=n,parent=parent,title=title,why=reason,note=note))
    require(len(jobs)==3*(len(TITLES)+len(EXTRA)) and len({j["label"] for j in jobs})==len(jobs),"incomplete jobs")
    require(len({j["pictures"][0] for j in jobs})*3==len(jobs),"duplicate destination")
    return jobs


def make_page(jobs, folder, target, captions=None):
    """Only use shots with the complete receipt and matched colour and mask."""
    cards = {}
    for job in jobs:
        info = captions[job["label"]] if captions is not None else job
        title = info["title"]
        group = info.get("group", "weapons" if job["kind"]=="weapons" else "misc")
        dest, = job["pictures"]
        card = cards.setdefault(info["n"],dict(n=info["n"],key=dest,title=title,
             names=[title],refs=[],part="",group=group,
             size=512,did=info["why"],said=info["note"],picks=[]))
        require(card["key"]==dest and card["title"]==title, "conflicting card")
        receipt = folder/"icons"/(job["label"]+".json")
        require(receipt.is_file(),f"missing warm capture {receipt.name}")
        (yaw,pitch), = job["views"]
        # Crop only the verified snapshot, even if a concurrent shoot replaces its files.
        with tempfile.TemporaryDirectory() as temp:
            images = Path(temp)/"icons"
            images.mkdir()
            require(shoot.reusable(job, folder/"icons", images), f"stale capture {receipt.name}")
            for value in shoot.exposures(job):
                image, problems, _ = icon.alone(Path(temp), job["label"], yaw, value, job["turn"])
                require(not problems, f"invalid crop {job['label']}: {problems}")
                stream = io.BytesIO()
                image(512).save(stream,"WEBP",lossless=True,method=1)
                raw = base64.b64encode(stream.getvalue()).decode()
                n = len(card["picks"])
                require(n<3,"too many views")
                card["picks"].append(dict(k="АБВ"[n],say=("светлее","средний свет","темнее")[n],image=raw))
    require(len({c["key"] for c in cards.values()})==len(cards)>0, "missing or duplicate cards")
    for card in cards.values():
        require(len(card["picks"])==3,"incomplete comparison")
        card["image"] = card["picks"][1]["image"]
        card["sha"] = hashlib.sha256(json.dumps(card["picks"],sort_keys=True).encode()).hexdigest()
    data = json.dumps(list(cards.values()),ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    identity = hashlib.sha256(data.encode()).hexdigest()
    html = (ROOT/"tools/icon_review.html").read_text("utf8")
    html = html.replace("__CATALOG__",identity).replace("__ITEMS__",data).replace("<h1>Значки инвентаря</h1>","<h1>Повторный просмотр</h1>")
    with target.open("x",encoding="utf8") as file:
        file.write(html)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("analysis", type=Path)
    cli.add_argument("target", type=Path)
    cli.add_argument("--captured",type=Path)
    args=cli.parse_args()
    jobs=plan(args.analysis)
    if args.captured:
        make_page(jobs,args.captured,args.target)
    else:
        with args.target.open("x",encoding="utf8") as file:
            json.dump(jobs,file,ensure_ascii=False,indent=1)
    print(len(jobs),"shots for",len(jobs)//3,"items")
