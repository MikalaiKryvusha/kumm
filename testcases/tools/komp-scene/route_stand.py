"""Bind a fresh Full stand to an installed build. Operator entry only, no automatic launch."""

import argparse
from datetime import datetime
import hashlib
import os
from pathlib import Path
import re
import sys
import time

# The stand lies in the .work of the main KUMM folder. A shell that stands elsewhere names that folder in KUMM_ROOT.
WORK = Path(os.environ.get("KUMM_ROOT") or Path.cwd()).resolve() / ".work"
ARCHIVE = WORK / "coord45/drinks45"
OUTPUT = WORK / "coord47/routes47/candidates"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
D20 = "db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb"
HEART = "LI_EmpireHeart.esp"
DATA = "OblivionRemastered/Content/Dev/ObvData/Data/"
RECEIPTS = ("installation.json", "installation.copy.json")
LOCK = WORK.parent.parent / "_tools/machine-lock.json"
LOCK_SCRIPT = "71c0356903e4be7925bf42ef858fca957f9508c14257055c7a5ed3a42d050ecb"
HOST = "3c73506339c5d704c3fa2c3703a93abcd185f1315489a796a71a42e11dc60203"
PINS = {
    "stack19.py": "8899219f8e7f44f8b6eccc48574294c4c7e83fd5b648c9b845ae70f351fa9c1e",
    "stand19.py": "d611042a4296fde10a208fadd7e64c59a5c3e2b3c35651e3db7e283081f44282",
    "post19.py": "e82e226c00ace1ab1873fc65130460faf9f65a13fb8f7aada3f0f130ae51e466",
    "en45.py": "e35c743b921d45c709973b7d63bc2a7dd3de71987f2709a525ed6a2d0461df91",
    "desk45.py": "43ffbc241c45ca8bc87291a72bd027c242ffb8843cf52e6cd60437299cfd32a1",
    "shop45.py": "51324c7284e20a0c8a4294123c250daa6da2d4157466079cc9267299937e4a3a",
}


# The request play.py toast sends, wrapped by Camera.lua.
SEARCH = ("local function photo(arg)\nreturn actions.widgets(arg)\nend\n"
          "local ok,res=pcall(photo,arg) if not ok then return 'ERROR '..tostring(res) end return res")


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def source(name):
    raw = (ARCHIVE / name).read_bytes()
    need(digest(raw) == PINS[name], "review changed " + name)
    return raw.decode("utf8")


need(__debug__ and sys.flags.dont_write_bytecode, "run from KUMM with python -B without optimization")
for dependency in PINS:
    source(dependency)
sys.path.insert(0, str(ARCHIVE))
import stack19 as stack

need(stack.W == WORK and Path(stack.__file__).resolve() == ARCHIVE/"stack19.py", "wrong archive")
pre = stack.pre
desk = stack.post19.d


def _pair(folder):
    paths = [folder / name for name in RECEIPTS]
    need(all(p.resolve(strict=True) == p and p.is_file() for p in paths), "indirect receipt")
    need(not paths[0].samefile(paths[1]), "aliased receipt")
    a, b = [p.read_bytes() for p in paths]
    need(a == b, "receipt pair differs")
    return a


def kept_sha(sha):
    """The digest of a file, read again only when its size, write time or identity has changed.

    A request to the game was checked six times over, and every check hashed the launcher of 22 MB, the catalogue and both receipts.
    600 of 964 ms of a request went there, the game itself needed 28, d20ru61a op066 to op099."""
    known = {}

    def kept(path):
        s = os.stat(path)
        now = s.st_size, s.st_mtime_ns, s.st_ino, s.st_dev
        if known.get(path, (None,))[0] != now:
            found = sha(path)
            # Two writes within one tick of the clock leave the same time. A file as fresh as that is read every time.
            if time.time() - s.st_mtime < 2:
                return found
            known[path] = now, found
        return known[path][1]
    return kept


def _lease_check(path, run, status):
    """Keep Node's initial verdict and recheck the identical live lease bytes and expiry."""
    raw = path.read_bytes()
    lease = pre.decode(raw)
    expiry = datetime.fromisoformat(lease["until"])
    need(expiry.tzinfo and lease["who"] == "kumm-pack15" and lease["what"] == "KOMP_" + run
         and not lease.get("broken"), "wrong machine lease")
    expected = f"BUSY kumm-pack15 · KOMP_{run} · с {lease['since']} до {lease['until']}"
    need(status == (expected + "\n").encode(), "lease does not match Node status")

    def check():
        need(path.read_bytes() == raw and time.time() < expiry.timestamp(), "changed or expired lease")
        return status

    check()
    return check


# The loop of the host around every request, put into the generated manual19.py. The checks stay the same, a file is hashed again only
# when its size, write time or identity has changed, Node is asked again only when the bytes of the lock have changed.
FAST = """
import datetime as _dt
_plain,_known,_ask,_held=sha,{},lease,[None,None]
def sha(path):
    s=os.stat(path)
    now=s.st_size,s.st_mtime_ns,s.st_ino,s.st_dev
    if _known.get(path,(None,))[0]!=now:
        found=_plain(path)
        if time.time()-s.st_mtime<2:return found
        _known[path]=now,found
    return _known[path][1]
def lease():
    raw=(ROOT.parent/'_tools/machine-lock.json').read_bytes()
    if _held[0]!=raw:_held[:]=raw,_ask()
    check(time.time()<_dt.datetime.fromisoformat(json.loads(raw)['until']).timestamp(),'expired lease')
    return _held[1]
"""


