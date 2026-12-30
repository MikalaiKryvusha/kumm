"""A candidate of the Oblivion pack from its sources to its checks, for every version the same way. It publishes nothing and commits nothing.

  komp_candidate.py texts   <version>                 the tables of builds and the printed guide, then a look at what has to be committed
  komp_candidate.py make    <version> <name>          composes it and asks it everything that needs no game, about ten minutes
  komp_candidate.py updates <version> <name> [short] [--join <holder>]
                                                      published launchers install it over the packs before. Eight minutes, short: five, Full from the newest pack alone
  komp_candidate.py diff    <pack folder> <pack folder>   which files of which variant are others

A version is a row of VERSIONS, nothing else in this file names one. A candidate lies in .work/komp<digits>/<name>: the pack, recipe.txt with the first digits of its
catalogue, commits.txt with the two commits, stage with the files for GitHub, one .txt for every check. The last lines of a run name what is red, exit 1 then.

make refuses halves that are not clean, a name that is taken and tables that say other builds than the sources. The composer and its tests may run beside those of
another chat, the turn of UAssetGUI is held by komp_gui_turn.py. A check that runs once more keeps its log of before under the hour it was written.
updates works under the lock of the machine and takes it itself. Is it held by the chat that has the game, that chat says when, and `--join` names its lock. A closed
game alone is no leave: on 24 December 2026 it was closed for two minutes only, and this stand ran into the turn of the game. It asks GitHub for the list of releases.
Until 0.4.6 these were cand.sh, c2.sh, upd.sh and diff12.py of .work/b046k, each with the version written into it.
"""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy
import subprocess as sp
import sys
import time

KUMM = Path(__file__).resolve().parents[2]
WORK, TOOLS = KUMM / ".work", KUMM / "testcases/tools"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
# The published 0.5.0, catalogue b27f6a4bcaab. It is the only pack kept on this machine since 27 December 2026, the older ones lie on GitHub.
# 0.6.0 composes from it, its digits stand in BASES of tools/pack050/build.py. The repairs that were to be 0.5.1 are merged into 0.6.0, one version by his word of
# 27 December 2026 19:07.
P050 = WORK / "trial047/f17"
# version: (the private half, `github` in it is the public one, the base of the composer, the packs before, mod list check)
VERSIONS = {
    "0.6.0": (WORK / "ft_060_d16", P050, [P050], True),
}
# The published launchers and the sources the stands are built with.
# The archives of the authors the nature of 0.6.0 is made of, tools/pack050/wildlife.py.
WILDLIFE = KUMM.parent / "OblivionRemastered/source"
LAUNCHERS, LAUNCHER_TREE = WORK / "updates/exe", WORK / "launcher057"
PY = [sys.executable, "-B", "-X", "utf8"]
STARTED = time.time()


def say(*words):
    print(time.strftime("%H:%M:%S"), *words, flush=True)


def git(tree, *words):
    return sp.run(["git", "-C", str(tree), *words], check=True, capture_output=True, text=True, encoding="utf8").stdout.strip()


class Version:
    def __init__(self, number, name=None):
        if number not in VERSIONS:
            raise SystemExit(f"{number} has no row in VERSIONS, there are {', '.join(VERSIONS) or 'none, add one'}")
        self.number = number
        self.private, self.base, self.before, self.check_mods = VERSIONS[number]
        self.public = self.private / "github"
        self.folder = "Krinik_Oblivion_Mod_Pack_" + number.replace(".", "_")
        for need in (self.private, self.public, self.base / "catalog.json", *(p / "catalog.json" for p in self.before)):
            if not need.exists():
                raise SystemExit(f"{need} is not there")
        self.digits = number.replace(".", "")
        self.out = WORK / f"komp{self.digits}" / name if name else None
        self.pack = self.out / self.folder if name else None
        temp = str(WORK / "tmp")
        self.env = dict(os.environ, TEMP=temp, TMP=temp, GAME=str(GAME), BASE=str(self.base), KOMP_LAUNCHER_TREE=str(LAUNCHER_TREE), KOMP_WILDLIFE_SOURCE=str(WILDLIFE))

    def dirty(self):
        return [f"{half.name}: {line}" for half in (self.private, self.public) for line in git(half, "status", "--short").splitlines()]


