"""Install, update, repair and break a pack that is assembled from pieces: komp_updates_install.py [the beginning of the case names]

Seven small packs, 0.4.0 to 0.5.1, are made by the real publisher tools and served on 127.0.0.1. The built launcher of KOMP_LAUNCHER_TREE installs
them by its own methods into throwaway folders, without a window. 0.4.0 and 0.5.0 are full releases, 0.4.2 to 0.4.4 hang on 0.4.0 by format 2 as the published ones
do, 0.4.5 and 0.5.1 are made of pieces. What a run may ask the server for is computed here from the catalogues, not taken from the launcher.
Cases U1 to U5, U7, U8 and P2 to P5 of plan 179. The launcher refuses while the game runs, so then only the cases of the
publisher run, «komp_updates_install.py P». Exit 1 when a case fails.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import random
import runpy
import subprocess as sp
import sys
import tempfile
import threading
import time

K = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_launcher_tree import REPO, SRC  # noqa: E402

sys.path.insert(0, str(REPO / "pack"))
import cumulative  # noqa: E402
import make_manifest  # noqa: E402
import pieces  # noqa: E402

only = sys.argv[1] if __name__ == "__main__" and len(sys.argv) > 1 else ""
build = runpy.run_path(str(SRC / "build.py"))
app = SRC / "bin" / f"KrinikOblivionLauncher_{build['version']()}.exe"
OLD = K / ".work/updates/exe/0.5.4/KrinikOblivionLauncher_0.5.4.exe"      # the published file, gh release download launcher-v0.5.4
CUT = 2_000_000                                     # a file above it goes up in parts, on GitHub this is 1.99 GB
make_manifest.PART = pieces.PART = CUT
pieces.WORTH = 1                                    # the packs of the stand are small, the threshold has a case of its own
DATA = "OblivionRemastered/Content/Dev/ObvData/Data/"
SHIP = "OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
VOICES = ("original", "SynthVoiceRu")
PROFILES = [(e, l, v) for e in ("fixed", "full") for l in ("en", "ru") for v in VOICES]
VERSIONS = ("0.4.0", "0.4.2", "0.4.3", "0.4.4", "0.4.5", "0.5.0", "0.5.1")
digest = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
fp = digest(b"game")
NOTES = f"<!-- krinik-game: 1.512.105.0 sha256:{fp} -->\n<!-- krinik-voice: independent -->\n\nText\n"


def blob(name, size):
    return random.Random(name).randbytes(size)


BIG = {n: blob(n, s) for n, s in {"world": 1_200_000, "voice-en": 1_100_000, "voice-ru-old": 1_300_000, "voice-ru-new": 4_500_000,
                                  "mod-new": 1_150_000, "mod-050": 1_250_000}.items()}


def contents(version, edition, language, voice):
    """What a player of this variant has in the game folder, written down apart from the publisher."""
    n = tuple(map(int, version.split(".")))
    files = {"marks.ini": blob("settings that never change", 700), "hook.dll": blob("a library", 900),
             "tuning.ini": blob("settings " + ("new" if n >= (0, 4, 5) else "old"), 800),
             "world": BIG["world"], "small-common": blob("common", 5000), "text": blob(f"text {language} {'new' if n >= (0, 4, 4) else 'old'}", 5000),
             "returns": blob("changed" if n == (0, 4, 3) else "as in the first", 5000),
             "voice": BIG["voice-en"] if voice == "original" else BIG["voice-ru-new" if n >= (0, 4, 3) else "voice-ru-old"]}
    if edition == "full":
        files["small-full"] = blob("full only", 5000)
        if n >= (0, 4, 5):
            files["mod"] = BIG["mod-new"]
    if n == (0, 4, 3):
        files["retired"] = blob("only in 0.4.3", 5000)
    if n >= (0, 4, 2):
        files["since-042"] = blob("stays since 0.4.2", 5000)
    if n >= (0, 4, 5):
        files["news-045"] = blob("new in 0.4.5", 5000)
    if n >= (0, 5, 0):
        files["epoch"] = BIG["mod-050"]
    if n >= (0, 5, 1):
        files["news-051"] = blob("new in 0.5.1", 5000)
    return files


def place(name):
    return name if "." in name else name + ".txt"


root = url = driver = None
objects, logs, faults, releases, lists, feeds = {}, {}, {}, {}, {}, {}


def inventory(version):
    return f"{version}/" + ("manifest.json" if version.endswith(".0") else "cumulative.json")


def publish(version):
    folder = root / "made" / version
    pack = folder / ("Krinik_Oblivion_Mod_Pack_" + version.replace(".", "_"))
    (pack / "payload").mkdir(parents=True)
    rows, artifacts = [], {}
    for e, l, v in PROFILES:
        keys = []
        for name, value in contents(version, e, l, v).items():
            sha = digest(value)
            (pack / "payload" / sha).write_bytes(value)
            keys.append(f"{name}-{sha}")
            artifacts[keys[-1]] = dict(path=DATA + place(name), size=len(value), sha256=sha, source="payload/" + sha)
        rows.append(dict(id=e, language=l, voice=v, launch="OblivionRemastered.exe", artifacts=keys))
    paired = [p for p in rows if (p["language"] == "ru") == (p["voice"] == VOICES[1])]
    (pack / "catalog.json").write_text(json.dumps(dict(release=version, gameVersion="1.512.105.0", executableSha256=fp, artifacts=artifacts,
                                                       profiles=paired, voiceVariants=[p for p in rows if p not in paired])), "utf8")
    notes, out = folder / "notes.md", folder / "patch"
    notes.write_text(NOTES, "utf8")
    if version in ("0.4.5", "0.5.1"):
        (folder / "feed.json").write_text(json.dumps(feed_of("make", VERSIONS[:VERSIONS.index(version)])), "utf8")
        pieces.stage(pack, out, version, notes, pieces.Shelves(folder / "feed.json", root / "cache"))
    else:
        base = None if version.endswith(".0") else root / "made/0.4.0/patch"
        cmd = [sys.executable, "-B", "-I", REPO / "pack/make_manifest.py", pack, "--version", version, "--tag", "v" + version, "--out", folder / "full",
               "--part-size", str(CUT)] + (["--previous", base / "manifest.json"] if base else [])
        sp.run(cmd, check=True, stdout=sp.DEVNULL)
        cumulative.stage(folder / "full", base, out, notes)
    for f in out.iterdir():
        objects[f"{version}/{f.name}"] = f.read_bytes()
    releases[version] = (folder / "patch.notes.md").read_text("utf8")
    lists[version] = json.loads(objects[inventory(version)])


def feed_of(run, versions):
    """The list of releases with addresses of its own for every run, so that runs side by side keep separate logs."""
    return [dict(tag_name="v" + v, body=releases[v],
                 assets=[dict(name=k.split("/")[1], size=len(b), digest="sha256:" + digest(b), state="uploaded", browser_download_url=f"{url}/{run}/{k}")
                         for k, b in objects.items() if k.startswith(v + "/")]) for v in reversed(versions)]


class Site(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *args):
        pass

    def do_GET(self):
        run, _, key = self.path[1:].partition("/")
        if key == "releases":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(json.dumps(feeds[run]).encode())
            return
        start = int((self.headers.get("Range") or "bytes=0-")[6:].rstrip("-"))
        logs.setdefault(run, []).append((key, start))
        value, fault = objects[key], faults.get((run, key))
        if fault and fault[1] > 0:
            fault[1] -= 1
        else:
            fault = None
        self.send_response(206 if start else 200)
        if start:
            self.send_header("Content-Range", f"bytes {start}-{len(value) - 1}/{len(value)}")
        self.send_header("Content-Length", str(len(value) - start))
        self.end_headers()
        body = value[start:]
        if fault and fault[0] == "cut":
            body = body[:len(body) // 2]
        elif fault and fault[0] == "corrupt":
            body = bytes(len(body))
        self.wfile.write(body)


class Player:
    """One throwaway game folder and the launcher over it."""

    def __init__(self, name):
        self.run = "".join(c if c.isalnum() else "-" for c in name)
        self.here = root / digest(name.encode())[:6]          # short: the pieces have names of 80 letters and Windows stops at 260
        self.game = self.here / "game"
        for rel in (SHIP, "OblivionRemastered.exe"):
            (self.game / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.game / rel).write_bytes(b"game")
        (self.game / DATA).mkdir(parents=True)
        (self.game / "personal.sav").write_bytes(b"keep")
        (self.here / "fixture-only").touch()

    def go(self, version, profile, mode, before="0.0.0", versions=None, change=None, exe=None, kept=False):
        """Returns (exit code, what it printed, the requests as {release/file: [offsets]})."""
        feed = feed_of(self.run, versions or VERSIONS[:VERSIONS.index(version) + 1])
        if change:
            feed = change(feed)
        (self.here / "release.json").write_text(json.dumps(feed), "utf8")
        logs[self.run] = []
        e, l, v = profile
        args = [driver, exe or app, root, e, l, before, version, "Krinik_Oblivion_Mod_Pack_" + version.replace(".", "_")]
        args += [mode] if mode in ("upgrade", "interrupted", "remove", "refuse-file") else ["profile", mode, v]
        done = sp.run(args, cwd=self.here, capture_output=True, timeout=90, text=True, encoding="utf8", errors="replace",
                      env=dict(os.environ, **({"KOMP_KEPT": "1"} if kept else {}), KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(self.here / "state"), KRINIK_LAUNCHER_FEED=url,
                               TMP=str(self.here), TEMP=str(self.here)))
        asked = {}
        for key, start in logs[self.run]:
            asked.setdefault(key, []).append(start)
        assert (self.game / "personal.sav").read_bytes() == b"keep"
        return done.returncode, done.stdout + done.stderr, asked

    def state(self):
        file = self.game / ".komp/installation.json"
        return json.loads(file.read_text("utf-8-sig")) if file.exists() else None

    def files(self):
        return {p.name.removesuffix(".txt"): p.read_bytes() for p in (self.game / DATA).iterdir()}

    def edit(self, name, body=b"; my own value"):
        (self.game / DATA / place(name)).write_bytes(body)
        return body

    def copies(self):
        top = self.game / ".komp/repair-backups"
        return sorted((p.name, p.read_bytes()) for p in top.rglob("*") if p.is_file())

    def tree(self):
        """Everything the player would notice: the game folder without the launcher's own store of downloads and its list of hashes."""
        return {str(p.relative_to(self.game)): digest(p.read_bytes()) for p in self.game.rglob("*")
                if p.is_file() and "downloads" not in p.parts and p.name != ".krinik_hashes.tsv" and ".staging" not in str(p)}

    def is_on(self, version, profile, **own):
        s = self.state()
        assert s and (s["version"], s["profile"], s["language"], s["voice"]) == (version, *profile), s
        got, want = self.files(), {**contents(version, *profile), **{k.replace("_", "."): v for k, v in own.items()}}
        assert got == want, (sorted(got), sorted(want), [n for n in want if got.get(n) != want[n]])


