#!/bin/bash
# 0.6.0 only. Run local before draft sync and ready afterwards. On KRINIK's
# publication order run readme, merge, publish and after, in that order.
# Repeat the failed step. One operator at a time. verify is for close_issues66.
set -euo pipefail
cd "$(dirname "$0")/../.."
exec python -B -X utf8 - "$@" <<'PY'
import hashlib
from datetime import date
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor

K = Path.cwd()
HERE = K / ".work/coord66"
T = K / ".work/ft_060_d16"
G = T / "github"
TOOLS = K / "testcases/tools"
V = "0.6.0"
REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"
SITE = "https://github.com/" + REPO
ORIGINS = {T: "https://github.com/MikalaiKryvusha/oblivion-remastered-modpack.git", G: SITE + ".git"}
ROAD = "docs/releases/roadmap-0.7.0.md"
NOTES = "docs/releases/0.6.0.md"
HISTORY = "docs/VERSION_HISTORY.md"
TAG = "refs/tags/v" + V
REFS = ("refs/heads/main", "refs/heads/" + V, TAG)
PYTHON = (sys.executable, "-B", "-X", "utf8")
os.environ["KOMP_LAUNCHER_TREE"] = str(G)


def require(ok, why):
    if not ok:
        raise SystemExit("RED " + why)


def git(repo, *args):
    return sp.check_output(["git", "-C", repo, *args]).decode("utf8").replace("\r\n", "\n").rstrip("\n")


def blob(ref):
    return sp.check_output(["git", "-C", G, "show", ref]).replace(b"\r\n", b"\n")


def document(path):
    return path.read_bytes().replace(b"\r\n", b"\n") if path.is_file() else None


def accepted():
    data = {}
    for line in (HERE / "release.env").read_text("utf-8-sig").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        require(key not in data and value.strip(), "empty or duplicate " + key)
        data[key] = value.strip()
    require(data.keys() == {"PRIVATE", "PUBLIC", "CATALOG_SHA256", "PACK", "STAGE", "REVIEW", "AGREEMENT", "RELEASE_DATE"},
            "check release.env keys")
    require(date.fromisoformat(data["RELEASE_DATE"]).isoformat() == data["RELEASE_DATE"], "bad release date")
    os.environ["KOMP_RELEASE_DATE"] = data["RELEASE_DATE"]
    private, public, digest = (data[key] for key in ("PRIVATE", "PUBLIC", "CATALOG_SHA256"))
    require(all(re.fullmatch("[0-9a-f]{40}", s) for s in (private, public)), "need full commit IDs")
    build = f"KOMP {V} {private} {public} {digest}"
    review, agreement = Path(data["REVIEW"]), Path(data["AGREEMENT"])
    require(not review.samefile(agreement), "two distinct records required")
    require(review.read_text("utf-8-sig").splitlines() == [build, "STRICT REVIEW: CLEAN"], "no clean review for this build")
    lines = agreement.read_text("utf-8-sig").splitlines()
    require(len(lines) == 3 and lines[:2] == [build, "KRINIK: APPROVED"] and
            re.fullmatch(r"QUOTE=\s*\S.*", lines[2]) and "<" not in lines[2], "no owner agreement for this build")
    pack, stage = Path(data["PACK"]).resolve(), Path(data["STAGE"]).resolve()
    catalog = (pack / "catalog.json").read_bytes()
    require(hashlib.sha256(catalog).hexdigest() == digest and
            (pack / "accepted.sha256").read_text().split()[0] == digest, "wrong or unaccepted catalogue")
    check_stage(stage, catalog, digest, public)
    return private, public, pack, stage


