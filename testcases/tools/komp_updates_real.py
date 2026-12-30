"""The real packs in a made-up game folder: komp_updates_real.py <work folder> <old pack> <staged new pack> <new pack folder> [--fixed] [--short | --clean] [--gone v0.4.3]

The old pack may be any published one, 0.4.4 or 0.4.3, its folder needs the files of Full in Russian only. `--gone` leaves releases out of the
feed: do players still update and repair after a release has been deleted? Without the old release itself R0 is skipped. `--short` runs R1 and R2 alone, for a
candidate that differs from a seen one in files the other cases do not ask.

R0  the releases up to the old one: its clean Fixed Vanilla in English, about 205 MB, all from GitHub.
R1  Full in Russian: the old pack is installed from its folder, two settings files are changed by hand, one the new pack has as it was and one it has anew, then the launcher
    updates to the staged pack. Only its own files are fetched, the first one stays, the second one is replaced and its copy lies in repair-backups, as the launcher
    promises. The log says what the look before the download has cost.
R2  one file of the pack is lost that lies in v0.4.4 and one that lies in v0.4.0: «Проверить» fetches both from the real releases on GitHub
    and puts the setting of the pack back, with a copy of the changed one.
R4  The removal after R2. Every file of the pack goes, every stock file comes back, and the run says what is left in the folders of the pack. From the update
    on a file lies among them that no catalogue knows, MARK, the module writes it in the game, KUMM bug 301, case L4. Update and repair have to leave it alone.
R3  Fixed Vanilla in English on a clean game, about 210 MB, everything old comes from the real releases. Skipped when the list takes nothing from the
    releases that are gone, the answer would be the one of the run before.
A whole release, X.Y.0, has manifest.json in place of cumulative.json and takes nothing from an older one. Then R2 asks the new release itself for the two lost files, and R3 fetches the
clean Fixed Vanilla from it alone, whatever `--gone` says. KOMP_UPDATE_LIMIT names the bytes an update may cost, 500 MB without it.
`--clean` runs R5 alone: Full in Russian with the Russian voices on a clean game, the whole 14.3 GB of the release go through the launcher, then the removal. It wants 50 GB of free
space on the drive of the work folder and KOMP_UPDATE_LIMIT above the size of the release.
After each step every file of the game folder is compared with the catalogue by SHA-256. The work folder holds feed.json, the live list of releases.
The new release is served on 127.0.0.1. The original files of the game are copied from the installed game, nothing is written there. The payload of the
old pack is linked, and every one of its files is hashed again at the end. The game must be closed. Work: two to three minutes, 15 GB of names, 2 GB of bytes.
"""
import contextlib
import hashlib
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import tempfile
import threading
import time

from concurrent.futures import ThreadPoolExecutor

from komp247 import live, original, shipping
import komp_updates_install as stand

plain = "--fixed" in sys.argv       # R1 and R2 for Fixed Vanilla in Russian in place of Full
short = "--short" in sys.argv       # R1 and R2 alone
clean = "--clean" in sys.argv       # R5 alone, the whole Full on a clean game
sys.argv = [a for a in sys.argv if a not in ("--fixed", "--short", "--clean")]
work, old_pack, staged, new_pack = (Path(a).resolve() for a in sys.argv[1:5])
if sys.argv[5:] and (sys.argv[5] != "--gone" or not sys.argv[6:]):
    raise SystemExit(__doc__)
absent = set(sys.argv[6:])
whole = (staged / "manifest.json").is_file()
LIST = staged / ("manifest.json" if whole else "cumulative.json")
LIMIT = os.environ.get("KOMP_UPDATE_LIMIT", "499999999")
app = stand.app
asked = []


class Enough(Exception):
    """The short round ends here, the folders are cleaned and the old pack is looked at as after a long one."""


class Own(SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=str(staged))

    def log_message(self, *args):
        pass

    def do_GET(self):
        asked.append(self.path[1:])
        super().do_GET()


