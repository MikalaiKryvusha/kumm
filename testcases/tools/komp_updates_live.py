"""What do the published launchers and the new one make of a staged pack? komp_updates_live.py <work folder> <staged folder> <pack folder> <launcher.exe> ...

The work folder holds feed.json, the live list of releases. The staged folder is the output of pack/pieces.py stage, the pack folder has its catalog.json.
Every launcher is asked in both orders of the feed, with and without a newer launcher in it. Then every way to break a source is tried on the newest
launcher given. Cases U5, U6, U9, U11 and U12 of plan 179. Reads only, no window, no network. Exit 1 when a case fails.
"""
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from komp_launcher_tree import REPO  # noqa: E402

work, staged, pack = (Path(a).resolve() for a in sys.argv[1:4])
launchers = sorted((Path(a).resolve() for a in sys.argv[4:]), key=lambda p: p.name)
csc = runpy.run_path(str(REPO / "KrinikOblivionLauncher/build.py"))["find_csc"]()
live = {r["tag_name"]: r for r in json.loads((work / "feed.json").read_text("utf8"))}
raw = (staged / "cumulative.json").read_bytes()
tag = json.loads(raw)["tag"]
notes = staged.with_name(staged.name + ".notes.md").read_text("utf8")
game = re.search(r"sha256:([0-9a-f]{64})", notes)[1]
SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download"
probe = work / "readers.exe"
sp.run([csc, "-nologo", "-langversion:latest", "-out:" + str(probe), HERE / "komp_updates_readers.cs"], check=True)


def number(exe):
    return re.search(r"_(\d+\.\d+\.\d+)$", exe.stem)[1]


def released(data=raw, text=notes, files=None):
    names = files or [p for p in staged.iterdir() if p.name != "cumulative.json"]
    rows = [(p.name, p.read_bytes()) for p in names] + [("cumulative.json", data)]
    return dict(tag_name=tag, body=text, assets=[dict(name=n, size=len(b), digest="sha256:" + hashlib.sha256(b).hexdigest(), state="uploaded",
                                                      browser_download_url=f"{SITE}/{tag}/{n}") for n, b in rows])


def launcher(version):
    return json.loads(json.dumps(live["launcher-v0.5.4"]).replace("0.5.4", version))


packs = [r for t, r in live.items() if t.startswith("v")]
# The newest public pack before the staged one, what a launcher falls back to. Its inventory lies in the work folder too, m<version>.json.
before = max((p["tag_name"] for p in packs if p["tag_name"] != tag), key=lambda t: tuple(map(int, t[1:].split("."))))


def ask(job):
    """The answer of one launcher to one feed, the first line is «<newest pack it sees> <what it offers>»."""
    exe, name, feed, data, installed = job
    folder = work / "cases" / re.sub(r"[^A-Za-z0-9]+", "_", f"{number(exe)}_{name}")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "feed.json").write_text(json.dumps(feed), "utf8")
    (folder / "inventory.json").write_bytes(data)
    done = sp.run([probe, exe, folder / "feed.json", folder / "inventory.json", game, number(exe), installed, pack], cwd=folder, timeout=60,
                  capture_output=True, text=True, encoding="utf8", errors="replace",
                  env=dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(folder)))
    return done.stdout.strip() or "ERROR " + done.stderr.strip()[:400]


newest = launchers[-1]
jobs, wanted = [], []


def case(name, exe, feed, want, data=raw, installed="0.4.4"):
    jobs.append((exe, name, feed, data, installed))
    wanted.append(want)


for exe in launchers:
    v = number(exe)
    for order, turn in (("new first", list), ("old first", lambda rows: list(reversed(rows)))):
        if exe == newest:
            for old in sorted({"0.4.0", "0.4.2", "0.4.4", before[1:]}):
                case(f"U9 {order}, {old} installed", exe, turn([launcher(v), released()] + packs), f"{tag} Pack", installed=old)
        else:
            # From 0.5.5 on a launcher reads a pack in pieces. The ones before it see the last pack they understand.
            able = tuple(map(int, v.split("."))) >= (0, 5, 5)
            case(f"U9 {order}, a new launcher is out", exe, turn([launcher(number(newest)), released()] + packs), f"{tag if able else 'v0.4.4'} Launcher")
            case(f"U9 {order}, no new launcher", exe, turn([launcher(v), released()] + packs), f"{tag} Pack" if able else "v0.4.4 None")
            case(f"U10 {order}, nothing installed", exe, turn([launcher(v), released()] + packs), f"{tag} Pack" if able else "v0.4.4 Unavailable", installed="0.0.1")
mine = launcher(number(newest))
older, today = [p for p in packs if p["tag_name"] <= "v0.4.4"], (work / f"m{before[1:]}.json").read_bytes()
case(f"U15 the releases of today, {before[1:]} installed", newest, [mine] + packs, f"{before} None", data=today, installed=before[1:])
case(f"U12 the published {before[1:]}", newest, [mine] + packs, f"{before} Pack", data=today)
case("U12 the published 0.4.4", newest, [mine] + older, "v0.4.4 Pack", data=(work / "m0.4.4.json").read_bytes(), installed="0.4.3")
case("U12 the published 0.4.1", newest, [mine] + [p for p in packs if p["tag_name"] in ("v0.4.0", "v0.4.1")], "v0.4.1 Pack",
     data=(work / "m0.4.1.json").read_bytes(), installed="0.4.0")