def expected(version, profile, have=()):
    """The files a player lacks → the units that bring them, each from the release that must serve it."""
    m = lists[version]
    source = {n: t[1:] for t, names in pieces.sources_of(m).items() for n in names}
    have = {digest(b) for b in have}
    need = {digest(b) for b in contents(version, *profile).values()} - have
    result = {inventory(version)}
    for f in m["files"]:
        if f["path"] == "catalog.json" or f["sha256"] in need:
            for name in [p["asset"] for p in f["parts"]] if "parts" in f else [f.get("asset") or f["group"]]:
                result.add(f"{source.get(name, version)}/{name}")
    return result


def good(result, player, version, profile, have=()):
    code, said, asked = result
    assert code == 0, said[-900:]
    player.is_on(version, profile)
    want = expected(version, profile, have)
    assert set(asked) == want, ("asked", sorted(set(asked) - want), "not asked", sorted(want - set(asked)))
    assert all(len(v) == 1 for v in asked.values()), asked
    return f"{len(asked)} files from {', '.join(sorted({k.split('/')[0] for k in asked}))}"


cases = {}


def case(name):
    def keep(action):
        cases[name] = lambda: action(Player(name))
        return action
    return keep


def held(version, profile):
    return contents(version, *profile).values()


for number, profile in enumerate(PROFILES):
    for version in ("0.4.5", "0.5.0", "0.5.1"):
        def clean(player, version=version, profile=profile):
            return good(player.go(version, profile, "cold"), player, version, profile)
        case(f"U1 clean {version} {' '.join(profile)}")(clean)

