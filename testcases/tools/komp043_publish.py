"""The GitHub release of a pack in three steps: komp043_publish.py <version> sync <stage folder> | check <stage folder> | publish <stage folder>

sync     makes the draft when there is none and brings it to the state of <stage>/patch: missing files go up, a file with other bytes is
         replaced, a file that is no longer in the patch leaves the draft, the text becomes patch.notes.md. A broken upload goes on where it
         stopped, run it again. A draft needs no tag and only the owners of the repository see it.
check    compares names, sizes and SHA-256 of every file and the text with the stage. Exit 1 on any difference.
         Asks komp_notes_media.py too: every item of the notes has its picture or a written reason, and something moves in each language.
publish  only on the owner's word. Refuses unless check is clean and the tag v<version> is on GitHub, then makes it public and latest.
         A retry verifies an already public release without sending a second PATCH.
A pack made of pieces (cumulative.json, format 3) takes files from earlier releases: check and publish also ask pack/pieces.py whether each of them
lies there. The public tree is OblivionRemastered/github or KOMP_LAUNCHER_TREE.
Mutating calls require the same draft. Use one publisher at a time: the API cannot lock a draft between
a status read and a write. Tested with a local service substitute only (TC_quality_m_051.md).
"""
import hashlib
import json
import os
import runpy
from pathlib import Path
import subprocess as sp
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"