def check_stage(stage, catalog, digest, public):
    patch = stage / "patch"
    m = json.loads((patch / "manifest.json").read_bytes())
    c = json.loads(catalog)
    require(c["release"] == m["version"] == V and m["tag"] == "v" + V and m["format"] == 1, "wrong version")
    wanted = {r["source"]: (r["size"], r["sha256"]) for r in c["artifacts"].values()}
    wanted["catalog.json"] = len(catalog), digest
    rows = {r["path"]: r for r in m["files"]}
    require(len(rows) == len(m["files"]) and {p: (r["size"], r["sha256"]) for p, r in rows.items()} == wanted,
            "stage manifest differs from catalogue")
    assets = {g["asset"]: g["size"] for g in m["groups"]}
    for row in rows.values():
        if "group" in row:
            require(row["group"] in assets, "missing group")
        else:
            for part in row.get("parts", [row]):
                assets[part["asset"]] = part["size"]
    require({p.name: p.stat().st_size for p in patch.iterdir() if p.name != "manifest.json" and p.is_file()} == assets,
            "stage asset list or size differs from manifest")
    row = rows["catalog.json"]
    if "group" in row:
        with zipfile.ZipFile(patch / row["group"]) as z:
            staged = z.read("catalog.json")
    else:
        staged = (patch / row["asset"]).read_bytes()
    require(staged == catalog, "stage contains another catalogue")
    raw = f"https://raw.githubusercontent.com/{REPO}/{public}/docs/releases/media/"
    page = (stage / "patch.notes.md").read_text("utf8").strip()
    # A relative picture opens in the repository and not on the page of a release, 2 January 2027: local had passed 84 of them.
    require("](media/" not in re.sub("<!--.*?-->", "", page, flags=re.S), "the notes of the stage have relative pictures, komp_release_body.py pins them to the public commit")
    require(page and page.replace(raw, "media/") == git(G, "show", f"{public}:{NOTES}").strip(),
            "stage notes differ from public commit")


def expected_docs(public):
    # Rebuild from the approved parent, even after an interrupted write/add/commit.
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        tool = Path("tools/pack050/readme_release.py")
        (root / tool).parent.mkdir(parents=True)
        shutil.copyfile(T / tool, root / tool)
        docs = root / "github"
        docs.mkdir()
        # TEMP may live below another worktree. Give git apply its own root.
        git(docs, "init", "-q")
        (docs / "README.md").write_bytes(blob(public + ":README.md"))
        (docs / HISTORY).parent.mkdir()
        (docs / HISTORY).write_bytes(blob(public + ":" + HISTORY))
        git(docs, "apply", "--no-index", "--include=" + ROAD, K / ".work/coord50/media/README-at-release.patch")
        sp.run([*PYTHON, root / tool, "0.5.0", V, "0.7.0", "write"], check=True, stdout=sp.PIPE)
        timeline = document(docs / HISTORY)
        require(b"@RELEASE_DATE@" not in timeline, "history is still pending")
        for language in ("english", "русский"):
            require(timeline.count(f"(releases/{V}.md#{language})".encode()) == 1, "check history link")
        return {"README.md": document(docs / "README.md"), HISTORY: timeline,
                ROAD: (docs / ROAD).read_bytes().replace(b"\r\n", b"\n")}


def heads(private, public, step):
    for repo in (T, G):
        require(git(repo, "branch", "--show-current") == "feature/060-integration", f"wrong branch in {repo}")
    require(git(T, "rev-parse", "HEAD") == private and not git(T, "status", "--porcelain", "-uno"),
            "private HEAD or files changed")
    head = git(G, "rev-parse", "HEAD")
    dirty = git(G, "status", "--porcelain", "-uno").splitlines()
    if head == public and step == "readme":
        expected = expected_docs(public)
        require(all(line[3:] in expected and set(line[:2]) <= set(" AM") for line in dirty),
                "unexpected public edits")
        pending = []
        for name, new in expected.items():
            dest = G / name
            old = blob(public + ":" + name) if name != ROAD else None
            require(not dest.is_symlink() and document(dest) in (old, new),
                    "unrelated edit to " + name)
            indexed = blob(":" + name) if git(G, "ls-files", "--", name) else None
            require(indexed in (old, new), "unrelated staged " + name)
            if indexed != new:
                pending.append(name)
        for name, new in expected.items():
            dest = G / name
            if document(dest) != new:
                dest.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
                    tmp.write(new)
                os.replace(tmp.name, dest)
        if pending:
            git(G, "add", "--", *pending)
        git(G, "commit", "-q", "--only", "-F", K / ".work/coord65/msg_readme.txt", "--", *expected)
        return heads(private, public, "committed")
    require(not dirty, "public files changed")
    if head == public:
        require(step in ("local", "ready"), "run readme first")
    else:
        require(git(G, "show", "-s", "--format=%P", head) == public and
                set(git(G, "diff", "--name-only", public, head).splitlines()) == {"README.md", HISTORY, ROAD},
                "unexpected public commit")
        for name, new in expected_docs(public).items():
            require(document(G / name) == new and blob(head + ":" + name) == new, "wrong committed " + name)
    return {T: private, G: head}