for old in ("0.4.0", "0.4.2", "0.4.3", "0.4.4"):
    for profile in (PROFILES[0], PROFILES[3], PROFILES[4], PROFILES[7]):
        def update(player, old=old, profile=profile):
            good(player.go(old, profile, "cold"), player, old, profile)
            return good(player.go("0.4.5", profile, "upgrade", old), player, "0.4.5", profile, held(old, profile))
        case(f"U2 {old} to 0.4.5 {' '.join(profile)}")(update)
for old in ("0.4.0", "0.4.4", "0.4.5"):
    def leap(player, old=old, profile=PROFILES[7]):
        good(player.go(old, profile, "cold"), player, old, profile)
        good(player.go("0.5.0", profile, "upgrade", old), player, "0.5.0", profile, held(old, profile))
        return good(player.go("0.5.1", profile, "upgrade", "0.5.0"), player, "0.5.1", profile, held("0.5.0", profile))
    case(f"U2 {old} to 0.5.0 to 0.5.1")(leap)


@case("U14 every release before 0.5.0 is deleted")
def swept(player, profile=PROFILES[7]):
    good(player.go("0.4.5", profile, "cold"), player, "0.4.5", profile)
    left = VERSIONS[VERSIONS.index("0.5.0"):]
    update = good(player.go("0.5.1", profile, "upgrade", "0.4.5", versions=left), player, "0.5.1", profile, held("0.4.5", profile))
    fresh = Player("U14 fresh")
    return f"update {update}, clean {good(fresh.go('0.5.1', profile, 'cold', versions=left), fresh, '0.5.1', profile)}"


