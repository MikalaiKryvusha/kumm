"""A batch of downloaded mods against the installed Full pack and against each other: komp_mod_batch.py <folder with zip/> [<id> ...]

Every archive goes into a new folder of its own, x/<id>/, nothing in it is run. For each mod: its files, the packages of its archives, the records
of its plugins, the functions its Lua hooks and what it searches for, the libraries it brings. Then what it shares with an archive of ~mods, with a
plugin of Plugins.txt, with a file of the installation or with another mod of the batch. Writes batch.json and prints one block a mod.
An asset is told by its chunk id, as in the game, never by its path: a mod cooked in a project of another name ("../../../Misc/Content/...") replaces
the same asset of the game under a path nobody would find. An archive without a table (sounds, texts) is compared by its list of files.
A shared name is a question, not a verdict: who wins and what the player sees is read by a person. Lua that builds names at run time is not seen.
The game folder is read only. Archives are data of strangers: names that leave their folder are refused by 7-Zip and checked again here.
"""
from collections import defaultdict
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import zlib

ROOT = Path(sys.argv[1]).resolve()
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
MODS, DATA = GAME/"OblivionRemastered/Content/Paks/~mods", GAME/"OblivionRemastered/Content/Dev/ObvData/Data"
RETOC, ZIP = "D:/work/ai_sandbox/_tools/retoc-5.8/retoc.exe", "C:/Program Files/7-Zip/7z.exe"
REPAK = "D:/work/ai_sandbox/_tools/repak/repak.exe"
CALLS = ("LoopAsync", "ExecuteWithDelay", "FindAllOf", "FindFirstOf", "ReceiveTick", "RegisterKeyBind", "LoopInGameThreadWithDelay")


def packages(utoc):
    """{chunk id of a package: its path in the archive}. The ids are read from the table itself, retoc only gives the names: it refuses old tables
    (GreenerGrass_P of the pack, version 3), and such an archive once counted as empty."""
    d, table = utoc.read_bytes(), {}
    head, count = struct.unpack_from("<2I", d, 20)
    for i in range(count):
        chunk = d[head + 12 * i:head + 12 * i + 12]
        if chunk[11] == 1:
            table[chunk.hex()] = f"{utoc.stem}: {chunk.hex()}".lower()
    done = subprocess.run([RETOC, "list", "--path", str(utoc)], capture_output=True, text=True, encoding="utf8", errors="replace")
    if done.returncode:
        print("   names not readable:", utoc.name, (done.stderr.strip().splitlines() or [""])[-1].strip())
    for line in done.stdout.splitlines():
        m = re.search(r" ([0-9a-f]{24}) ExportBundleData +(.*)$", line)
        if m and m[1] in table and m[2].strip() != "-":
            table[m[1]] = m[2].rsplit(".", 1)[0].lower()
    return table


def loose(pak):
    """{path from Content down: the same} of a .pak that has no table beside it"""
    text = subprocess.run([REPAK, "list", str(pak)], capture_output=True, text=True, encoding="utf8", errors="replace", check=True).stdout
    names = [x.strip().replace("\\", "/").lower() for x in text.splitlines() if x.strip()]
    return {n.rsplit("content/", 1)[-1]: n for n in names}


def records(d):
    at = 20 + struct.unpack_from("<I", d, 4)[0]
    while at < len(d):
        tag, size = d[at:at + 4], struct.unpack_from("<I", d, at + 4)[0]
        if tag == b"GRUP":
            at += 20
            continue
        flags, form = struct.unpack_from("<II", d, at + 8)
        yield tag.decode("latin1"), form, flags, d[at + 20:at + 20 + size]
        at += 20 + size


def masters(d):
    head, at, out = d[20:20 + struct.unpack_from("<I", d, 4)[0]], 0, []
    while at + 6 <= len(head):
        size = struct.unpack_from("<H", head, at + 4)[0]
        if head[at:at + 4] == b"MAST":
            out.append(head[at + 6:at + 5 + size].decode("latin1").lower())
        at += 6 + size
    return out


def touched(path):
    """{(master file, number): kind} of the records a plugin changes, the count of its new ones and the plain English texts in them."""
    d = path.read_bytes()
    own, change, new, texts = masters(d), {}, 0, 0
    for tag, form, flags, body in records(d):
        if form >> 24 < len(own):
            change[own[form >> 24], form & 0xFFFFFF] = tag
        else:
            new += 1
        body = zlib.decompress(body[4:]) if flags & 0x40000 else body
        texts += sum(1 for m in re.finditer(rb"(?:FULL|DESC|NAM1)..([\x20-\x7e]{3,})", body, re.S) if not m[1].startswith(b"LOC_"))
    return change, new, texts


def cached(name, make):
    file = ROOT/name
    if not file.exists():
        file.write_text(json.dumps(make()), "utf8")
    return json.loads(file.read_text("utf8"))