class Checks:
    """Commands side by side, each with a log of its own. What came out red stands in `red`."""

    def __init__(self, version):
        self.version, self.red = version, []

    def ask(self, name, *command, last=1, env=None):
        started, log = time.time(), self.version.out / f"{name}.txt"
        if log.exists():
            log.rename(log.with_name(f"{name}.{time.strftime('%m%d_%H%M%S', time.localtime(log.stat().st_mtime))}.txt"))
        with log.open("wb") as out:
            code = sp.run([*map(str, command)], cwd=self.version.private, env=dict(self.version.env, **(env or {})), stdout=out, stderr=sp.STDOUT).returncode
        lines = [line for line in log.read_text("utf8", errors="replace").splitlines() if line.strip()]
        say("ok " if code == 0 else "RED", name, f"{time.time() - started:.0f} s ·", " | ".join(lines[-last:])[:260])
        if code:
            self.red.append(name)
        return code == 0

    def side_by_side(self, *jobs):
        with ThreadPoolExecutor(len(jobs)) as pool:
            for job in [pool.submit(j) for j in jobs]:
                job.result()

    def end(self):
        say("RED: " + ", ".join(self.red) if self.red else "all green", f"after {(time.time() - STARTED) / 60:.0f} minutes")
        return bool(self.red)


def guide(v):
    return v.public / f"docs/guide/Krinik_Oblivion_Mod_Pack_{v.number}_guide.pdf"


def whole_release(number):
    return number.split(".")[-1] == "0"


def previous_manifest(v, feed=None, cache=None):
    """Use only the published list that actually describes the comparison pack."""
    catalog = v.before[0] / "catalog.json"
    previous = json.loads(catalog.read_bytes())["release"]
    tag = "v" + previous
    tools = runpy.run_path(str(v.public / "pack/pieces.py"))
    shelves = tools["Shelves"](feed, cache or v.out / "cache")
    key, = (name for name in tools["LISTS"] if name in shelves.files[tag])
    raw = shelves.bytes_of(tag, key)
    doc = json.loads(raw)
    entry, = (row for row in doc["files"] if row["path"] == "catalog.json")
    if doc["tag"] != tag or doc["version"] != previous or entry["sha256"] != tools["sha256_file"](str(catalog)):
        raise ValueError("The published inventory and the comparison pack differ")
    path = v.out / "previous.json"
    path.write_bytes(raw)
    return path


def stage_release(v, checks, feed=None, cache=None):
    """Package a complete series root or a patch, then measure each upgrade."""
    tools, stage = v.public / "pack", v.out / "stage"
    notes = v.public / f"docs/releases/{v.number}.md"
    python = [*PY[:2], "-I", *PY[2:]]
    whole = whole_release(v.number)
    if whole:
        # The previous inventory separates old ZIP members from new ones.
        # It is never a download dependency of a standalone X.Y.0.
        full = v.out / "transport"
        previous = previous_manifest(v, feed, cache)
        if not checks.ask("manifest", *python, tools / "make_manifest.py", v.pack, "--out", full,
                          "--tag", "v" + v.number, "--version", v.number, "--previous", previous):
            return
        command = [tools / "cumulative.py", full, stage, "--notes", notes]
    else:
        command = [tools / "pieces.py", "stage", v.pack, stage, "--version", v.number, "--notes", notes]
    if not checks.ask("stage", *python, *command, last=4):
        return
    for index, old in enumerate(v.before):
        short = old.name[-5:].replace("_", "")[1:]
        flags = ["--check-reuse"] if whole and index == 0 else []
        checks.ask(f"weight{short}", *PY, TOOLS / "komp_update_weight.py", old, v.pack, stage,
                   v.out / f"weight{short}.json", *flags)


def mod_list(v, write=False):
    # Older release trees have only readme_builds. A missing checker in a
    # version that ships it must fail before the candidate directory is made.
    tool = "tools/pack050/readme_mods.py"
    if v.check_mods:
        sp.run([*PY, tool, *(["write"] if write else [])], cwd=v.private, check=True, env=v.env)


