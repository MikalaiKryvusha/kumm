"""Offline release rehearsal. Run python -B -X utf8 testcases/tools/test_komp043_publish.py.

Two local bare remotes, the actual release driver and README writer, in-memory
gh, curl and browser substitutes. No production service, account or game.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
import time
from types import SimpleNamespace
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / ".work/coord66"
SCRIPT = (HERE / "release66.sh").read_text("utf8")
PUBLISH = Path(__file__).with_name("komp043_publish.py").read_text("utf8")
ISSUES = (HERE / "close_issues66.py").read_text("utf8")
TAG = "v0.6.0"
SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack"
BRANCH = "feature/060-integration"
NOTES = "docs/releases/0.6.0.md"
ROAD = "docs/releases/roadmap-0.7.0.md"
HISTORY = "docs/VERSION_HISTORY.md"
WRITER = "tools/pack050/readme_release.py"
SOURCE = ROOT / ".work/ft_060_d16"
REFS = ["refs/heads/main", "refs/heads/0.6.0", "refs/tags/" + TAG]


def need(value, message):
    if not value:
        raise AssertionError(message)


def changed(source, old, new):
    need(source.count(old) == 1, old)
    return source.replace(old, new)


def module(src, file):
    ns = {"__file__": str(file), "__name__": "offline"}
    exec(compile(src, str(file), "exec"), ns)
    return ns


class Lost(Exception):
    """The service has already changed state."""


@contextmanager
def refused(why, errors=(SystemExit, RuntimeError, FileNotFoundError, sp.CalledProcessError)):
    try:
        yield
    except errors:
        return
    raise AssertionError("accepted " + why)


class Breaks:
    def __init__(self):
        self.events = []
        self.cut = None

    def event(self, name):
        self.events.append(name)
        if name == self.cut:
            raise Lost(name)

    def replay(self, command, mutations, reads=()):
        """Lose the reply to each act in turn. Then retry to completion twice."""
        self.events.clear()
        for name in [*mutations, *reads]:
            self.cut = name
            with refused("missing cut " + name, Lost):
                command()
        self.cut = None
        command()
        old = self.events.copy()
        command()
        need([e for e in self.events if e in mutations] == list(mutations), self.events)
        need(sorted(self.events[len(old):]) == sorted(reads), self.events)


class Issues(Breaks):
    def __init__(self, src):
        super().__init__()
        self.ns = module(src, HERE / "close_issues66.py")
        self.ns.update(gh=self.gh, sp=SimpleNamespace(run=self.verify))
        self.done = list(self.ns["DONE"])
        self.states = {n: dict(state="open", milestone="0.6.0") for n in self.done + [46]}
        self.comments = {n: [] for n in self.done}
        self.draft = False
        self.fail_read = False

    def verify(self, args, check):
        need(check and args[-1] == "verify", args)

    def gh(self, action, arg, *args):
        if action == "api":
            target = args[-1] if args else arg
            if target == "user":
                return '{"login":"coordinator"}'
            if target.endswith("/releases/tags/" + TAG):
                return json.dumps(dict(draft=self.draft, prerelease=False, tag_name=TAG))
            n = int(target.split("/issues/")[1].split("/")[0])
            if "comments" not in target:
                return json.dumps(self.states[n])
            need(arg == "--paginate" and "--slurp" in args, args)
            if self.fail_read:
                raise RuntimeError("no response")
            # An unrelated user copies the marker. The owner's comment is on page two.
            return json.dumps([[dict(user=dict(login="other"), body=self.ns["marker"](n))], self.comments[n]])
        n = int(args[0])
        need(action == "issue" and "--comment" not in args, args)
        if arg == "comment":
            self.comments[n].append(dict(user=dict(login="coordinator"), body=args[-1].replace("\n", "\r\n")))
        elif arg == "close":
            need(self.comments[n] and args[-1] == "completed", args)
            self.states[n]["state"] = "closed"
        elif arg == "edit":
            need(n == 46 and args[-1] == "--remove-milestone", args)
            self.states[n]["milestone"] = None
        else:
            raise AssertionError(args)
        self.event(f"{arg} {n}")

    def check(self):
        close = self.ns["close"]
        self.draft = True
        with refused("draft"):
            close()
        self.draft, self.fail_read = False, True
        with refused("failed comment read"):
            close()
        need(not self.events, self.events)
        self.fail_read = False
        self.replay(close, [f"{a} {n}" for n in self.done for a in ("comment", "close")] + ["edit 46"])
        need(all(len(self.comments[n]) == 1 and self.states[n]["state"] == "closed" for n in self.done), self.events)
        need(self.states[46] == dict(state="open", milestone=None), self.states[46])


def issue_tests():
    Issues(ISSUES).check()
    bad = changed(ISSUES, "if not commented(n, login):\n            gh", "if True:\n            gh")
    with refused("mutant duplicate comment", AssertionError):
        Issues(bad).check()
    print("PASS 20 comment/close pairs and #46, 41 lost replies, duplicate-comment mutant refused")


def git(path, *args):
    return sp.check_output(["git", "-C", path, *args]).decode("utf8").strip()


def put(dest, body):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body.encode() if isinstance(body, str) else body)


def sha(body):
    return hashlib.sha256(body).hexdigest()


class Rehearsal(Breaks):
    def __init__(self, root):
        super().__init__()
        self.root = root
        self.here = root / ".work/coord66"
        self.t = root / ".work/ft_060_d16"
        self.g = self.t / "github"
        self.stage = root / "stage with spaces"
        self.pack = root / "accepted"
        self.env = self.here / "release.env"
        self.service = dict(id=14, tag_name=TAG, draft=True, body="notes", html_url=SITE, published_at="today")
        self.remotes = {self.t: root / "private.git", self.g: root / "public.git"}
        self.inputs = {}
        self.driver = SCRIPT.split("<<'PY'\n")[1].rsplit("\nPY", 1)[0]
        self.driver = changed(self.driver, "K = Path.cwd()", "K = root")
        self.driver = self.driver[:self.driver.index("\nrequire(len(sys.argv)")]
        self.load()

    def load(self, source=None, publisher=PUBLISH):
        ns = {"root": self.root}
        exec(compile(source or self.driver, "release66.sh", "exec"), ns)
        ns.update(ORIGINS={k: v.as_posix() for k, v in self.remotes.items()},
                  sp=SimpleNamespace(check_output=self.output, run=self.run, check_call=self.call, PIPE=sp.PIPE),
                  os=SimpleNamespace(replace=self.replace, devnull=os.devnull, environ=os.environ))
        self.ns = ns
        self.publish = module(publisher, "komp043_publish.py")
        self.publish.update(gh=self.gh, pictured=lambda _: True, readable=lambda *_: True)

    def setup(self):
        for name in (".work/coord50/media/README-at-release.patch", ".work/coord65/msg_readme.txt"):
            put(self.root / name, (ROOT / name).read_bytes())
        put(self.t / WRITER, (SOURCE / WRITER).read_bytes())
        put(self.g / NOTES, "notes\n")
        # Use the actual eight places checked by the 0.6 writer, even after the working README advances.
        for doc in ("README.md", HISTORY):
            put(self.g / doc, sp.check_output(["git", "-C", SOURCE / "github", "show",
                                              "846acd2d7baac0a48a42f942a285d4ab05f228c2:" + doc]))
        for repo, remote in self.remotes.items():
            git(self.root, "init", "-q", "--bare", remote)
            git(repo, "init", "-q", "-b", BRANCH)
            if repo == self.t and b"KOMP_RELEASE_DATE" not in (repo / WRITER).read_bytes():
                git(repo, "apply", ROOT / ".work/coord66/readme_history.patch")
            git(repo, "remote", "add", "origin", remote.as_posix())
            git(repo, "commit", "-qm", "base", "--allow-empty")
            git(repo, "push", "-q", "origin", "HEAD:main", "HEAD:0.6.0")
            git(repo, "add", "--", WRITER if repo == self.t else ".")
            git(repo, "commit", "-qm", "accepted")
        private, public = (git(repo, "rev-parse", "HEAD") for repo in self.remotes)
        cat = b'{"release":"0.6.0","artifacts":{}}'
        digest = sha(cat)
        put(self.pack / "catalog.json", cat)
        put(self.pack / "accepted.sha256", digest)
        put(self.stage / "patch.notes.md", "notes\n")
        group = self.stage / "patch/catalog.zip"
        group.parent.mkdir()
        with zipfile.ZipFile(group, "w") as archive:
            archive.writestr("catalog.json", cat)
        row = dict(path="catalog.json", size=len(cat), sha256=digest, group=group.name)
        asset = dict(asset=group.name, size=group.stat().st_size, sha256=sha(group.read_bytes()))
        put(group.parent / "manifest.json", json.dumps(dict(format=1, version="0.6.0", tag=TAG, groups=[asset], files=[row])))
        self.assets = [dict(name=p.name, state="uploaded", size=p.stat().st_size, digest="sha256:" + sha(p.read_bytes()))
                       for p in group.parent.iterdir()]
        build = f"KOMP 0.6.0 {private} {public} {digest}\n"
        self.review, self.agreement = self.root / "review", self.root / "agreement"
        put(self.review, build + "STRICT REVIEW: CLEAN\n")
        put(self.agreement, build + "KRINIK: APPROVED\nQUOTE=fixture only\n")
        self.inputs = dict(PRIVATE=private, PUBLIC=public, CATALOG_SHA256=digest, PACK=self.pack, STAGE=self.stage,
                           REVIEW=self.review, AGREEMENT=self.agreement, RELEASE_DATE="2027-01-02")
        self.config()

    def config(self, **edits):
        put(self.env, "".join(f"{k}={v}\n" for k, v in (self.inputs | edits).items()))

    def replace(self, src, dest):
        os.replace(src, dest)
        self.event(dest.name)

    def output(self, args, **opts):
        if args[0] == "curl":
            need(args[-1] == SITE + "/releases/latest" and not self.service["draft"], args)
            self.event("latest")
            return SITE + "/releases/tag/" + TAG
        need(args[0] == "git" and args[2].resolve() != SOURCE, args)
        result = sp.check_output(args, **opts)
        if args[3] in ("add", "commit", "push") or args[3:5] == ["tag", TAG]:
            self.event(args[3] + (" public" if args[2] == self.g else " private"))
        return result

    def gh(self, *args):
        target = args[-1]
        if "PATCH" in args:
            need("draft=false" in args and "make_latest=true" in args, args)
            self.service["draft"] = False
            self.event("PATCH")
        elif "/assets?" in target:
            return json.dumps([self.assets])
        elif "/releases?" in target:
            return json.dumps([self.service])
        elif target.endswith("/git/ref/tags/" + TAG):
            return json.dumps(dict(ref=REFS[2]))
        else:
            raise AssertionError(args)

    def run(self, args, **opts):
        name = Path(args[4]).name
        if name == "komp043_publish.py":
            self.publish["main"](*args[5:])
        elif name == "komp_perffix_latest.py":
            need(args[-1] == self.pack, args)
        elif name == "readme_release.py":
            return sp.run(args, **opts)
        else:
            raise AssertionError(args)

    def call(self, args):
        if args[0] == "node":
            need(str(args[-2]).startswith(SITE), args)
            self.event(args[-1].name)
        else:
            need(args[-4:] == ["README.md", NOTES, ROAD, HISTORY], args)
            self.event("links")

    def step(self, step):
        self.ns["run"](step)

    def guards(self):
        for key in self.inputs:
            self.config(**{key: ""})
            with refused("empty " + key):
                self.step("ready")
        self.config()
        for file in (self.review, self.agreement):
            original = file.read_bytes()
            file.unlink()
            with refused("missing " + file.name):
                self.step("ready")
            for bad in (original.replace(b"CLEAN", b"NOT CLEAN").replace(b"APPROVED", b"NOT APPROVED"),
                        original.replace(b"0.6.0", b"0.5.0"), b""):
                put(file, bad)
                with refused("wrong " + file.name):
                    self.step("ready")
            put(file, original)
        actual = self.agreement.read_bytes()
        put(self.agreement, actual.split(b"QUOTE=")[0])
        with refused("missing owner words"):
            self.step("ready")
        put(self.agreement, actual)
        for key in ("PRIVATE", "PUBLIC", "CATALOG_SHA256"):
            self.config(**{key: "0" * len(self.inputs[key])})
            with refused("mismatched " + key):
                self.step("ready")
        self.config()
        for file in (self.pack / "catalog.json", self.stage / "patch/manifest.json", self.stage / "patch.notes.md"):
            original = file.read_bytes()
            put(file, original.replace(b"0.6.0", b"0.5.0") + b" " if file.suffix == ".json" else "stale")
            with refused("stale " + file.name):
                self.step("ready")
            put(file, original)
        need(not self.events, self.events)
        self.step("ready")

    def check(self):
        self.guards()
        self.step("local")
        clean = self.review.read_bytes()
        self.load(changed(self.driver, 'review.read_text("utf-8-sig").splitlines() ==', 'True or review.read_text("utf-8-sig").splitlines() =='))
        with refused("accept dirty review", AssertionError):
            self.guards()
        put(self.review, clean)
        self.load()
        self.config()
        old = self.g / "README.md"
        original = old.read_bytes()
        put(old, b"local edit")
        with refused("unrelated README edit"):
            self.step("readme")
        need(old.read_bytes() == b"local edit", "lost unrelated README edit")
        put(old, original.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        r = lambda: self.step("readme")
        self.replay(r, ["README.md", Path(HISTORY).name, Path(ROAD).name, "add public", "commit public"])
        need(git(self.g, "rev-parse", "HEAD^") == self.inputs["PUBLIC"], "more than one README commit")
        timeline = (self.g / HISTORY).read_text("utf8")
        need(all(timeline.count(s)==1 for s in ("Сборка 0.6.0 · 2 января 2027", "Mod pack 0.6.0 · January 2, 2027")),
             "wrong publication date")
        need(b"Plans after 0.6.0" in (self.g / "README.md").read_bytes() and
             (self.g / ROAD).is_file() and not git(self.g, "status", "--porcelain"), "wrong docs")
        m = lambda: self.step("merge")
        git(self.remotes[self.g], "tag", TAG, "main")
        with refused("wrong public tag"):
            m()
        need(not git(self.remotes[self.t], "tag"), "private moved before public preflight")
        git(self.remotes[self.g], "tag", "-d", TAG)
        self.replay(m, ["tag private", "push private", "tag public", "push public"])
        for repo, remote in self.remotes.items():
            head = git(repo, "rev-parse", "HEAD")
            need(git(remote, "rev-parse", *REFS).splitlines() == [head] * 3 and git(repo, "rev-parse", TAG) == head,
                 "missing or wrong remote refs")
        self.step("verify")
        p = lambda: self.step("publish")
        self.replay(p, ["PATCH"], ["latest"])
        self.service["body"] = "stale"
        with refused("wrong public release"):
            p()
        self.service["body"] = "notes"
        self.replay(lambda: self.step("after"), [], ["look_main", "look_release", "links"])
        print("PASS gates, real README writer, two atomic pushes, publish, three page checks and retries")
        self.mutants()

    def mutants(self):
        self.load(changed(self.driver, 'head == public and step == "readme"', 'step == "readme"'))
        with refused("rewrite committed README", (AssertionError, SystemExit, sp.CalledProcessError)):
            self.events.clear()
            self.step("readme")
            need(not self.events, self.events)
        self.load(changed(self.driver, 'if before[repo] != dict.fromkeys(REFS, sha):', 'if True:'))
        with refused("repeat push", AssertionError):
            self.replay(lambda: self.step("merge"), [])
        self.load(publisher=changed(PUBLISH, "if was_public:", "if False:"))
        with refused("reject public retry", RuntimeError):
            self.step("publish")
        self.load(changed(self.driver, "pool.map(sp.check_call, commands)", "pool.map(sp.check_call, commands[:-1])"))
        with refused("omit link check", AssertionError):
            self.replay(lambda: self.step("after"), [], ["look_main", "look_release", "links"])
        print("PASS refused readme, merge, publish and after mutants")


def main():
    start = time.monotonic()
    installation = Path(shutil.which("git")).parents[1]
    bash = installation / "bin/bash.exe"
    env = dict(GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="local@example.invalid",
               GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="local@example.invalid", GIT_CONFIG_COUNT="1",
               GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="true")
    # Avoid an extra Windows launcher process per Git read on this workstation.
    native = installation / "mingw64/bin"
    if (native / "git.exe").is_file():
        env["PATH"] = os.pathsep.join((str(native), str(installation / "bin"), os.environ["PATH"]))
    for key in list(os.environ):
        if key.startswith("GIT_"):
            del os.environ[key]
    with patch.dict(os.environ, env), tempfile.TemporaryDirectory() as temp, ThreadPoolExecutor(2) as pool:
        root = Path(temp).resolve()
        off = pool.submit(issue_tests)
        sim = Rehearsal(root)
        put(sim.here / "release66.sh", SCRIPT)
        put(sim.env, "PRIVATE=\n")
        bash = bash if bash.is_file() else "bash"
        result = sp.run([bash, sim.here / "release66.sh", "ready"], capture_output=True)
        need(result.returncode and b"empty or duplicate PRIVATE" in result.stderr, result)
        sim.setup()
        sp.run([bash, sim.here / "release66.sh", "local"], check=True)
        off.result()
        sim.check()
    elapsed = time.monotonic() - start
    need(elapsed < 60, f"{elapsed:.2f} s")
    print(f"PASS release66 {elapsed:.2f} s")


if __name__ == "__main__":
    main()