def sha(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def number(tag):
    return tuple(map(int, tag.lstrip("v").split(".")))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def catalog(folder):
    return json.loads((folder / "catalog.json").read_bytes())


def items(cat, profile):
    row, = [p for p in cat["profiles"] + cat["voiceVariants"] if (p["id"], p["language"], p["voice"]) == profile]
    return {cat["artifacts"][k]["path"]: cat["artifacts"][k] for k in row["artifacts"]}


def fixture(name, cat, profile, later=None):
    here = root / name
    game = here / "game"
    for rel in ["OblivionRemastered.exe", *cat["requiredFiles"]]:
        (game / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(live / rel, game / rel)
    (game / shipping).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(original, game / shipping)
    # `later`: a stock file the new pack replaces and the old one did not lies in a real game folder too, AltarDeluxe.bsa between 0.4.1 and 0.5.0.
    for path, item in {**(items(later, profile) if later else {}), **items(cat, profile)}.items():
        if item["original"]:
            (game / path).parent.mkdir(parents=True, exist_ok=True)
            # Which edition stands in his game decides where the original lies: behind the file of the pack or still in its place.
            saved = live / ".komp/originals" / path
            shutil.copyfile(saved if saved.exists() else live / path, game / path)
            assert sha(game / path) == item["original"], ("no original in his game", path)
    (game / "personal.sav").write_bytes(b"keep")
    (here / "fixture-only").touch()
    (here / "release.json").write_text(json.dumps(feed), "utf8")
    return here


def go(here, *args, limit=LIMIT, kept=False):
    asked.clear()
    started = time.time()
    done = sp.run([driver, app, root, *args], cwd=here, capture_output=True, timeout=3000 if clean else 600, text=True, encoding="utf8", errors="replace",
                  env=dict(os.environ, **({"KOMP_KEPT": "1"} if kept else {}), KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(here / "state"), KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/",
                           KOMP_TRANSFER_LIMIT=limit, TMP=str(here), TEMP=str(here)))
    assert done.returncode == 0, (done.stdout + done.stderr)[-1500:]
    assert (here / "game/personal.sav").read_bytes() == b"keep"
    offers = [int(n) for n in re.findall(r"proposal (\d+) bytes", done.stdout)]
    return offers, time.time() - started


def equal(here, cat, profile, gone=(), own=None):
    game, want = here / "game", items(cat, profile)
    state = json.loads((game / ".komp/installation.json").read_text("utf-8-sig"))
    assert (state["version"], state["profile"], state["language"], state["voice"]) == (cat["release"], *profile), state["version"]
    with ThreadPoolExecutor(6) as pool:
        got = dict(zip(want, pool.map(lambda p: sha(game / p), want)))
    wrong = [p for p, item in want.items() if got[p] != (sha256(own[p]) if own and p in own else item["sha256"])]
    left = [p for p in gone if p not in want and (game / p).exists()]
    assert not wrong and not left, (wrong[:5], left[:5])
    return len(want)


def lose(here, source, small):
    """Take one file of the pack away from the game and from the store, its piece lies alone in the release `source`, in the new one itself when that is whole."""
    m = json.loads(LIST.read_bytes())
    names = {f["asset"] for f in m["files"] if f.get("asset")} if whole else set(m["sources"][source])
    want = items(new, FULL)
    by_sha = {i["sha256"]: p for p, i in want.items() if not i["original"]}
    there = lambda f: (here / "game" / folder / f["path"]).exists() and (here / "game" / by_sha[f["sha256"]]).exists()  # noqa: E731
    row = min((f for f in m["files"] if f.get("asset") in names and f["sha256"] in by_sha and f["size"] > small and there(f)), key=lambda f: f["size"])
    (here / "game" / by_sha[row["sha256"]]).unlink()
    (here / "game" / folder / row["path"]).unlink()
    return row["size"]


if stand.game_runs():
    raise SystemExit("The game runs, the launcher refuses to install beside it. Try again later.")
old, new = catalog(old_pack), catalog(new_pack)
FULL, PLAIN = ("fixed" if plain else "full", "ru", "SynthVoiceRu"), ("fixed", "en", "original")
EDITION = "Fixed Vanilla in Russian" if plain else "Full in Russian"
MARK = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionGraphics/levels.txt"
folder = new_pack.name
with contextlib.suppress(Enough), tempfile.TemporaryDirectory(dir=work, ignore_cleanup_errors=True) as tmp, ThreadingHTTPServer(("127.0.0.1", 0), Own) as site:
    root = Path(tmp)
    threading.Thread(target=site.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{site.server_port}"
    rows = [dict(name=p.name, size=p.stat().st_size, digest="sha256:" + sha(p), state="uploaded", browser_download_url=f"{url}/{p.name}") for p in staged.iterdir()]
    feed = [dict(tag_name="v" + new["release"], body=staged.with_name(staged.name + ".notes.md").read_text("utf8"), assets=rows)]
    # The live list may hold the new release already, the stand serves its own copy of it.
    public = [r for r in json.loads((work / "feed.json").read_text("utf8")) if r["tag_name"].startswith("v")]
    if missing := absent - {r["tag_name"] for r in public}:
        raise SystemExit(f"--gone names what the live list does not hold: {sorted(missing)}")
    feed += [r for r in public if r["tag_name"] not in absent | {feed[0]["tag_name"]}]
    print("The feed: " + " ".join(r["tag_name"] for r in feed), flush=True)
    driver = root / "trial.exe"
    sp.run([stand.build["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(driver), Path(__file__).with_name("komp040_transfer.cs")], check=True)

    if clean:
        free = shutil.disk_usage(work).free
        assert whole and free > 50e9, ("a whole release and 50 GB of free space", whole, free)
        here = fixture("clean", new, FULL)
        offers, took = go(here, *FULL[:2], "0.0.0", new["release"], folder, "profile", "cold", FULL[2])
        # The server of this stand hears its own requests alone. A piece that came from GitHub, or one that nobody had offered, shows as a sum that differs from the offer.
        assert set(asked) <= {p.name for p in staged.iterdir()}, "a file was asked for that the release does not hold"
        # The list and the catalogue come before the question to the player, his number does not hold them.
        early = {LIST.name} | {f.get("asset") or f["group"] for f in json.loads(LIST.read_bytes())["files"] if f["path"] == "catalog.json"}
        fetched = sum((staged / a).stat().st_size for a in set(asked) - early)
        assert fetched == offers[-1], f"{offers[-1]} bytes were offered and {fetched} came from the new release"
        print(f"PASS R5 clean, {EDITION} with {FULL[2]} · {offers[-1]} bytes offered, {fetched} fetched, {len(set(asked))} files of the new release, "
              f"{equal(here, new, FULL)} files equal the catalogue, {took:.0f} s, free space at the end {shutil.disk_usage(work).free / 1e9:.0f} GB", flush=True)
        _, took = go(here, *FULL[:2], "0.0.0", new["release"], folder, "remove")
        want = items(new, FULL)
        stay = [p for p, item in want.items() if not item["original"] and (here / "game" / p).exists()]
        wrong = [p for p, item in want.items() if item["original"] and sha(here / "game" / p) != item["original"]]
        assert not stay and not wrong, (stay[:5], wrong[:5])
        print(f"PASS R5 removal · {len(want)} files are gone or the game's own again, {took:.0f} s", flush=True)
        site.shutdown()
        raise Enough
    if short:
        print("SKIPPED R0, R3 and R4, the short round", flush=True)
    elif "v" + old["release"] in absent:
        print(f"SKIPPED R0, the release of {old['release']} is gone from the feed", flush=True)
    else:
        here = fixture("today", old, PLAIN)
        (here / "release.json").write_text(json.dumps([r for r in feed if number(r["tag_name"]) <= number(old["release"])]), "utf8")
        offers, took = go(here, *PLAIN[:2], "0.0.0", old["release"], old_pack.name, "profile", "cold", PLAIN[2])
        assert not asked
        print(f"PASS R0 the releases of today, clean {old['release']}, Fixed Vanilla in English · {offers[-1]} bytes, {equal(here, old, PLAIN)} files equal the catalogue, {took:.0f} s", flush=True)

    here = fixture("full", old, FULL, new)
    (here / "old/payload").mkdir(parents=True)
    for p in (old_pack / "payload").iterdir():
        os.link(p, here / "old/payload" / p.name)
    shutil.copyfile(old_pack / "catalog.json", here / "old/catalog.json")
    _, took = go(here, *FULL[:2], old["release"], old["release"], old_pack.name, "old")
    print(f"     {old['release']} stands, {equal(here, old, FULL)} files, {took:.0f} s", flush=True)
    # The launcher keeps a changed settings file as long as the pack has nothing new for it, else it places the new one and lays the changed one into repair-backups.
    before, after = items(old, FULL), items(new, FULL)
    settings = [p for p in before.keys() & after.keys() if p.endswith((".ini", ".toml")) and not before[p]["original"]]
    stays = sorted(p for p in settings if before[p]["sha256"] == after[p]["sha256"])[:1]
    placed = sorted(p for p in settings if before[p]["sha256"] != after[p]["sha256"])[:1]
    assert stays or placed, "no settings file in both packs"
    own = {p: (here / "game" / p).read_bytes() + b"\r\n; changed by the player\r\n" for p in stays + placed}
    for p, body in own.items():
        (here / "game" / p).write_bytes(body)

    def copies():
        return sorted(p.read_bytes() for p in (here / "game/.komp/repair-backups").rglob("*") if p.is_file())
    print(f"     changed by hand: {stays or 'nothing'} has to stay, {placed or 'nothing'} has to be replaced with a copy", flush=True)
    mark = here / "game" / MARK
    mark.parent.mkdir(parents=True, exist_ok=True)      # Fixed Vanilla has no such folder, a file of a player may lie there all the same
    mark.write_bytes(b"2")
    offers, took = go(here, *FULL[:2], old["release"], new["release"], folder, "upgrade", kept=bool(stays))
    assert mark.read_bytes() == b"2", "the update has touched the mark"
    count = equal(here, new, FULL, gone=items(old, FULL), own={p: own[p] for p in stays})
    assert copies() == sorted(own[p] for p in placed), "the changed settings file that was replaced has no copy"
    looks = [line for log in root.rglob("KrinikOblivionLauncher.log") for line in log.read_text("utf-8-sig", errors="replace").splitlines() if "look before" in line]
    print("     " + (max(looks) if looks else "no look before the download in the log"), flush=True)
    assert set(asked) <= {p.name for p in staged.iterdir()}
    if whole:
        # A standalone release can still serve cached files in a mixed ZIP.
        # Count every local GET, including repeats, separately from the proposal.
        manifest = json.loads(LIST.read_bytes())
        catalog_row, = (r for r in manifest["files"] if r["path"] == "catalog.json")
        early = {LIST.name, catalog_row.get("asset") or catalog_row["group"]}
        assert early <= set(asked), ("missing release metadata", asked)
        requests = [p for p in asked if p not in early]
        payload_bytes = sum((staged / p).stat().st_size for p in requests)
        metadata_bytes = sum((staged / p).stat().st_size for p in asked if p in early)
        print(f"     R1 GETs: {len(requests)} payload requests, {payload_bytes} bytes plus {metadata_bytes} metadata bytes", flush=True)
        assert payload_bytes == offers[-1], ("offered vs requested", offers, payload_bytes, requests)
    print(f"PASS R1 {old['release']} to {new['release']}, {EDITION} · {offers[-1]} bytes offered, {len(set(asked))} files of the new release, "
          f"{count} files equal the catalogue, {took:.0f} s", flush=True)

    lost = lose(here, "v0.4.4", 1_100_000) + lose(here, "v0.4.0", 1_100_000)
    offers, took = go(here, *FULL[:2], old["release"], new["release"], folder, "profile", "verify", FULL[2])
    fetched = {a for a in asked if not a.endswith(".json")}
    assert offers[-1] == lost and len(fetched) == (2 if whole else 0), (offers, lost, asked)
    assert copies() == sorted(own.values()), "a changed settings file has no copy"
    print(f"PASS R2 repair {'from the new release alone' if whole else 'from GitHub'} · {lost} bytes{'' if whole else ' from v0.4.4 and v0.4.0'}, {equal(here, new, FULL)} files equal the catalogue, {took:.0f} s", flush=True)
    assert mark.read_bytes() == b"2", "the repair has touched the mark"
    if short:
        site.shutdown()
        raise Enough

    _, took = go(here, *FULL[:2], old["release"], new["release"], folder, "remove")
    want = items(new, FULL)
    stay = [p for p, item in want.items() if not item["original"] and (here / "game" / p).exists()]
    wrong = [p for p, item in want.items() if item["original"] and sha(here / "game" / p) != item["original"]]
    assert not stay and not wrong, (stay[:5], wrong[:5])
    parents = {(here / "game" / p).parent for p in want if "/ue4ss/" in p or "/MSPR/" in p}
    left = sorted(p.relative_to(here / "game").as_posix() for d in parents if d.exists() for p in d.iterdir() if p.is_file())
    print(f"PASS R4 removal · {len(want)} files are gone or the game's own again, the mark of the module {'STAYS' if mark.exists() else 'is gone'}, "
          f"left beside it: {left or 'nothing'}, {took:.0f} s", flush=True)

    sources = {} if whole else json.loads(LIST.read_bytes())["sources"]
    if not whole and absent and not absent & set(sources):
        print(f"SKIPPED R3, the new list takes no file from {', '.join(sorted(absent))}, only from {', '.join(sorted(sources))}. The run without --gone has it", flush=True)
    else:
        here = fixture("plain", new, PLAIN)
        offers, took = go(here, *PLAIN[:2], "0.0.0", new["release"], folder, "profile", "cold", PLAIN[2])
        print(f"PASS R3 clean, Fixed Vanilla in English · {offers[-1]} bytes, of them {sum((staged / a).stat().st_size for a in set(asked))} from the new release, "
              f"{equal(here, new, PLAIN)} files equal the catalogue, {took:.0f} s", flush=True)
    site.shutdown()
with ThreadPoolExecutor(6) as pool:
    payload = list((old_pack / "payload").iterdir())
    changed = [p.name for p, digest in zip(payload, pool.map(sha, payload)) if p.name != digest]
assert not changed, changed[:5]
print(f"the folder of {old['release']} is untouched, {len(payload)} files")
