"""Build-time separation of shared inventory art. Interview 070, Full 0.5.0.

Run from KUMM with a trial folder and a fresh output directory. The output is
a capture plan and an offline record audit. Never install a draft or generate
an archive from a placeholder. No game process required.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / ".work"
SRC = WORK / "ft_047/tools/pack050"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
ART = runpy.run_path(str(SRC / "item_art.py"))
RINGS, S, FILE, DATA, NAME, SLOTS, LINKS = (ART[k] for k in ("RINGS","S","FILE","DATA","NAME","SLOTS","LINKS"))
load, require, icon_field, selections, compile_records, verify, nontext = (
    ART[k] for k in ("load","require","icon_field","selections","compile_records","verify","nontext"))
from komp_icon_list import Head, last, picture, side
from komp_item_icons import TYPES, mesh_reader
from komp_icon_captions import captures


def read_order(pack, cat, profile):
    files = {cat["artifacts"][k]["path"].lower(): cat["artifacts"][k] for k in profile["artifacts"]}
    for name in dict.fromkeys(["Oblivion.esm", *profile["plugins"]]):
        path = DATA + name
        row = files.get(path.lower())
        if row:
            raw = (pack / row["source"]).read_bytes()
            require(hashlib.sha256(raw).hexdigest() == row["sha256"], name)
        else:
            raw = (GAME / path).read_bytes()
        yield name, raw


def mappings(pack, cat):
    """Check all Full editions. A disabled line cannot supply an item model."""
    result = None
    for profile in cat["profiles"] + cat["voiceVariants"]:
        if profile["id"] != "full":
            continue
        plugins = {Path(p).stem.lower(): p.lower() for p in profile["plugins"]}
        active = {}
        for key in profile["artifacts"]:
            item = cat["artifacts"][key]
            path = Path(item["path"])
            if path.parent.as_posix().lower() != (DATA+"SyncMap").lower() or path.suffix.lower() != ".ini":
                continue
            plugin = plugins.get(path.stem.lower())
            require(plugin, f"mapping without an active plugin: {path.name}")
            data = (pack/item["source"]).read_bytes()
            require(hashlib.sha256(data).hexdigest() == item["sha256"], f"changed mapping: {path.name}")
            for line in data.decode("utf-8-sig").splitlines():
                line = line.strip()
                if not line or line.startswith((";", "#")):
                    continue
                number, _, form = line.partition("=")
                form = form.strip().split(".")[0]
                if not form.lower().startswith(("/game/forms/items/", "/game/forms/magic/potion/")):
                    continue
                identity = (plugin, int(number,16) & 0xFFFFFF)
                require(active.setdefault(identity,form) == form, f"conflicting forms: {identity}")
        if result is None:
            result = active
        require(active == result, "Full profiles disagree about model assignment")
    require(result is not None, "no Full edition")
    return result


def mapped_items(index, links, meshes):
    """Keep the original record identity for the ESP. Read appearance from the resolved Unreal form."""
    counts = defaultdict(int)
    for key, info in index.items():
        for row in info["records"]:
            path = links.get((row["owner"].lower(),int(row["form"],16)))
            if path:
                kind, name = path.split("/")[-2:]
                row["artForm"] = (kind.lower(), name.lower())
            elif not row["models"]:
                kind, name = row["kind"], row["edid"]
            else:
                continue
            models = meshes(kind.lower(),name)
            if len(models) > 1 and ("/m/" in key or "/f/" in key):
                sex = "hers" if "/f/" in key else "his"
                models = [m for m in models if side(last(m).lower()) == sex] or models
            if row["kind"] == "ammo":
                models = [m for m in models if ("quiver" in key) == ("quiver" in m.lower())]
            row["models"] = list(dict.fromkeys(models))
            if path:
                counts[len(row["models"])] += 1
        info["models"] = dict.fromkeys(m for r in info["records"] for m in r["models"])
    return dict(counts)


def plan(index, labels, recipes, inspect, shot_materials=None):
    """Match the actual shot to its model, never to the shortest display name."""
    routes, pending, jobs, owners = {}, [], {}, {}
    for key, info in sorted(index.items()):
        if not info["models"]:
            pending.append([key, "no resolved models, inspect the forms in game"])
            continue
        if len(info["records"]) < 2:
            continue
        materials = defaultdict(set)
        for row in info["records"]:
            if len(row["models"]) == 1:
                refs = inspect(row)
                materials[row["models"][0].lower()].add(None if refs is None else tuple(refs))
        if len(info["models"]) < 2 and not any(len(group) > 1 for group in materials.values()):
            pending.extend([key, row["edid"], "unknown appearance"] for row in info["records"] if not row["models"])
            continue
        selected = recipes.get(key, {}).get(labels.get(key))
        models = {m.lower() for m in info["models"]}
        original = models.intersection(selected or ())
        if len(original) != 1:
            pending.append([key, "ambiguous or missing source shot"])
            continue
        for row in info["records"]:
            edid = row["edid"]
            if "artForm" in row and row["artForm"][0] != row["kind"]:
                pending.append([key, edid, "inspect borrowed form of another item type", row["artForm"]])
                continue
            if len(row["models"]) != 1:
                pending.append([key, edid, "check model and materials"])
                continue
            mesh, = row["models"]
            refs = inspect(row)
            if mesh.lower() in original:
                if len(materials[mesh.lower()]) == 1:
                    continue
                selected_refs = (shot_materials or {}).get((key, labels.get(key), mesh.lower()))
                if refs is None or selected_refs is None:
                    pending.append([key, edid, "confirm material against the selected view", refs])
                    continue
                if tuple(sorted(refs)) == selected_refs:
                    continue
                if not refs:
                    pending.append([key, edid, "check default against explicit shot materials"])
                    continue
            if refs is None:
                pending.append([key, edid, "missing material source"])
                continue
            appearance = json.dumps([mesh.lower(), refs], separators=(",",":"))
            token = hashlib.sha256(appearance.encode()).hexdigest()[:16]
            short = "T_KI" + token
            short = short.ljust(len(RINGS["SHELL"]), "_")
            require(len(short) == len(RINGS["SHELL"]), "bad texture shell width")
            require(owners.setdefault(short, appearance) == appearance, "collision in new pictures")
            dest = RINGS["FOLDER"] + short.lower() + ".uasset"
            require(dest not in index, f"occupied texture {dest}")
            identity = (row["owner"].lower(), int(row["form"], 16), key)
            require(identity not in routes, f"duplicate identity {identity}")
            routes[identity] = (edid, short)
            jobs.setdefault(short, dict(label=short, kind=row["kind"], parts=[[mesh, []]],
                                        views=[[55, 60], [90, 15]], zoom=1, pictures=[dest]))
            if refs:
                jobs[short]["reviewMaterials"] = refs
    return routes, pending, jobs



def material_refs():
    """Only reuse plain single-mesh shots. Flag material references for visual review."""
    roots = [WORK / "ki050" / part / "OblivionRemastered/Content/Forms" for part in ("forms", "extra")]
    paths = {(p.parent.name.lower(), p.stem.lower()): p for root in roots for p in root.rglob("*.uasset")}
    cache = {}

    def inspect(row):
        key = row.get("artForm") or (row["kind"], row["edid"].lower())
        if key in cache:
            return cache[key]
        path = paths.get(key)
        if path is None:
            return None
        links = set(Head(path).names)
        for link in list(links):
            child = link.rsplit("/", 1)[-1]
            owner = (link.split("/")[-2].lower(), child.lower()) if "/" in link else None
            if child.startswith("BP_") and owner in paths:
                links.update(Head(paths[owner]).names)
        cache[key] = sorted(x for x in links if x.startswith("/Game/") and
                            x.rsplit("/", 1)[-1].startswith(("M_", "MI_", "MIC_")))
        return cache[key]
    return inspect


def reuse(index, recipes, labels, routes, jobs, inspect):
    """Reuse a shipped path only when its matching view is unique and the material needs no override."""
    possible = defaultdict(list)
    targets = {job["parts"][0][0].lower(): short for short, job in jobs.items() if "reviewMaterials" not in job}
    materials = defaultdict(set)
    for key, info in index.items():
        for row in info["records"]:
            if len(row["models"]) != 1:
                continue
            mesh = row["models"][0].lower()
            if mesh not in targets:
                continue
            overrides = inspect(row)
            materials[mesh].add(None if overrides is None else tuple(overrides))
        models = recipes.get(key, {}).get(labels.get(key))
        if models and len(models) == 1:
            mesh, = models
            if mesh in targets:
                possible[targets[mesh]].append(key)
    reusable = {}
    for mesh, short in targets.items():
        if materials[mesh] == {()} and len(possible[short]) == 1:
            reusable[short] = possible[short][0]
        elif materials[mesh] != {()}:
            jobs[short]["reviewMaterials"] = sorted([list(v) if v is not None else ["unknown"]
                                                      for v in materials[mesh]])
    return {k: (editor, reusable[short]) for k, (editor, short) in routes.items() if short in reusable}, reusable




def audit(pack, out):
    cat = load(pack/"catalog.json")
    index = load(WORK/"ki050/catalog.json")
    print("mapped form counts by number of models",mapped_items(index, mappings(pack,cat), mesh_reader(WORK/"ki050")))
    shot_materials = {}
    labels, recipes = load(SRC/"item_icons.json"), captures(shot_materials)
    inspect = material_refs()
    routes, pending, jobs = plan(index, labels, recipes, inspect, shot_materials)
    reuse_routes, ready = reuse(index, recipes, labels, routes, jobs, inspect)
    previews, drafts = {}, {}
    canonical = None
    profiles = [p for p in cat["profiles"]+cat["voiceVariants"] if p["id"]=="full"]
    require(len(profiles)==4,"expected four Full profiles")
    report = {}
    for p in profiles:
        name = p["language"]+"_"+p["voice"]
        order = list(read_order(pack,cat,p))
        found = S["last"](order,{t.encode() for t in TYPES})
        chosen, blocked = selections(found,routes)
        body = compile_records([n for n,_ in order], chosen)
        checked = verify(body,chosen)
        # Names and books may be literal strings in English and translation keys in Russian.
        # All other fields, including record identity and picture choices, must agree.
        lang = p["language"]
        require(lang in ("en", "ru"), "unexpected language")
        require(drafts.setdefault(lang,body)==body, "voice variant changed draft")
        fingerprint = nontext(body)
        require(canonical is None or fingerprint==canonical, "non-text profile divergence")
        canonical = fingerprint
        current, skipped = selections(found, reuse_routes)
        require(not skipped and current, "no verified reusable subset")
        portion = compile_records([n for n,_ in order], current)
        verify(portion, current)
        require(previews.setdefault(lang,portion)==portion, "voice variant changed preview")
        report[name] = dict(records=len(checked), pending=blocked, digest=hashlib.sha256(body).hexdigest())
        print(name,len(found),len(checked),len(blocked),report[name]["digest"][:12])
        if len(report)==1:
            for k,edid in checked.items():
                if edid in ("Beef","BoarMeat","SvenjaArm","UpperCupCeramic01","DL9Gem0IronNugget"):
                    print(edid,chosen[k][2])
    out.mkdir(parents=True,exist_ok=False)
    (out/"routes.json").write_text(json.dumps([[*addr,*target] for addr,target in sorted(routes.items())],indent=1),"utf8")
    # A test fixture only, outside the install and build trees.
    for lang, preview in previews.items():
        (out/f"reuse-{lang}.esp.bin").write_bytes(preview)
    print("available", len(ready), "records", len(current))
    fresh = [x for label,x in jobs.items() if label not in ready]
    flagged = [x for x in fresh if "reviewMaterials" in x]
    fresh = [x for x in fresh if "reviewMaterials" not in x]
    print("capture",len(fresh),"materials to check",len(flagged))
    for label, obj in (("reuse",ready), ("materials",flagged), ("captures",fresh), ("pending", pending), ("profiles", report)):
        (out/(label+".json")).write_text(json.dumps(obj,indent=1,ensure_ascii=False),"utf8")
    print("distinct shots",len(jobs),"unresolved",len(pending),"no install or deployable plugin written")


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pack",type=Path)
    cli.add_argument("out",type=Path)
    args=cli.parse_args()
    audit(args.pack.resolve(),args.out.resolve())
