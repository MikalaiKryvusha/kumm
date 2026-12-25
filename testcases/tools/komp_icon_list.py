"""Every picture of clothes, rings, amulets and armour that still shows the drawing of the game, with the model a new one is taken from. Plan 182, bug 293. Reads files alone, no game runs.

  komp_icon_list.py unpack <game folder> <folder>          forms, drawings and models of clothes out of the archives of the game, 30 s. Textures are left out
  komp_icon_list.py list <pack> <game folder> <folder>     <folder>/list.json, list.md and shots.json. <pack> is a composed pack: catalog.json and payload
  komp_icon_list.py bags <folder> <file> [ring plugin]     groups for inventory checks, optionally applying the final ring overrides to the original art list
  komp_icon_list.py some <folder> <file> <label> ...       the shots of shots.json with these labels alone, for a trial

shots.json is the plan of komp_icon_shot.py: one shot for every model with its materials, however many pictures want it.

How a thing gets its row:
- The record that stands last in the load order of Full is the right one, both languages are read. ICON is his picture, ICO2 hers.
- The Unreal form is found by the number and the name the form carries itself. A plugin of a mod names the form of its things in SyncMap/<plugin>.ini.
- The form is a child of BP_BDP_<thing>, and that blueprint names the models he and she wear and the materials that lie over them, in the order of their places.
- Nobody gets a thing whose record is «not playable», 0x400000 of BMDT. A thing no chest, person, list, place or script names is marked too: only the console gives it.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import runpy
import shutil
import struct
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
PACK_STEPS = KUMM / ".work/ft_046/tools/pack050"
RETOC = Path("D:/work/ai_sandbox/_tools/retoc-5.8/retoc.exe")
PAKS, DATA = "OblivionRemastered/Content/Paks", "OblivionRemastered/Content/Dev/ObvData/Data/"
CONTENT = "OblivionRemastered/Content/"
CLOTHES = CONTENT + "Forms/items/clothing"
ICONS = "menus/icons/"
NOT_PLAYABLE = 0x400000
PLACES = ("head", "hair", "body", "legs", "hands", "feet", "ring", "ring", "amulet", "weapon", "back", "side", "quiver", "shield", "torch", "tail")
# Several models under one picture: the one the drawing of the game shows. Of two colours the first one of the game, ...01. Every other one is taken by the number of its things.
CHOSEN = {"clothes/amulet/t_amulet" + metal.lower(): f"BP_BDP_{metal}_Amulet" for metal in ("Bronze", "Copper", "Gold", "Jade", "Silver")} | {
    "clothes/ring/t_ring": "BP_BDP_Gold_Ring", "clothes/robelc01/t_robelc01": "BP_BDP_LC_Robe01", "clothes/robemcblack/t_robemcblack": "BP_BDP_MC_BlackRobe_Robe",
    "clothes/t_dementiafinery2": "BP_BDP_UC_SE_Dementia_Finery_Purple", "clothes/t_icondementiapants": "BP_BDP_LC_SE_Dementia_Pants",
    "clothes/t_icondementiashirt": "BP_BDP_LC_SE_Dementia_Shirt", "clothes/t_icondementiashoes": "BP_BDP_LC_SE_Dementia_Shoes", "clothes/t_iconregalia": "BP_BDP_UC_SE_Mania_Finery",
    "clothes/t_maniapants": "BP_BDP_LC_SE_Mania_Pants", "clothes/t_maniashirt": "BP_BDP_LC_SE_Mania_Shirt", "clothes/t_maniashoes": "BP_BDP_LC_SE_Mania_Shoes"}
# From where the camera looks at a thing of this kind, (yaw, pitch), 90 is the front. A small thing on a chain is taken nearer, at its lower end.
VIEWS = {"body": [(90, 0)], "legs": [(90, 0)], "feet": [(55, 18)], "hood": [(60, 0)], "hands": [(55, 18)], "ring": [(90, 25)], "amulet": [(90, 0)]}
ZOOM = {"amulet": 2.5}
# where a thing comes from: (record, field, place of the number inside the field)
GIVES = {b"CNTO": 0, b"LVLO": 4, b"SCRO": 0}
PLACED = (b"REFR", b"NAME")


class Head:
    """Names, imports and size of an unpacked asset of UE 5.3."""
    def __init__(self, file):
        d = file.read_bytes()
        tag, legacy = struct.unpack_from("<Ii", d, 0)
        if tag != 0x9E2A83C1 or legacy != -8:
            raise ValueError(f"{file}: not an asset of UE 5")
        at = 28 + struct.unpack_from("<i", d, 24)[0] * 20 + 4
        self.package, at = self.text(d, at)
        flags, names, name_at = struct.unpack_from("<I2i", d, at)
        at += 20
        if not flags & 0x80000000:
            at = self.text(d, at)[1]
        imports, import_at = struct.unpack_from("<2i", d, at + 16)
        self.names, p = [], name_at
        for _ in range(names):
            word, p = self.text(d, p)
            self.names.append(word)
            p += 4
        rows = [struct.unpack_from("<7i", d, import_at + 32 * i) for i in range(imports)]
        self.imports = [(self.word(r[2], r[3]), r[4], self.word(r[5], r[6])) for r in rows]
        self.tail = file.with_suffix(".uexp").read_bytes()

    @staticmethod
    def text(d, at):
        size = struct.unpack_from("<i", d, at)[0]
        at += 4
        return (d[at:at - 2 * size - 2].decode("utf-16le"), at - 2 * size) if size < 0 else (d[at:at + max(size - 1, 0)].decode("latin1"), at + size)

    def word(self, index, number):
        return self.names[index] + (f"_{number - 1}" if number else "")

    def path(self, index):
        """The asset an import stands for, /Game/... without its second half."""
        while self.imports[-index - 1][1]:
            index = self.imports[-index - 1][1]
        return self.imports[-index - 1][2]


def assets(folder):
    """{path below Dynamic_Icons in small letters}"""
    return {p.as_posix().lower().split("dynamic_icons/", 1)[1] for p in Path(folder).rglob("*.uasset")}


def unpack(game, folder):
    folder = Path(folder).resolve()
    runs = [("forms", "Forms/items/clothing/"), ("kinds", "Dev/clothing/"), ("drawn", "Dynamic_Icons/menus/Icons/"), ("worn", "Art/Clothes/")]
    folder.mkdir(parents=True, exist_ok=True)
    going = [(name, subprocess.Popen([str(RETOC), "to-legacy", "--no-shaders", "--no-script-objects", "--no-parallel", "-f", part, str(Path(game) / PAKS), str(folder / name)],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)) for name, part in runs]
    for name, run in going:
        error = run.communicate()[1]
        if run.returncode:
            raise SystemExit(f"{name}: {error[-300:]}")
    for file in (folder / "worn").rglob("T_*"):      # 2 GB of textures, the list asks for none
        file.unlink()
    print({name: sum(1 for _ in (folder / name).rglob("*.uasset")) for name, _ in runs})


def plugins(pack, game):
    """[(name, bytes)] in the load order of Full, the plugins of both languages, and {(plugin, number): form} of SyncMap."""
    cat = json.loads((pack / "catalog.json").read_bytes())
    files, order, synced = cat["artifacts"], [], {}
    body = lambda key: (pack / files[key]["source"]).read_bytes()
    lie = {}
    for profile in cat["profiles"]:
        if profile["id"] != "full":
            continue
        for key in profile["artifacts"]:
            path = files[key]["path"]
            if path.startswith(DATA) and path.lower().endswith((".esp", ".esm")):
                lie[Path(path).name.lower()] = key
            if path.startswith(DATA + "SyncMap/"):
                for line in body(key).decode("utf8", "replace").splitlines():
                    number, _, form = line.partition("=")
                    if form.startswith("/Game/") and not line.startswith(";"):
                        synced[Path(path).stem.lower(), int(number, 16) & 0xFFFFFF] = form.split(".")[0]
        words = [x.strip() for x in body(f"order-full-{profile['language']}").decode("utf8").splitlines() if x.strip()]
        for word in words:                              # the plugins of the second language stand in their own order, none is lost
            if word not in order:
                order.append(word)
    order = ["Oblivion.esm"] + [x for x in order if x != "Oblivion.esm"]
    out = []
    for name in order:
        file = Path(game) / DATA / name
        out.append((name, body(lie[name.lower()]) if name.lower() in lie else file.read_bytes()))
    return out, synced


def records(row):
    """The things of the plugins and everything that names a number: ({form: thing}, {form: how it is given})."""
    file = runpy.run_path(str(PACK_STEPS / "plugin_file.py"))
    things, given = {}, defaultdict(set)
    for name, data in row:
        form = file["resolver"](data, name)
        for r in file["walk"](data, name):
            tag = r.tag
            if tag in (b"ARMO", b"CLOT"):
                f = {}
                for t, v, _ in file["fields"](r.body):
                    f.setdefault(t, v)
                word = lambda t: f.get(t, b"").rstrip(b"\0").decode("cp1252")
                things[r.form] = {"kind": tag.decode(), "edid": word(b"EDID"), "full": word(b"FULL"), "his": word(b"ICON"), "hers": word(b"ICO2"), "last": name,
                                  "biped": struct.unpack_from("<I", f.get(b"BMDT", b"\0" * 4))[0]}
            elif tag in (b"CONT", b"NPC_", b"CREA", b"LVLI", b"SCPT", b"QUST", b"INFO", b"REFR"):
                for t, v, _ in file["fields"](r.body):
                    at = GIVES.get(t, 0 if (tag, t) == PLACED else None)
                    if at is not None and len(v) >= at + 4:
                        given[form(struct.unpack_from("<I", v, at)[0])].add({b"CONT": "chest", b"NPC_": "person", b"CREA": "creature", b"LVLI": "list", b"REFR": "place"}.get(tag, "script"))
    return things, given


def picture(path):
    folder, _, last = path.lower().replace("\\", "/").rsplit(".", 1)[0].rpartition("/")
    return ICONS + (folder + "/" if folder else "") + "t_" + last + ".uasset"


def last(path):
    return path.rsplit("/", 1)[-1]


def side(name):
    """Whose a model or a material is by its name, None when the name does not say it."""
    if re.search(r"_f$|_f_|_Skirt|_Dress|Countess", name):
        return "hers"
    return "his" if re.search(r"_m$|_m_|_Suit|_Pants$", name) else None


def part(name):
    """A robe is hung together from the robe itself, a cowl, gloves, shoes, and one of the rich a trimming."""
    return "Trim" if name.startswith("SK_UC_01_Robe_") else next((word for word in ("Cowl", "Glove", "Shoe") if word in name), "main")


class Forms:
    def __init__(self, folder):
        self.forms, self.kinds, self.art = Path(folder) / "forms" / CLOTHES, Path(folder) / "kinds" / CONTENT, Path(folder) / "worn" / CONTENT
        self.names = {p.stem.lower(): p for p in self.forms.glob("*.uasset")}
        self.parents = {p.stem.lower(): p for p in self.kinds.rglob("*.uasset")}
        self.known, self.own = {}, {}

    def of(self, thing, form, synced):
        """The file of the form, or None."""
        path = synced.get((Path(form[0]).stem, form[1]))
        file = self.names.get((last(path) if path else thing["edid"]).lower())
        if file and not path:                           # the name alone is a guess, the form carries number and name
            tail, name = file.with_suffix(".uexp").read_bytes(), thing["edid"].encode()
            at = tail.lower().rfind(name.lower() + b"\0")
            if at < 12 or struct.unpack_from("<I", tail, at - 12)[0] & 0xFFFFFF != form[1]:
                return None
        return file

    def worn(self, file):
        """What the blueprint of a form hangs on him and on her."""
        parent = next((last(word) for cls, _, word in Head(file).imports if cls == "Package" and last(word).startswith("BP_BDP")), None)
        if parent and parent not in self.known:
            source = self.names.get(parent.lower())
            self.known[parent] = self.read(parent, source) if source else None
        return self.known.get(parent)

    @staticmethod
    def models(head):
        return [x for x in head.names if x.startswith("/Game/Art/") and last(x).startswith(("SK_", "SM_")) and not re.search("Argonian|Khajiit|Fur$", last(x))]

    def read(self, name, source):
        head = Head(source)
        models = self.models(head)
        if not models:                                  # a hood names its cloth alone, the model stands in the blueprint above
            for word in head.names:
                above = self.parents.get(last(word).lower())
                if above and word.startswith("/Game/Dev/"):
                    models = models or self.models(Head(above))
        of_art = {-i - 1: head.path(-i - 1) for i, (cls, _, _) in enumerate(head.imports) if cls.startswith("Material")}
        # OverrideMaterials lies in the file as a count and that many numbers of imports
        lists, at = [], 0
        while at + 8 <= len(head.tail):
            count = struct.unpack_from("<i", head.tail, at)[0]
            if 1 <= count <= 8 and at + 4 + 4 * count <= len(head.tail):
                numbers = struct.unpack_from(f"<{count}i", head.tail, at + 4)
                if all(n in of_art or n == 0 for n in numbers) and any(numbers):
                    lists.append([of_art.get(n) for n in numbers])
                    at += 4 + 4 * count
                    continue
            at += 1
        return {"blueprint": name, "models": models, "materials": lists}

    def made_of(self, model):
        """The materials a model has of itself."""
        if model not in self.own:
            file = self.art / (model[len("/Game/"):] + ".uasset")
            head = Head(file) if file.exists() else None
            self.own[model] = {head.path(-i - 1) for i, (cls, _, _) in enumerate(head.imports) if cls.startswith("Material")} if head else set()
        return self.own[model]

    def dressed(self, worn, sex):
        """[(model, [material or None for its own])]: what he or she wears, the robe first, then its other parts. Without a model of her own she wears his."""
        out = []
        main_is = "main" if any(part(last(x)) == "main" for x in worn["models"]) else part(last(worn["models"][0])) if worn["models"] else "main"
        for piece in [main_is] + [x for x in ("Trim", "Cowl", "Glove", "Shoe") if x != main_is]:
            models = [x for x in worn["models"] if part(last(x)) == piece]
            if not models:
                continue
            model = next((x for want in (sex, None, "his", "hers") for x in models if side(last(x)) == want), models[0])
            lists = [x for x in worn["materials"] if piece in {part(last(m)) for m in x if m}]
            of = lambda x: next((side(last(m)) for m in x if m and side(last(m))), None)
            fit = [x for x in lists if of(x) == sex] or [x for x in lists if of(x) is None]
            best = max(fit, key=len, default=[])
            out.append((model, [] if {m for m in best if m} <= self.made_of(model) and len({m for m in best if m}) == len(self.made_of(model)) else best))
        return out


def make(pack, game, folder):
    pack, folder = Path(pack), Path(folder)
    row, synced = plugins(pack, game)
    things, given = records(row)
    step = runpy.run_path(str(PACK_STEPS / "oblivion_ui.py"))
    cat = json.loads((pack / "catalog.json").read_bytes())
    with tempfile.TemporaryDirectory(dir=folder) as t:      # which pictures are new in this pack
        for key, value in cat["artifacts"].items():
            if "/OblivionUI_P." in value["path"]:
                shutil.copyfile(pack / value["source"], Path(t) / Path(value["path"]).name)
        new = {path.split("dynamic_icons/", 1)[1] for path in step["numbers"](Path(t) / "OblivionUI_P.utoc").values()}
    drawn, forms = assets(folder / "drawn"), Forms(folder)
    mine = set(step["ours"]())
    rows = {}
    for form, thing in things.items():
        for sex, path in (("his", thing["his"]), ("hers", thing["hers"])):
            if not path:
                continue
            key = picture(path)
            if key in new and key not in mine:
                continue
            if thing["kind"] == "ARMO" and not key.startswith(ICONS + "clothes/"):
                continue                                    # what is left of armour nobody can wear or has no new picture, bug 293
            entry = rows.setdefault(key, {"picture": key, "state": "ours since 0.4.6" if key in mine else "drawing of the game" if key in drawn else "NO PICTURE IN THE GAME", "his": [], "hers": []})
            entry[sex].append((form, thing))
    out = []
    for key, entry in sorted(rows.items()):
        line = {"picture": key, "state": entry["state"], "sexes": [s for s in ("his", "hers") if entry[s]], "things": []}
        counts, short = Counter(), key[len(ICONS):-len(".uasset")]
        for sex in ("his", "hers"):
            for form, thing in entry[sex]:
                file = forms.of(thing, form, synced)
                worn = forms.worn(file) if file else None
                playable, sources = not thing["biped"] & NOT_PLAYABLE, sorted(given.get(form, ()))
                if all((form[0], "%06X" % form[1]) != (x["plugin"], x["form"]) for x in line["things"]):
                    line["things"].append({"plugin": form[0], "form": "%06X" % form[1], "edid": thing["edid"], "last": thing["last"], "playable": playable, "given": sources,
                                           "unreal": file.stem if file else None, "blueprint": worn and worn["blueprint"],
                                           "places": sorted({w for i, w in enumerate(PLACES) if thing["biped"] >> i & 1})})
                    if worn:
                        counts[worn["blueprint"]] += 1 + 1000 * (playable and bool(sources))
        if short in CHOSEN and CHOSEN[short] not in counts:
            raise SystemExit(f"{short}: no thing has the model {CHOSEN[short]}, only {dict(counts)}")
        line["models"] = [(name, n % 1000) for name, n in counts.most_common()]
        line["blueprint"] = CHOSEN.get(short) or (counts.most_common(1)[0][0] if counts else None)
        line["for"] = "both" if len(line["sexes"]) == 2 else "man" if line["sexes"] == ["his"] else "woman"
        line["wears"] = forms.dressed(forms.known[line["blueprint"]], "hers" if line["for"] == "woman" else "his") if line["blueprint"] else []
        places = set().union(*(x["places"] for x in line["things"]))
        name = last(line["wears"][0][0]) if line["wears"] else ""       # a ring has no place of its own in the record
        line["kind"] = "ring" if "_Ring" in name else "amulet" if "Amulet" in name else next(
            (kind for kind, words in (("feet", {"feet"}), ("legs", {"legs"}), ("hands", {"hands"}), ("hood", {"head", "hair"})) if places and places <= words), "body")
        can = [x for x in line["things"] if x["playable"]]
        line["hero"] = "never" if not can else "console alone" if not any(x["given"] for x in can) else "yes"
        out.append(line)
    # only a picture named by a man's field alone is shown to a woman too
    named = {x["picture"] for x in out if x["for"] == "woman"}
    paired = {t["form"] for x in out if x["picture"] in named for t in x["things"]}
    for x in out:
        if x["for"] == "man" and not any(t["form"] in paired for t in x["things"]):
            x["for"] = "both"
    (folder / "list.json").write_text(json.dumps(out, indent=1), "utf8")
    shots(out, folder / "shots.json")
    page(out, folder / "list.md")
    print(len(things), "things of armour and clothes in the plugins,", len(out), "pictures,", dict(Counter((x["state"], x["hero"]) for x in out)))
    print("for whom", dict(Counter(x["for"] for x in out)), "kinds", dict(Counter(x["kind"] for x in out)))
    print("without a model:", [x["picture"][len(ICONS):] for x in out if not x["wears"]])


def label(path):
    return re.sub(r"[^a-z0-9]+", "_", path[len(ICONS):-len(".uasset")].replace("clothes/", "").replace("t_", "").replace("class", ""))


def shots(out, file):
    rows = {}
    for x in out:
        if x["wears"]:
            key = json.dumps(x["wears"])
            shot = rows.setdefault(key, {"label": label(x["picture"]), "kind": x["kind"], "parts": x["wears"], "views": VIEWS[x["kind"]], "zoom": ZOOM.get(x["kind"], 1), "pictures": []})
            shot["pictures"].append(x["picture"])
    file.write_text(json.dumps(list(rows.values()), indent=1), "utf8")
    print("SEE", file, len(rows), "shots for", sum(len(x["pictures"]) for x in rows.values()), "pictures")


def page(out, file):
    rows = ["# Pictures of clothes, rings and amulets, made by testcases/tools/komp_icon_list.py", "", "| Picture | Now | For whom | Kind | Things | First thing | Model | Materials over it | Other models |",
            "|---|---|---|---|---|---|---|---|---|"]
    for x in out:
        first = x["things"][0]
        rows.append("| {} | {} | {} | {} | {} | {} {} {} | {} | {} | {} |".format(
            x["picture"][len(ICONS):-7], x["state"], x["for"], x["kind"], len(x["things"]), first["plugin"], first["form"], first["edid"], " + ".join(last(m) for m, _ in x["wears"]) or "none",
            ", ".join(dict.fromkeys(last(m) for _, over in x["wears"] for m in over if m)) or "its own", ", ".join(f"{name[7:]} {n}" for name, n in x["models"] if name != x["blueprint"])))
    rows += ["", "## Things the hero does not get", "", "Their pictures are wanted all the same, other things share them.", "", "| Thing | Why | Picture |", "|---|---|---|"]
    for x in out:
        for t in x["things"]:
            if not t["playable"] or not t["given"]:
                rows.append(f"| {t['plugin']} {t['form']} {t['edid']} | {'not playable' if not t['playable'] else 'no chest, person, list, place or script names it'} | {x['picture'][len(ICONS):-7]} |")
    file.write_text("\n".join(rows) + "\n", "utf8")
    print("SEE", file)


def bags(folder, target, rings=None):
    """A thing of the game itself for every picture. A thing with two pictures serves both."""
    rows, left, things = json.loads((Path(folder) / "list.json").read_text("utf8")), set(), {}
    for sex in ("hers", "his"):
        for x in rows:
            for t in x["things"]:
                if sex in x["sexes"]:
                    things.setdefault((t["plugin"], t["form"]), {"kind": x["kind"], "ok": t["playable"] and t["plugin"] == "oblivion.esm"})[sex] = x["picture"]
    # The art list predates the new ring paths. Read winning records before picking representatives. [TESTED: 2026-12-25, testcases/reports/2026-12-25_komp050_t4.md]
    if rings:
        plugin = Path(rings)
        overrides, _ = records([(plugin.name, plugin.read_bytes())])
        if not overrides:
            raise ValueError(f"No clothing overrides in {plugin}")
        for (owner, number), row in overrides.items():
            item = things.get((owner, f"{number:06X}"))
            if item and item["ok"] and row["his"]:
                item.update(his=picture(row["his"]), hers=picture(row["hers"] or row["his"]))
    chosen, served = {}, set()
    for (_, form), t in sorted(things.items(), key=lambda p: (-len({p[1].get("his"), p[1].get("hers")} - {None}), p[0])):
        two = {t.setdefault("his", t.get("hers")), t.setdefault("hers", t.get("his"))}
        if t["ok"] and two - served:
            chosen[form] = t
            served |= two
    left = {x["picture"] for x in rows} - served
    order = sorted(chosen, key=lambda f: (t := chosen[f])["kind"] + t["his"])
    out = [{"label": f"{i // 11 + 1:02d}_{chosen[order[i]]['kind']}", "things": {"00" + f: {s: chosen[f][s] for s in ("his", "hers")} for f in order[i:i + 11]}} for i in range(0, len(order), 11)]
    Path(target).write_text(json.dumps(out, indent=1), "utf8")
    print("SEE", target, len(out), "bags,", len(order), "things,", len(served), "pictures, no thing of Oblivion.esm for", sorted(x[len(ICONS):-7] for x in left))


def some(folder, target, *words):
    rows = json.loads((Path(folder) / "shots.json").read_text("utf8"))
    chosen = [x for x in rows if x["label"] in words]
    if len(chosen) != len(words):
        raise SystemExit(f"no such label: {sorted(set(words) - {x['label'] for x in chosen})}")
    Path(target).write_text(json.dumps(chosen, indent=1), "utf8")
    print("SEE", target, len(chosen))


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    if word not in ("unpack", "list", "some", "bags"):
        raise SystemExit(__doc__)
    {"unpack": unpack, "list": make, "some": some, "bags": bags}[word](*rest)