sources = json.loads(raw)["sources"]
for source, names in sources.items():
    gone = [p for p in packs if p["tag_name"] != source]
    case(f"U5 {source} is gone", newest, [mine, released()] + gone, f"SourceGone {source}")
    case(f"U5 {source} is a draft", newest, [mine, released()] + [dict(p, draft=p["tag_name"] == source) for p in packs], f"SourceGone {source}")
    for what, change in (("lacks a file", lambda a: None), ("has another digest", lambda a: dict(a, digest="sha256:" + "1" * 64)),
                         ("has another size", lambda a: dict(a, size=a["size"] + 1)), ("is still uploading a file", lambda a: dict(a, state="starter"))):
        rows = copy.deepcopy(packs)
        holder = next(p for p in rows if p["tag_name"] == source)
        holder["assets"] = [b for b in (change(a) if a["name"] == names[0] else a for a in holder["assets"]) if b]
        case(f"U5 U6 {source} {what}", newest, [mine, released()] + rows, f"SourceGone {source}")
case("U5 the sources are back", newest, [mine, released()] + packs, f"{tag} Pack")


def broken(change):
    m = json.loads(raw)
    change(m)
    return json.dumps(m).encode()


first, last = list(sources)[0], list(sources)[-1]
piece = sources[last][0]
for name, change in {
        "names the version itself": lambda m: m["sources"].update({tag: m["sources"].pop(last)}),
        "names a newer version": lambda m: m["sources"].update({"v9.0.0": m["sources"].pop(last)}),
        "names no version": lambda m: m["sources"].update({"latest": m["sources"].pop(last)}),
        "names a piece twice": lambda m: m["sources"][first].append(piece),
        "names a piece with a path": lambda m: m["sources"][last].append("../x"),
        "names a piece nobody needs": lambda m: m["sources"][last].append("unknown.bin"),
        "forgets a piece": lambda m: m["sources"][last].remove(piece),
        "has a base and sources": lambda m: m.update(base=dict(tag="v0.4.0", sha256="a" * 64, assets=[])),
        "has no sources": lambda m: m.pop("sources"),
        "has sources of another kind": lambda m: m.update(sources=[]),
        "is of format 2": lambda m: m.update(format=2),
        "is of format 4": lambda m: m.update(format=4),
        "needs an unknown operation": lambda m: m["requiredOperations"].append("future")}.items():
    data = broken(change)
    case(f"U11 the list {name}", newest, [mine, released(data)] + packs, "refused", data=data)
own = next(p for p in staged.iterdir() if p.name != "cumulative.json")
twin = [dict(p, assets=p["assets"] + [dict(p["assets"][0], name=own.name)]) if p["tag_name"] == last else p for p in packs]
case("U11 a source also holds a file of the release", newest, [mine, released()] + twin, f"{tag} Pack")
both = released()
both["assets"].append(next(a for a in live[last]["assets"] if a["name"] == piece))
case("U11 the release holds a piece it takes elsewhere", newest, [mine, both] + packs, "refused")
for name, text in {"mark 3 with a pin": notes.replace(" -->", " base:" + "a" * 64 + " -->", 1), "mark 4": notes.replace("series: 3", "series: 4"),
                   "two marks": notes + notes.splitlines()[0]}.items():
    case(f"U11 {name}", newest, [mine, released(text=text)] + packs, f"{before} None", data=today, installed=before[1:])
case("U11 mark 2 on a list of format 3", newest, [mine, released(text=notes.replace("series: 3", "series: 2").replace(
    " -->", " base:" + hashlib.sha256((work / "m0.4.0.json").read_bytes()).hexdigest() + " -->", 1))] + packs, "refused")

failed = 0
with ThreadPoolExecutor(6) as pool:
    for (exe, name, *_), want, said in zip(jobs, wanted, pool.map(ask, jobs)):
        head = said.splitlines()[0]
        if want == "refused":
            ok = head.startswith(f"{tag} Unavailable | ") and "SourceGone" not in head
        elif want.startswith("SourceGone"):
            ok = head.startswith(f"{tag} Unavailable | SourceGone") and want.split("v", 1)[1] in head
        elif want.endswith("Unavailable"):
            ok = head.split(" |")[0] in (want, "v0.4.4 Pack")
        else:
            ok = head == want
        if want == f"{tag} Pack":
            ok = ok and len(said.splitlines()) == 9
        failed += not ok
        print("PASS" if ok else "FAIL", number(exe), name, "·", head[:170])
        if not ok:
            print("     expected", want)
        if name == "U5 the sources are back":
            print("\n".join(said.splitlines()[1:]))
print(f"{len(jobs) - failed} of {len(jobs)} cases pass")
sys.exit(bool(failed))