pack_assets = cached("pack_chunks.json", lambda: {u.relative_to(MODS).as_posix(): packages(u) for u in sorted(MODS.rglob("*.utoc"))} | {
    p.relative_to(MODS).as_posix(): loose(p) for p in sorted(MODS.rglob("*.pak")) if p.stat().st_size > 400})
order = [x.strip() for x in (DATA/"Plugins.txt").read_text("utf8", "replace").splitlines() if x.strip()]
STOCK = {"oblivion.esm", "altarespmain.esp", "altardeluxe.esp"} | {p.name.lower() for p in DATA.glob("DLC*.esp")} | {"knights.esp"}
pack_records = cached("pack_records.json", lambda: {n: [f"{m}:{f:06X}" for m, f in touched(DATA/n)[0]] for n in order if n.lower() not in STOCK})
by_asset, by_record = defaultdict(list), defaultdict(list)
for owner, names in pack_assets.items():
    for n in names:
        by_asset[n].append(owner)
labels = {n: path for names in pack_assets.values() for n, path in names.items()}
for owner, names in pack_records.items():
    for n in names:
        by_record[n].append(owner)

result, only = {}, set(sys.argv[2:])
for archive in sorted((ROOT/"zip").iterdir()):
    found = re.search(r" (\d{2,5}) \S+ 20\d\d-\d\d-\d\dT", archive.name)
    if not found or only and found[1] not in only:
        continue
    number, folder = found[1], ROOT/"x"/found[1]
    if not folder.exists():
        folder.mkdir(parents=True)
        subprocess.run([ZIP, "x", "-y", f"-o{folder}", str(archive)], capture_output=True, check=True)
    files = [p for p in folder.rglob("*") if p.is_file()]
    assert all(folder in p.resolve().parents for p in files), archive.name
    row = dict(name=archive.name.split(f" {number} ")[0], files=len(files), size=sum(p.stat().st_size for p in files), kinds=defaultdict(int), shares={}, same=[], lua={}, new=0, english=0, assets=[], records=[], dll=[], loose=[], names={})
    for p in files:
        row["kinds"][p.suffix.lower()] += 1
        rel = p.relative_to(folder).as_posix()
        at = rel.lower().find("oblivionremastered/")
        if at >= 0 and (GAME/rel[at:]).exists():
            row["same"].append(rel[at:])
        if p.suffix.lower() == ".utoc":
            row["names"] |= packages(p)
        elif p.suffix.lower() == ".pak" and p.stat().st_size > 400:
            row["names"] |= loose(p)
            row["loose"].append(p.name)
        elif p.suffix.lower() in (".esp", ".esm"):
            change, new, texts = touched(p)
            row["records"] += [f"{m}:{f:06X}" for m, f in change]
            row["new"], row["english"] = row["new"] + new, row["english"] + texts
        elif p.suffix.lower() == ".lua":
            text = p.read_text("utf8", "replace")
            calls = {c: len(re.findall(r"\b" + c + r"\b", text)) for c in CALLS}
            row["lua"][p.name] = dict(lines=text.count("\n"), hooks=sorted(set(re.findall(r'RegisterHook\(\s*"([^"]+)"', text)))[:12], **{k: v for k, v in calls.items() if v})
        elif p.suffix.lower() == ".dll":
            row["dll"].append(p.name)
    row["assets"] = sorted(row["names"])
    for table, names in ((by_asset, row["assets"]), (by_record, row["records"])):
        for n in names:
            for owner in table.get(n, ()):
                row["shares"].setdefault(owner, []).append(labels.get(n, n).rsplit("/", 1)[-1])
    result[number] = row
ours = defaultdict(set)
for number, row in result.items():
    for n in (*row["assets"], *row["records"]):
        ours[n].add(number)
for number, row in result.items():
    mates = defaultdict(int)
    for n in (*row["assets"], *row["records"]):
        for other in ours[n] - {number}:
            mates[other] += 1
    row["mates"] = mates
(ROOT/"batch.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), "utf8")
for number, r in result.items():
    print(f"== {number} {r['name']} · {r['files']} files, {r['size'] // 1024} KB · {dict(r['kinds'])}")
    print(f"   packages {len(r['assets'])}, changed records {len(r['records'])}, new {r['new']}, English texts {r['english']}" + (f", paks with files of their own {r['loose']}" if r["loose"] else "") + (f", libraries {r['dll']}" if r["dll"] else ""))
    for owner, names in sorted(r["shares"].items(), key=lambda x: -len(x[1]))[:8]:
        print(f"   shares {len(names)} with {owner}: {', '.join(names[:5])}")
    if r["same"]:
        print("   file is in the game already:", r["same"][:4])
    if r["mates"]:
        print("   shares inside the batch:", dict(r["mates"]))
    for name, x in r["lua"].items():
        if x["hooks"] or len(x) > 2:
            print("   lua", name, x)