def texts(number):
    v = Version(number)
    if json.loads((v.public / "docs/guide/chapters.json").read_bytes())["version"] != number:
        raise SystemExit(f"Set the guide version to {number} before rendering it")
    sp.run([*PY, "tools/pack050/readme_builds.py", "write"], cwd=v.private, check=True, env=v.env)
    mod_list(v, write=True)
    sp.run(["node", str(v.public / "docs/guide/render.cjs")], cwd=v.private, check=True, env=dict(v.env, KUIPS_ROOT=str(KUMM.parent / "KUIPS")), stdout=sp.DEVNULL)
    code = sp.run([*PY, TOOLS / "komp_guide_check.py", guide(v), v.public / "docs/guide"], env=v.env).returncode
    print("to be committed:\n" + ("\n".join(v.dirty()) or "nothing"))
    return code


def make(number, name):
    v = Version(number, name)
    if v.dirty():
        raise SystemExit("not clean:\n" + "\n".join(v.dirty()))
    if v.out.exists():
        raise SystemExit(f"{v.out} is there already")
    # Before the long work: a guide with old numbers would lie inside of the finished pack.
    mod_list(v)
    for command in ([*PY, "tools/pack050/readme_builds.py"], [*PY, TOOLS / "komp_guide_check.py", guide(v), v.public / "docs/guide"]):
        done = sp.run([*map(str, command)], cwd=v.private, env=v.env, capture_output=True, text=True, encoding="utf8", errors="replace")
        if done.returncode:
            raise SystemExit((done.stdout + done.stderr)[-1500:] + "\nrun `texts` first and commit what it has written")
    v.out.mkdir(parents=True)
    heads = [git(half, "rev-parse", "--short", "HEAD") for half in (v.private, v.public)]
    (v.out / "commits.txt").write_text(f"private {heads[0]} dirty 0 · public {heads[1]} dirty 0 · {time.strftime('%H:%M:%S')}\n", "utf8")
    say("composing", number, name, "of private", heads[0], "and public", heads[1])
    checks = Checks(v)
    if not checks.ask("build", *PY, "tools/pack050/build.py", v.base, GAME, v.pack, last=3):
        return checks.end()
    recipe = runpy.run_path(str(v.public / "pack/make_manifest.py"))["sha256_file"](v.pack / "catalog.json")[:12]
    (v.out / "recipe.txt").write_text(recipe + "\n", "utf8")
    say("recipe", recipe, v.pack)
    finished = {"PACK": str(v.pack)}

    checks.side_by_side(
        lambda: stage_release(v, checks),
        lambda: checks.ask("perffix", *PY, TOOLS / "komp_perffix_latest.py", v.pack),
        lambda: checks.ask("archive_order", *PY, "tools/archive_order.py", v.pack),
        lambda: checks.ask("owners", *PY, "tools/pack050/owners.py", "list", v.pack),
        *((lambda t=t: checks.ask(t.stem, *PY, t, env=finished)) for t in (Path("tools/pack050/test_teachers.py"), Path("tools/pack050/test_restore.py"),
          Path("tools/pack050/test_nexus_mods.py"), Path("tools/test_archive_order.py"), Path("tools/pack050/test_readme_builds.py"))),
        lambda: checks.ask("test_build", *PY, "tools/pack050/test_build.py"))
    return checks.end()


def game_runs():
    return b"OblivionRemastered" in sp.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True).stdout


def lock(*words):
    done = sp.run(["node", str(KUMM.parent / "_tools/machine-lock.mjs"), *words], capture_output=True, text=True, encoding="utf8")
    return done.returncode, done.stdout.strip()


def updates(number, name, *words):
    how = words[:1] == ("short",)
    rest = words[1:] if how else words
    if rest and (len(rest) != 2 or rest[0] != "--join"):
        raise SystemExit(__doc__)
    if rest:
        seen = lock("status")[1]
        if not seen.startswith(f"BUSY {rest[1]} "):
            raise SystemExit(f"nothing was started, {rest[1]} does not hold the machine. {seen}")
        return run_updates(number, name, how)
    code, seen = lock("take", "--who", "komp-candidate", "--what", f"updates to {number} {name}", "--minutes", "15")
    if code:
        raise SystemExit(f"nothing was started. {seen}")
    try:
        return run_updates(number, name, how)
    finally:
        lock("release", "--who", "komp-candidate")