@case("U2 step by step 0.4.0 0.4.3 0.4.5 0.5.0 0.5.1")
def steps(player, profile=PROFILES[7]):
    good(player.go("0.4.0", profile, "cold"), player, "0.4.0", profile)
    code, said, _ = player.go("0.4.3", profile, "upgrade", "0.4.0")
    assert code == 0, said[-900:]
    for before, version in (("0.4.3", "0.4.5"), ("0.4.5", "0.5.0"), ("0.5.0", "0.5.1")):
        code, said, asked = player.go(version, profile, "upgrade", before)
        assert code == 0, said[-900:]
        player.is_on(version, profile)
    return f"last step {len(asked)} files"


def repair(player, victim, source, profile=PROFILES[7]):
    good(player.go("0.4.5", profile, "cold"), player, "0.4.5", profile)
    value = contents("0.4.5", *profile)[victim]
    (player.game / DATA / (victim + ".txt")).unlink()
    (player.game / "Krinik_Oblivion_Mod_Pack_0_4_5/payload" / digest(value)).unlink()
    code, said, asked = player.go("0.4.5", profile, "verify")
    assert code == 0, said[-900:]
    player.is_on("0.4.5", profile)
    asked = [k for k in asked if not k.endswith(".json")]
    assert asked and {k.split("/")[0] for k in asked} == {source}, asked
    code, said, again = player.go("0.4.5", profile, "verify")
    assert code == 0 and not [k for k in again if not k.endswith(".json")], (said[-300:], again)
    return f"{len(asked)} files from {source}"


for victim, source in (("world", "0.4.0"), ("voice", "0.4.4"), ("mod", "0.4.5")):
    case(f"U3 repair {victim}")(lambda player, victim=victim, source=source: repair(player, victim, source))


def piece_of(version, value):
    """The first unit that brings these bytes in the list of the version, as release/file."""
    m = lists[version]
    source = {n: t[1:] for t, names in pieces.sources_of(m).items() for n in names}
    entry = next(f for f in m["files"] if f["sha256"] == digest(value))
    name = entry["parts"][0]["asset"] if "parts" in entry else entry.get("asset") or entry["group"]
    return f"{source.get(name, version)}/{name}"