SPELLS = "OblivionRemastered/Binaries/Win64/MSPR/mods/KrinikOblivionDeleteSpells.dll"
SPELLS_THEN = "51868bb147a50739c92bf57074915cd57ab0f9259484db7a71d1509800fd3eac"  # written into shore_route44.py in December


def faster(files, spells):
    """Take a generated stand, give its host the kept digests, a shorter look for the next request and the library of DeleteSpells of this build."""
    old = files["manual19.py"]
    text = old.decode("utf8")
    end = '    return code.replace("d1743[a-z0-9]+",'
    need(text.count(end) == 1, "another generated host")
    text = text.replace(end, f"    assert code.count({SPELLS_THEN!r})==1\n    code=code.replace({SPELLS_THEN!r},{pre.pin(spells)!r})\n"
                        "    assert code.count('def current():')==code.count('time.sleep(.15)')==1\n"
                        "    code=code.replace('def current():'," + repr(FAST + "def current():") + ").replace('time.sleep(.15)','time.sleep(.02)')\n" + end)
    new = text.encode("utf8")
    compile(new, "manual19.py", "exec")
    stand = files["stand19.py"].decode("utf8")
    need(stand.count(digest(old)) == 1, "the host is not pinned once")
    return files | {"manual19.py": new, "stand19.py": stand.replace(digest(old), digest(new)).encode("utf8")}


def accepted(build):
    """The digest written beside a build when it was accepted, komp051/dNN/accepted.sha256."""
    path = WORK / "komp051" / build / "accepted.sha256"
    need(path.is_file(), f"{build} has no accepted digest, name --catalog-sha")
    return path.read_text("ascii").strip()