def gh(*args):
    done = sp.run(["gh", *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise RuntimeError(f"gh {' '.join(map(str, args))[:120]}: {done.stderr.strip()[:300]}")
    return done.stdout


def release(tag):
    found = [r for r in json.loads(gh("api", f"repos/{REPO}/releases?per_page=100")) if r["tag_name"] == tag]
    if len(found) > 1:
        raise RuntimeError("two releases of one tag")
    if not found:
        return None, {}
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{REPO}/releases/{found[0]['id']}/assets?per_page=100"))
    return found[0], {a["name"]: a for page in pages for a in page}


def require_draft(found, release_id):
    if not found or found["id"] != release_id or found["draft"] is not True:
        raise RuntimeError("the release is absent, public or no longer the same draft")


def current_assets(tag, release_id):
    found, assets = release(tag)
    require_draft(found, release_id)
    return assets


def prepare_asset(tag, release_id, name, path=None):
    """Refresh before every deletion. A lost reply can hide a completed upload."""
    local = (path.stat().st_size, digest(path)) if path is not None else None
    old = current_assets(tag, release_id).get(name)
    if not old:
        return False
    if local and old["state"] == "uploaded" and (old["size"], old["digest"]) == local:
        return True
    gh("api", "-X", "DELETE", old["url"].removeprefix("https://api.github.com/"))
    return False


def digest(path):
    with path.open("rb") as stream:
        return "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest()


def same(path, asset):
    return asset["state"] == "uploaded" and asset["size"] == path.stat().st_size and asset["digest"] == digest(path)


def send(release_id, path, token):
    """One file by curl over HTTP/1.1, the token goes over its standard input. (stored, what the server said)."""
    url = f"https://uploads.github.com/repos/{REPO}/releases/{release_id}/assets?name={path.name}"
    config = f'header = "Authorization: Bearer {token}"\nheader = "Content-Type: application/octet-stream"\nheader = "Expect:"\n'
    done = sp.run(["curl", "-sS", "--http1.1", "-K", "-", "-X", "POST", "-T", str(path), "-w", "\n%{http_code}", url], input=config, capture_output=True, text=True, encoding="utf-8")
    body, _, code = done.stdout.rpartition("\n")
    return code.strip() == "201", f"{code.strip()} curl {done.returncode} {(done.stderr.strip() or body)[:300]}".replace(token, "***")


def upload(tag, release_id, files, assets):
    """Three files at a time, the lists last. `gh release upload` breaks off after five minutes and begins the file again without a word, 27 December 2026, four attempts at 1.4 GB,
    curl brought the same file up in 303 s. [NOT-TESTED here, its twin .work/coord19/push19.py carries the draft of 0.5.0]"""
    token = gh("auth", "token").strip()
    started, sent, lock = time.time(), [0, 0], threading.Lock()

    def one(path):
        for attempt in range(4):
            if (attempt or path.name in assets) and prepare_asset(tag, release_id, path.name, path):
                break
            stored, said = send(release_id, path, token)
            if stored:
                break
            print("again", path.name[:16], said, flush=True)
            time.sleep(8)
        else:
            last = current_assets(tag, release_id).get(path.name)
            if not last or not same(path, last):
                raise RuntimeError(f"{path.name} does not go up")
        with lock:
            sent[0] += path.stat().st_size
            sent[1] += 1
            print(f"{sent[1]}/{len(files)} {sent[0] / 1e6:.0f} MB, {sent[0] / 1e6 / (time.time() - started):.1f} MB/s", flush=True)

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(one, [p for p in files if p.suffix != ".json"]))
    for path in files:
        if path.suffix == ".json":
            one(path)


def text(stage):
    return (stage / "patch.notes.md").read_text("utf8").replace("\r\n", "\n").strip()


def differences(stage, found, assets):
    files = {p.name: p for p in (stage / "patch").iterdir()}
    result = [f"missing {n}" for n in sorted(files.keys() - assets.keys())] + [f"too much {n}" for n in sorted(assets.keys() - files.keys())]
    result += [f"other bytes {n}" for n in sorted(files.keys() & assets.keys()) if not same(files[n], assets[n])]
    if found["body"].replace("\r\n", "\n").strip() != text(stage):
        result.append("another text")
    return result


def sources(stage):
    """Do the earlier releases still hold what this one takes from them? The launcher refuses the pack otherwise."""
    listed = stage / "patch/cumulative.json"
    if not listed.exists() or json.loads(listed.read_bytes())["format"] != 3:
        return True
    tree = Path(os.environ.get("KOMP_LAUNCHER_TREE") or Path(__file__).resolve().parents[3] / "OblivionRemastered/github")
    return sp.run([sys.executable, "-B", "-I", "-X", "utf8", tree / "pack/pieces.py", "check", stage / "patch"]).returncode == 0


def pictured(stage):
    """[OWNER] 24 December 2026 20:55 Minsk: he had to ask for pictures and films from release to release, so the publication asks for them by itself."""
    return sp.run([sys.executable, "-B", "-X", "utf8", Path(__file__).with_name("komp_notes_media.py"), stage / "patch.notes.md"]).returncode == 0


def readable(version, stage):
    """News for a player and no report of our work, KUMM bugs/357. The two releases before this one give the measure."""
    tree = Path(os.environ.get("KOMP_LAUNCHER_TREE") or Path(__file__).resolve().parents[3] / "OblivionRemastered/github")
    gate = Path(__file__).with_name("komp_notes_text.py")
    older = runpy.run_path(str(gate))["before"](tree / "docs/releases" / (version + ".md"))
    return sp.run([sys.executable, "-B", "-X", "utf8", gate, stage / "patch.notes.md", *older]).returncode == 0


def main(version, action, stage):
    tag, stage = "v" + version, Path(stage)
    title = "Krinik Oblivion Mod Pack " + version
    found, assets = release(tag)
    if action == "sync":
        if found:
            require_draft(found, found["id"])
        if not found:
            gh("release", "create", tag, "-R", REPO, "--draft", "--target", "main", "--title", title, "--notes-file", stage / "patch.notes.md")
            found, assets = release(tag)
        # The large files first, they are the same in every candidate. manifest and cumulative.json last, they name all the others.
        files = sorted((stage / "patch").iterdir(), key=lambda p: (p.suffix == ".json", -p.stat().st_size))
        if not found:
            raise RuntimeError("no draft after creation")
        release_id = found["id"]
        require_draft(found, release_id)
        if not files or not all(p.is_file() for p in files):
            raise ValueError("empty or incomplete patch directory")
        for name in assets.keys() - {p.name for p in files}:
            prepare_asset(tag, release_id, name)
            print("left", name)
        upload(tag, found["id"], [p for p in files if not (p.name in assets and same(p, assets[p.name]))], assets)
        current_assets(tag, release_id)
        gh("release", "edit", tag, "-R", REPO, "--title", title, "--notes-file", stage / "patch.notes.md")
        found, assets = release(tag)
        require_draft(found, release_id)
    elif action not in ("check", "publish"):
        raise SystemExit(__doc__)
    if not found:
        raise RuntimeError("no release of this tag")
    wrong = differences(stage, found, assets)
    print("draft" if found["draft"] else "public", found["id"], len(assets), "files", sum(a["size"] for a in assets.values()), "bytes", wrong or "equal to the stage")
    if wrong or action != "sync" and not (pictured(stage) and readable(version, stage) and sources(stage)):
        raise SystemExit(1)
    if action == "publish":
        release_id = found["id"]
        was_public = found["draft"] is False
        if json.loads(gh("api", f"repos/{REPO}/git/ref/tags/{tag}"))["ref"] != "refs/tags/" + tag:
            raise RuntimeError("release tag missing")
        found, assets = release(tag)
        if was_public:
            if not found or found["id"] != release_id or found["draft"] is not False or differences(stage, found, assets):
                raise RuntimeError("public release changed during verification")
            print("already public", found["html_url"], found["published_at"])
            return
        require_draft(found, release_id)
        if differences(stage, found, assets):
            raise RuntimeError("draft changed before publication")
        gh("api", "-X", "PATCH", f"repos/{REPO}/releases/{found['id']}", "-F", "draft=false", "-f", "make_latest=true")
        found, assets = release(tag)
        if not found or found["id"] != release_id or found["draft"] is not False or differences(stage, found, assets):
            raise RuntimeError("release was not published as checked")
        print("public", found["html_url"], found["published_at"])


if __name__ == "__main__":
    main(*sys.argv[1:])