def remote(repo):
    rows = git(repo, "ls-remote", "--refs", "origin", *REFS).splitlines()
    return {ref: sha for sha, ref in (line.split() for line in rows)}


def refs(commits, merge):
    # Validate both origins, histories and tags before moving either one.
    before = {}
    for repo, sha in commits.items():
        for option in ([], ["--push"]):
            require(git(repo, "remote", "get-url", *option, "--all", "origin") == ORIGINS[repo], "wrong origin")
        local = git(repo, "tag", "--list", "v" + V)
        require(not local or git(repo, "rev-parse", TAG) == sha, "wrong local tag")
        if merge:
            git(repo, "fetch", "-q", "--no-tags", "origin", *REFS[:2])
        old = before[repo] = remote(repo)
        require(old.get(TAG, sha) == sha, "wrong remote tag")
        if not merge:
            require(old == dict.fromkeys(REFS, sha), "merge is incomplete")
        else:
            for branch in REFS[:2]:
                require(branch in old, "missing " + branch)
                git(repo, "merge-base", "--is-ancestor", old[branch], sha)
    if merge:
        for repo, sha in commits.items():
            if not git(repo, "tag", "--list", "v" + V):
                git(repo, "tag", "v" + V, sha)
            if before[repo] != dict.fromkeys(REFS, sha):
                git(repo, "push", "-q", "--atomic", "origin", *(f"{sha}:{ref}" for ref in REFS))
            require(remote(repo) == dict.fromkeys(REFS, sha), f"incomplete push in {repo}")


def run(step):
    private, public, pack, stage = accepted()
    commits = heads(private, public, step)
    if step in ("ready", "merge"):
        sp.run([*PYTHON, TOOLS / "komp_perffix_latest.py", pack], check=True)
        sp.run([*PYTHON, TOOLS / "komp043_publish.py", V, "check", stage], check=True)
    if step in ("merge", "publish", "after", "verify"):
        refs(commits, step == "merge")
    if step == "publish":
        sp.run([*PYTHON, TOOLS / "komp043_publish.py", V, "publish", stage], check=True)
        latest = sp.check_output(["curl", "-sS", "-o", os.devnull, "-m", "30", "-w", "%{redirect_url}",
                                  SITE + "/releases/latest"], text=True)
        require(latest == SITE + "/releases/tag/v" + V, "latest redirects to " + latest)
    if step == "after":
        look = TOOLS / "komp_page_look.cjs"
        commands = [["node", look, SITE + "/blob/main/" + NOTES, HERE / "look_main"],
                    ["node", look, SITE + "/releases/tag/v" + V, HERE / "look_release"],
                    [*PYTHON, TOOLS / "komp_page_links.py", "README.md", NOTES, ROAD, HISTORY]]
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(sp.check_call, commands))
    print(step, "done", commits[G])


require(len(sys.argv) == 2 and sys.argv[1] in ("local", "ready", "readme", "merge", "publish", "after", "verify"),
        "choose local | ready | readme | merge | publish | after | verify")
run(sys.argv[1])
PY