class Stand:
    """One build, run and profile. Reuse the reviewed fru1 entry, menu and guard code."""

    def __init__(self, run, lang, voice="SynthVoiceRu", *, catalog_sha=None):
        match = re.fullmatch(r"(d([1-9][0-9]*))(ru|en)[a-z0-9]{2,20}", run)
        need(match and int(match[2]) >= 20 and lang == match[3] and voice in pre.VOICES, "fresh run and locale")
        self.run, self.lang, self.voice = run, lang, voice
        self.build = match[1]
        if self.build == "d20":
            need(catalog_sha in (None, D20), "d20 pin mismatch")
            catalog_sha = D20
        elif catalog_sha is None:
            # A later build is accepted once, with the digest its composer has named. Every step of a run then reads the same pin.
            catalog_sha = accepted(self.build)
        self.recipe = pre.pin(catalog_sha)
        need(self.recipe != stack.base.D19 and (self.build == "d20" or self.recipe != D20), "old build")
        self.pack = WORK / "komp051" / self.build
        self.folder = OUTPUT / run
        self.archive = WORK / "coord33/runs" / run
        cat = pre.pinned(self.pack/"catalog.json", self.recipe)
        need(cat["gameVersion"] == "1.512.105.0", "unreviewed game version")
        profile = pre.variants(cat)["full", lang, voice]
        plugins = [s.lower() for s in profile["plugins"]]
        need(len(plugins) == len(set(plugins)) and plugins[0] == "oblivion.esm" and
             HEART.lower() in plugins and len(plugins) <= 255, "unexpected plugin order")
        self.slot = plugins.index(HEART.lower())
        self.count = len(profile["artifacts"])
        self.items = {cat["artifacts"][k]["path"]: cat["artifacts"][k] for k in profile["artifacts"]}
        need(len(self.items) == self.count and DATA + HEART in self.items, "missing settlement or duplicate path")
        self._adapt()

    def _adapt(self):
        # Reuse the existing dependency-hash cascade, stack guard and menu checks.
        # Only the run prefix and build directory are literal in the reviewed functions.
        pins = dict(D19=self.recipe, PACK19=self.pack)
        original = source("stand19.py")
        text = stack.one(original, "'d19'+lang", repr(self.build) + "+lang")
        text = text.replace("komp051/d19", "komp051/" + self.build)
        base = desk.functions(text, ["profile", "installed", "derive"], vars(stack.base) | pins)
        self.render = desk.functions(source("stack19.py"), ["scripts"], vars(stack) | {"base": base})
        post = source("post19.py").replace("'d19'+lang", repr(self.build) + "+lang")
        # «Is this text on the screen» may be answered with nothing, d20ru61a op183. Any other empty reply stays a refusal.
        post = stack.one(post, "need(value.strip() and not value", "need((value.strip() or op=='lua' and request['arg'][0]==SEARCH) and not value")
        self.post = desk.functions(post, ["history", "clients", "main"],
                                   vars(stack.post19) | pins | {"bound": self._post_bound, "SEARCH": SEARCH})

    def template(self):
        """Generate inert bytes in memory, without accepting or creating a receipt."""
        return faster(self.render.scripts(self.run, self.lang, self.voice), self.items[SPELLS]["sha256"])

    def installed(self, copies, sha):
        """Bind only the actual installation plus independent byte copies."""
        copies = Path(copies).absolute()
        need(copies.is_relative_to(WORK) and copies.resolve(strict=True) == copies, "private receipt folder")
        private = _pair(copies)
        need(digest(private) == pre.pin(sha), "wrong receipt pin")
        doc, rows = pre.validate(self.pack, private, self.recipe, sha)
        need((doc["profile"], doc["language"], doc["voice"]) == ("full", self.lang, self.voice)
             and len(rows) == self.count, "wrong Full variant")
        live = GAME / ".komp"
        need(not any(live.glob("*pending*")) and _pair(live) == private, "installation differs or pending")
        need(not any((copies/a).samefile(live/b) for a in RECEIPTS for b in RECEIPTS), "live receipt alias")
        item = self.items[DATA + HEART]
        need(digest((GAME / item["path"]).read_bytes()) == item["sha256"], "installed settlement differs")
        return private

    def _post_bound(self, run, lang, voice, copies, sha):
        need((run, lang, voice) == (self.run, self.lang, self.voice), "wrong post profile")
        return self.bound(copies, sha)

    def bound(self, copies, sha, stage=False):
        private = self.installed(copies, sha)
        files = faster(self.render.scripts(self.run, self.lang, self.voice, Path(copies), sha), self.items[SPELLS]["sha256"])
        need(self.folder.resolve() == self.folder and self.folder.parents[3] == WORK, "bad stand folder")
        if stage:
            places = [WORK / "coord33" / p for p in (self.run, "runs/" + self.run, "control/" + self.run,
                                                     "control/" + self.run + ".lease")]
            places.append(Path("F:/ai_sandbox/KUMM_TEMP/coord34") / self.run)
            need(not any(os.path.lexists(p) for p in places + [self.folder]), "used name or lease")
            self.folder.mkdir(parents=True, exist_ok=False)
            for name, value in files.items():
                pre.capture.save(self.folder / name, value)
        need({p.name for p in self.folder.iterdir()} == set(files), "unexpected stand files")
        for name, value in files.items():
            path = self.folder / name
            need(path.resolve(strict=True) == path and path.read_bytes() == value, "changed stand " + name)
        need(self.installed(copies, sha) == private, "installation changed")
        return self.folder, files

    def camera(self, copies, sha, boot, pid, started, n):
        """Return the existing Camera for multiple serial calls on the operator's active run."""
        folder, files = self.bound(copies, sha)
        api = self.post.clients(self.lang, self.voice, sha)
        run = self.archive
        who = api.o.identity(run, pid, started, boot, time.time())
        api.guard(run, who, n, n)
        api.o.entry(run)
        self.post.history(run, who, n, n)
        code = (WORK / "coord33/shore_route44.py").read_bytes()
        need(digest(code) == HOST and digest(LOCK.with_suffix(".mjs").read_bytes()) == LOCK_SCRIPT,
             "review guard sources")
        sys.path.insert(0, str(WORK / "coord33"))
        import shore_route44 as host
        # Keep the host checks and immutable bindings private to this instance.
        kept = kept_sha(host.sha)
        current = desk.functions(code, ["current"], vars(host) | dict(
            sha=kept, name=self.run, RECEIPT=sha, PACK=self.pack, CAT=self.recipe,
            lease=_lease_check(LOCK, self.run, host.lease()))).current

        def witness():
            current()
            need(host.i.identity(run) == who and kept(host.MAIN) == host.NEW and
                 all((folder/k).read_bytes() == v for k, v in files.items()) and
                 digest(_pair(Path(copies).absolute())) == sha, "changed desk, receiver or copies")
            need(api.o.identity(run, pid, started, boot, time.time()) == who, "stale session")
            return who

        return desk.client.Camera(desk.client.Desk(run, n, witness), None)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices=("template", "bind", "verify", "post"))
    parser.add_argument("run")
    parser.add_argument("lang", choices=("ru", "en"))
    parser.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    parser.add_argument("--copies", type=Path)
    parser.add_argument("--sha")
    parser.add_argument("--catalog-sha")
    a, extra = parser.parse_known_args()
    stand = Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha)
    if a.action == "template":
        need(not extra and not a.copies and not a.sha, "template does not accept receipts")
        stand.template()
        print("Inert template", stand.build, stand.recipe, stand.count, f"slot {stand.slot:02X}")
        return
    need(a.copies and a.sha, "two private copies and an independent receipt SHA required")
    if a.action == "post":
        sys.argv[1:] = [a.run, a.lang, *extra, "--voice", a.voice, "--copies", str(a.copies), "--sha", a.sha]
        stand.post.main()
        return
    need(not extra, "unexpected arguments")
    folder, files = stand.bound(a.copies, a.sha, stage=a.action == "bind")
    print(folder)
    for name, raw in files.items():
        print(name, digest(raw))


if __name__ == "__main__":
    main()