def run_updates(number, name, how):
    v = Version(number, name)
    whole = whole_release(number)
    if not (v.out / "stage" / ("manifest.json" if whole else "cumulative.json")).is_file():
        raise SystemExit(f"{name} has no stage, make it first")
    if game_runs():
        raise SystemExit("the game is open, a launcher refuses to work beside it, nothing was started")
    here = WORK / f"updates{v.digits}"
    here.mkdir(exist_ok=True)
    pieces = runpy.run_path(str(v.public / "pack/pieces.py"))
    pages = json.loads(sp.run(["gh", "api", "--paginate", "--slurp", f"repos/{pieces['REPO']}/releases?per_page=100"], check=True, capture_output=True).stdout)
    # The stands read the live list and the list of files of every pack in it. A work folder for each run, they lay their game folders into it.
    (here / "feed.json").write_text(json.dumps([r for page in pages for r in page]), "utf8")
    shelves = pieces["Shelves"](here / "feed.json", here / "cache")
    lists = {f"m{tag[1:]}.json": shelves.bytes_of(tag, next(n for n in pieces["LISTS"] if n in files))
             for tag, files in shelves.files.items() if any(n in files for n in pieces["LISTS"])}
    checks = Checks(v)

    def stand(name, script, *words, last):
        folder = here / name
        folder.mkdir(exist_ok=True)
        (folder / "feed.json").write_bytes((here / "feed.json").read_bytes())
        for file, raw in lists.items():
            (folder / file).write_bytes(raw)
        return lambda: checks.ask(name, *PY, TOOLS / script, folder, *words, last=last)

    newest, *older = v.before
    label = lambda pack: pack.name[-5:].replace("_", "")[1:]  # noqa: E731
    staged = (v.out / "stage", v.pack)
    reader = "komp_updates_whole.py" if whole else "komp_updates_live.py"
    clients = sorted(LAUNCHERS.glob("*/KrinikOblivionLauncher_*.exe" if whole else "0.5.*/KrinikOblivionLauncher_*.exe"))
    if not clients:
        raise SystemExit("No launcher binaries for the update checks")
    jobs = [stand(f"upd{label(newest)}", "komp_updates_real.py", newest, *staged, *(["--short"] if how else []), last=5),
            stand("live", reader, *staged, *clients, last=1)]
    if not how:
        jobs += [stand(f"upd{label(p)}", "komp_updates_real.py", p, *staged, last=5) for p in older]
        jobs += [stand(f"upd{label(newest)}f", "komp_updates_real.py", newest, *staged, "--fixed", last=5)]
    checks.side_by_side(*jobs)
    return checks.end()


def diff(a, b):
    def rows(folder):
        c = json.loads((Path(folder) / "catalog.json").read_text("utf8"))
        return {(p["id"], p["language"], p.get("voice")): {c["artifacts"][k]["path"]: c["artifacts"][k]["sha256"] for k in p["artifacts"]}
                for p in [*c["profiles"], *c["voiceVariants"]]}

    x, y, seen = rows(a), rows(b), {}
    assert x.keys() == y.keys(), ("the variants are others", x.keys() ^ y.keys())
    for variant in x:
        for path in x[variant].keys() | y[variant].keys():
            one, two = x[variant].get(path), y[variant].get(path)
            if one != two:
                seen.setdefault((path, "new  " if one is None else "gone " if two is None else "other"), set()).add(" ".join(variant[:2]))
    for (path, how), who in sorted(seen.items()):
        print(how, path, "·", ", ".join(sorted(who)))
    print(len(seen), "files")
    return 0


if __name__ == "__main__":
    steps = {"texts": (texts, 1, 1), "make": (make, 2, 2), "updates": (updates, 2, 5), "diff": (diff, 2, 2)}
    step, *rest = sys.argv[1:] or [""]
    if step not in steps or not steps[step][1] <= len(rest) <= steps[step][2]:
        raise SystemExit(__doc__)
    sys.exit(steps[step][0](*rest))