@case("U4 cut in the middle of an older release, then retry")
def cut(player, profile=("full", "en", "original"), last=("full", "ru", "SynthVoiceRu")):
    good(player.go("0.4.0", last, "cold"), player, "0.4.0", last)
    voice = piece_of("0.4.5", BIG["voice-ru-new"])
    assert voice.startswith("0.4.4/"), voice
    faults[player.run, voice] = ["cut", 1]
    code, said, asked = player.go("0.4.5", last, "interrupted", "0.4.0")
    assert code == 0, said[-900:]
    assert "old install on dropped connection" in said
    player.is_on("0.4.5", last)
    size = len(objects[voice])
    assert asked[voice] == [0, size // 2], asked[voice]
    assert all(len(v) == 1 for k, v in asked.items() if k != voice and not k.endswith(".json")), asked
    return f"{voice[:30]} went on from byte {size // 2}"


@case("U7 wrong bytes under the right digest, then the right ones")
def wrong(player, profile=PROFILES[7]):
    good(player.go("0.4.4", profile, "cold"), player, "0.4.4", profile)
    before, mod = player.tree(), piece_of("0.4.5", BIG["mod-new"])
    faults[player.run, mod] = ["corrupt", 99]
    code, said, asked = player.go("0.4.5", profile, "upgrade", "0.4.4")
    assert code != 0 and len(asked[mod]) == 2, (asked, said[-300:])
    player.is_on("0.4.4", profile)
    after = player.tree()
    assert {k: after.get(k) for k in before} == before, [k for k in before if after.get(k) != before[k]]
    del faults[player.run, mod]
    code, said, asked = player.go("0.4.5", profile, "upgrade", "0.4.4")
    assert code == 0, said[-900:]
    player.is_on("0.4.5", profile)
    return "refused after two tries, the old pack stayed, the retry installed"


def missing(player, how, profile=PROFILES[7]):
    good(player.go("0.4.0", profile, "cold"), player, "0.4.0", profile)
    before = player.tree()
    code, said, asked = player.go("0.4.5", profile, "upgrade", "0.4.0", change=how)
    assert code != 0 and "0.4.4" in said, said[-400:]
    assert set(asked) <= {"0.4.5/cumulative.json"}, asked
    player.is_on("0.4.0", profile)
    after = player.tree()
    assert {k: after.get(k) for k in before} == before
    code, said, _ = player.go("0.4.5", profile, "upgrade", "0.4.0")
    assert code == 0, said[-900:]
    player.is_on("0.4.5", profile)
    return "refused before any piece, the retry installed"


def without_file(feed):
    name = piece_of("0.4.5", BIG["voice-ru-new"]).split("/")[1]
    return [dict(r, assets=[a for a in r["assets"] if a["name"] != name]) if r["tag_name"] == "v0.4.4" else r for r in feed]


case("U5 the source release is gone")(lambda p: missing(p, lambda feed: [r for r in feed if r["tag_name"] != "v0.4.4"]))
case("U5 the source release is a draft")(lambda p: missing(p, lambda feed: [dict(r, draft=r["tag_name"] == "v0.4.4") for r in feed]))
case("U5 the source release lacks one file")(lambda p: missing(p, without_file))


@case("U8 language, voice and edition after the installation")
def switch(player, first=PROFILES[0]):
    good(player.go("0.4.5", first, "cold"), player, "0.4.5", first)
    have, said_all = [*held("0.4.5", first)], []
    for profile in (("fixed", "en", "SynthVoiceRu"), ("fixed", "ru", "SynthVoiceRu"), ("full", "ru", "SynthVoiceRu"), ("full", "en", "original")):
        code, said, asked = player.go("0.4.5", profile, "switch")
        assert code == 0, said[-900:]
        player.is_on("0.4.5", profile)
        want = {k for k in expected("0.4.5", profile, have) if not k.endswith(".json")}
        got = {k for k in asked if not k.endswith(".json")}
        catalog = {k for k in want if k.startswith("0.4.5/small-")}
        assert want - catalog <= got <= want, (profile, sorted(got), sorted(want))
        have += held("0.4.5", profile)
        said_all.append(str(len(got)))
    code, said, asked = player.go("0.4.5", first, "offline")
    assert code == 0 and not asked, (said[-500:], asked)
    player.is_on("0.4.5", first)
    return "files fetched per change " + ", ".join(said_all) + ", back without the network"


# Bug 283. The player has changed settings, or another program a library.
FULL = PROFILES[7]


@case("U20 a setting the new version has unchanged stays")
def stays(player):
    good(player.go("0.4.4", FULL, "cold"), player, "0.4.4", FULL)
    mine = player.edit("marks.ini")
    code, said, asked = player.go("0.4.5", FULL, "upgrade", "0.4.4", kept=True)
    assert code == 0 and "puts aside" not in said, said[-900:]
    player.is_on("0.4.5", FULL, marks_ini=mine)
    assert set(asked) == expected("0.4.5", FULL, held("0.4.4", FULL)) and not player.copies(), sorted(asked)
    code, said, _ = player.go("0.5.0", FULL, "upgrade", "0.4.5", kept=True)
    assert code == 0, said[-900:]
    player.is_on("0.5.0", FULL, marks_ini=mine)
    code, said, _ = player.go("0.5.0", FULL, "verify")
    assert code == 0 and player.copies() == [("marks.ini", mine)], said[-600:]
    player.is_on("0.5.0", FULL)
    return "two updates keep it, the download is the same, «Проверить» puts the file of the pack back"


@case("U21 a setting the new version changes is put aside")
def aside(player):
    good(player.go("0.4.4", FULL, "cold"), player, "0.4.4", FULL)
    mine = player.edit("tuning.ini")
    code, said, _ = player.go("0.4.5", FULL, "upgrade", "0.4.4")
    assert code == 0 and "puts aside " + DATA + "tuning.ini" in said, said[-900:]
    assert said.index("proposal") < said.index("puts aside"), said          # known to the question
    player.is_on("0.4.5", FULL)
    assert player.copies() == [("tuning.ini", mine)]
    return "named before the download, the copy is there, the new file is in the game"


def bookkeeping(version):
    """What the launcher has to fetch before it can know the files: the list and the piece with the catalogue."""
    m = lists[version]
    source = {n: t[1:] for t, names in pieces.sources_of(m).items() for n in names}
    entry = next(f for f in m["files"] if f["path"] == "catalog.json")
    name = entry.get("asset") or entry["group"]
    return {inventory(version), f"{source.get(name, version)}/{name}"}


@case("U22 a changed library refuses before the download")
def early(player):
    good(player.go("0.4.4", FULL, "cold"), player, "0.4.4", FULL)
    mine = player.edit("hook.dll", b"patched")
    before = player.tree()
    code, said, asked = player.go("0.4.5", FULL, "refuse-file", "0.4.4")
    assert code == 0 and "hook.dll" in said and ("«Проверить»" in said or "«Verify»" in said), said[-900:]
    assert "proposal" not in said and set(asked) <= bookkeeping("0.4.5"), (sorted(asked), said[-300:])
    assert player.tree() == before
    code, said, asked = player.go("0.4.4", ("fixed", "ru", "SynthVoiceRu"), "reject", versions=VERSIONS[:5])
    assert code == 0 and "hook.dll" in said and "proposal" not in said and not asked, (said[-600:], asked)
    assert player.tree() == before
    code, said, _ = player.go("0.4.4", FULL, "verify", versions=VERSIONS[:5])
    assert code == 0 and player.copies() == [("hook.dll", mine)], said[-600:]
    code, said, _ = player.go("0.4.5", FULL, "upgrade", "0.4.4")
    assert code == 0, said[-900:]
    player.is_on("0.4.5", FULL)
    return "no question and no piece asked for, update and change of edition alike, after «Проверить» it goes through"


@case("U23 changed settings, the connection breaks, retry")
def broken(player):
    good(player.go("0.4.0", FULL, "cold"), player, "0.4.0", FULL)
    marks, tuning = player.edit("marks.ini"), player.edit("tuning.ini", b"other")
    voice = piece_of("0.4.5", BIG["voice-ru-new"])
    faults[player.run, voice] = ["cut", 1]
    code, said, _ = player.go("0.4.5", FULL, "interrupted", "0.4.0", kept=True)
    assert code == 0 and "old install on dropped connection" in said, said[-900:]
    player.is_on("0.4.5", FULL, marks_ini=marks)
    assert player.copies() == [("tuning.ini", tuning)]
    return "one stays, one is put aside, once"


@case("U24 changed settings, then language, voice and edition")
def variants(player):
    good(player.go("0.4.5", FULL, "cold"), player, "0.4.5", FULL)
    marks, tuning = player.edit("marks.ini"), player.edit("tuning.ini", b"other")
    for profile in (("full", "en", "original"), ("fixed", "en", "original"), FULL):
        code, said, _ = player.go("0.4.5", profile, "switch")
        assert code == 0 and "puts aside" not in said, said[-900:]
        player.is_on("0.4.5", profile, marks_ini=marks, tuning_ini=tuning)
    code, said, _ = player.go("0.4.5", FULL, "remove")
    assert code == 0 and player.state() is None and not player.files(), said[-500:]
    assert player.copies() == [("marks.ini", marks), ("tuning.ini", tuning)]
    return "three changes keep both, the removal saves both"


@case("U13 a published old launcher over the new pack")
def older(player, profile=PROFILES[0]):
    good(player.go("0.4.5", profile, "cold"), player, "0.4.5", profile)
    before = player.tree()
    code, said, asked = player.go("0.4.5", ("fixed", "en", "SynthVoiceRu"), "switch", exe=OLD)
    assert code != 0 and not asked, (said[-500:], asked)
    after = player.tree()
    assert after == before, sorted(k for k in before.keys() | after.keys() if after.get(k) != before.get(k))
    player.is_on("0.4.5", profile)
    code, said, asked = player.go("0.4.5", profile, "offline", exe=OLD)
    assert code == 0 and not asked, said[-500:]
    other = ("fixed", "en", "SynthVoiceRu")
    code, said, asked = player.go("0.4.5", other, "switch")
    assert code == 0, said[-500:]
    player.is_on("0.4.5", other)
    voices = {k for k in expected("0.4.5", other, held("0.4.5", profile)) if k.startswith("0.4.4/")}
    assert voices and voices <= set(asked), asked           # the list and the catalogue are kept from the installation
    return "cannot fetch other voices and changes nothing, the new launcher then does it"


@case("N1 removal leaves the clean game")
def removal(player, profile=PROFILES[7]):
    before = player.tree()
    good(player.go("0.4.5", profile, "cold"), player, "0.4.5", profile)
    code, said, asked = player.go("0.4.5", profile, "remove")
    assert code == 0 and not asked and player.state() is None and not player.files(), said[-500:]
    after = player.tree()
    assert {k: after.get(k) for k in before} == before
    return "no pack file in the game folder"


def staged(player, change=None, feed=None, version="0.4.5", notes=NOTES, name=None):
    """The publisher over a copy of the pack 0.4.5, as its own process. Returns (exit code, output, folder)."""
    source = next((root / "made/0.4.5").glob("Krinik_*"))
    pack = player.here / (name or source.name)
    (pack / "payload").mkdir(parents=True)
    for p in source.rglob("*"):
        if p.is_file():
            (pack / p.relative_to(source)).write_bytes(p.read_bytes())
    if change:
        change(pack)
    (player.here / "feed.json").write_text(json.dumps(feed if feed is not None else feed_of(player.run, VERSIONS[:4])), "utf8")
    (player.here / "notes.md").write_text(notes, "utf8")
    done = sp.run([sys.executable, "-B", "-I", "-X", "utf8", REPO / "pack/pieces.py", "stage", pack, player.here / "out", "--version", version,
                   "--notes", player.here / "notes.md", "--feed", player.here / "feed.json"], capture_output=True, text=True, encoding="utf8", timeout=90)
    return done.returncode, done.stdout + done.stderr, player.here / "out"


def refuses(player, reason, **how):
    code, said, out = staged(player, **how)
    assert code and reason in said, said[-600:]
    assert not out.exists() and not out.with_name("out.notes.md").exists(), "something was written"
    return reason


def spoil(pack):
    file = max((pack / "payload").iterdir(), key=lambda p: p.stat().st_size)
    file.write_bytes(bytes(file.stat().st_size))


case("P2 a file outside the catalogue")(lambda p: refuses(p, "Not in the catalogue", change=lambda d: (d / "payload/extra").write_bytes(b"x")))
case("P2 a payload with other bytes")(lambda p: refuses(p, "Missing or mismatched catalog payload", change=spoil))
case("P2 a folder of another version")(lambda p: refuses(p, "is not the pack", version="0.4.6"))
case("P2 a full release")(lambda p: refuses(p, "is a full release", version="0.5.0"))
case("P2 a version that is public")(lambda p: refuses(p, "public already", feed=feed_of(p.run, VERSIONS[:5])))
case("P2 a text without the marks")(lambda p: refuses(p, "does not begin with the marks", notes="Text"))


@case("P2 the folder exists")
def exists(player):
    (player.here / "out").mkdir()
    code, said, out = staged(player)
    assert code and "Choose a new folder" in said and not list(out.iterdir()), said[-400:]
    return "Choose a new folder"


@case("P4 a trifle goes up again, a source worth its place is named")
def worth(player):
    code, said, out = staged(player)
    assert code == 0, said[-600:]
    m = json.loads((out / "cumulative.json").read_bytes())
    assert m["sources"] == {} and len(list(out.iterdir())) == len(cumulative.units(m)) + 1, m["sources"].keys()
    return "no release of the stand saves 16 MB, everything lies in the release itself"


@case("P5 check before and after the publication")
def look(player):
    out = root / "made/0.4.5/patch"

    def ask(feed):
        (player.here / "feed.json").write_text(json.dumps(feed), "utf8")
        done = sp.run([sys.executable, "-B", "-I", "-X", "utf8", REPO / "pack/pieces.py", "check", out, "--feed", player.here / "feed.json"],
                      capture_output=True, text=True, encoding="utf8", timeout=60)
        return done.returncode, done.stdout + done.stderr
    before, after = feed_of(player.run, VERSIONS[:4]), feed_of(player.run, VERSIONS[:5])
    assert ask(before)[0] == 0 and ask(after)[0] == 0, (ask(before), ask(after))
    code, said = ask(without_file(before))
    assert code == 1 and "does not lie in v0.4.4" in said, said
    code, said = ask([dict(r, assets=r["assets"][1:]) if r["tag_name"] == "v0.4.5" else r for r in after])
    assert code == 1 and "its files differ" in said, said
    return "clean twice, a missing source file and a half upload are named"


@case("P3 which releases are needed")
def held_by(player):
    (player.here / "feed.json").write_text(json.dumps(feed_of(player.run, VERSIONS[:5])), "utf8")
    done = sp.run([sys.executable, "-B", "-I", "-X", "utf8", REPO / "pack/pieces.py", "needed", "--feed", player.here / "feed.json"],
                  capture_output=True, text=True, encoding="utf8", timeout=60)
    rows = {line.split()[0]: line.split(": ", 1)[1] for line in done.stdout.splitlines()}
    assert done.returncode == 0 and len(rows) == 5, done.stdout + done.stderr
    assert all(f"v{v} takes pieces from it" in rows["v0.4.0"] for v in ("0.4.2", "0.4.3", "0.4.4", "0.4.5")), rows
    assert rows["v0.4.2"] == rows["v0.4.3"] == "no other release needs it", rows
    assert "v0.4.5 takes pieces from it" in rows["v0.4.4"] and "launchers 0.5.0 to 0.5.4" in rows["v0.4.4"], rows
    assert rows["v0.4.5"] == "the newest pack for launchers from 0.5.5", rows
    return "0.4.0 and 0.4.4 are held, 0.4.2 and 0.4.3 are free"


def one(name):
    started = time.time()
    try:
        return name, True, cases[name](), time.time() - started
    except Exception as error:  # noqa: BLE001 - every failure is printed with its case
        return name, False, f"{type(error).__name__}: {str(error)[:900]}", time.time() - started


def game_runs():
    return "OblivionRemastered" in sp.run(["tasklist"], capture_output=True).stdout.decode("latin1")


@contextmanager
def opened():
    """The packs are made, the site answers, everything goes away at the end."""
    global root, url, driver
    place = K / ".work/updates"
    place.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=place, ignore_cleanup_errors=True) as tmp, ThreadingHTTPServer(("127.0.0.1", 0), Site) as site:
        root, url, driver = Path(tmp), f"http://127.0.0.1:{site.server_port}", Path(tmp) / "trial.exe"
        threading.Thread(target=site.serve_forever, daemon=True).start()
        try:
            sp.run([build["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(driver), Path(__file__).with_name("komp040_transfer.cs")], check=True)
            for v in VERSIONS:
                publish(v)
            new = lists["0.4.5"]
            assert set(new["sources"]) == {"v0.4.0", "v0.4.4"}, new["sources"].keys()
            assert any(n.startswith("small-") for names in new["sources"].values() for n in names), "no archive of small files is taken again"
            assert lists["0.5.0"]["format"] == 1 and set(lists["0.5.1"]["sources"]) == {"v0.5.0"} and any("parts" in f for f in new["files"])
            yield root
        finally:
            site.shutdown()


def main():
    chosen = [n for n in cases if n.startswith(only)]
    if any(n[0] != "P" for n in chosen) and game_runs():
        raise SystemExit("The game runs, the launcher refuses to install beside it. Try again later.")
    failed = 0
    with opened(), ThreadPoolExecutor(6) as pool:
        for name, ok, said, took in pool.map(one, chosen):
            failed += not ok
            print("PASS" if ok else "FAIL", name, "·", said, f"· {took:.0f} s", flush=True)
    print(f"{app.name}: {len(chosen) - failed} of {len(chosen)} cases pass")
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
