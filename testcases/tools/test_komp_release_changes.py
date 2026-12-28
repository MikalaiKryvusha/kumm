"""Which mods komp_release_changes.py tells apart. test_release_changes.py <the tool> [<public tree> <old pack> <new pack>]

THREAT:         a mod that came into the pack is missing from the list, so it is missing from the release notes, house rule 42a
PROVED-AGAINST: the tool of d675fbab, which cuts a name at « –» and keeps the last of two rows
GAP:            a table of another shape, a mod without a number at Nexus that changes its name
ON-REAL-PATH:   the last case, 0.5.0 against the private d9, when the three folders are given

The tool runs as it is called by hand. A small git repository holds the old README under a tag, two small catalogues stand in for the packs.
"""
import json
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

tool = str(Path(sys.argv[1]).resolve())
N = "https://www.nexusmods.com/oblivionremastered/mods/"
HEAD = "| # | Mod | Author | What it does |\n|---|---|---|---|\n"
failed = 0


def git(folder, *words):
    sp.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=none", *words], cwd=folder, check=True, capture_output=True)


def readme(rows):
    number = lambda i, cell: "" if cell.startswith("Part") else f" {i}"
    half = HEAD + "".join(f"|{number(i, cell)} | {cell} | A | {words} |\n" for i, (cell, words) in enumerate(rows, 1))
    return half + "\n## Что нового в 0.0\n\n" + half


def nexus(name, number, mark="", stamp=""):
    return f"[{name}{mark}]({N}{number}){stamp}"


def run(old, new, first=""):
    with tempfile.TemporaryDirectory() as folder:
        tree = Path(folder)
        git(tree, "init", "-q")
        (tree / "README.md").write_text(first + readme(old), encoding="utf8", newline="\n")
        git(tree, "add", "README.md")
        git(tree, "commit", "-qm", "old")
        git(tree, "tag", "v1")
        (tree / "README.md").write_text(readme(new), encoding="utf8", newline="\n")
        pack = {"profiles": [{"id": i, "language": l, "voice": v, "artifacts": []} for i, l, v in (("full", "en", "original"), ("fixed", "ru", "SynthVoiceRu"))], "voiceVariants": [], "artifacts": {}}
        (tree / "catalog.json").write_text(json.dumps(pack), encoding="utf8")
        return call(tree, tree, "v1", tree)


def call(*words):
    done = sp.run([sys.executable, "-B", "-X", "utf8", tool, *map(str, words)], capture_output=True, text=True, encoding="utf8")
    said = {"+": [], "-": [], "~": []}
    for line in done.stdout.split("FILES")[0].splitlines():
        m = re.match(r"  ([+~-]) (.*)", line)
        if m:
            said[m[1]].append(m[2].split(" | ")[0].strip())
    return done.returncode, said, done.stdout + done.stderr


def case(name, old, new, right, first=""):
    global failed
    code, said, everything = run(old, new, first)
    try:
        ok = right(code, said, everything)
    except Exception:
        ok = False
    failed += not ok
    print("pass" if ok else "FAIL", name, "" if ok else f"| exit {code} {said}")


stay = (nexus("Stays", 1), "It stays.")
none = {"+": [], "-": [], "~": []}
case("smoke: one mod came, one went, one has a new sentence",
     [stay, (nexus("Went", 2), "x"), (nexus("Other", 3), "was so")], [stay, (nexus("Came", 4), "y"), (nexus("Other", 3), "is so")],
     lambda c, s, e: c == 0 and s == {"+": ["Came"], "-": ["Went"], "~": ["Other"]} and "was so" in e and "is so" in e)
case("two mods with one beginning before the dash", [stay], [stay, (nexus("ORWO – Overhaul", 2207), "beasts"), (nexus("ORWO – Ghosts", 4028), "ghosts")],
     lambda c, s, e: c == 0 and s["+"] == ["ORWO – Overhaul", "ORWO – Ghosts"] and "beasts" in e and "ghosts" in e)
case("equal names, two numbers", [stay], [stay, (nexus("Lamps", 10), "by A"), (nexus("Lamps", 11), "by B")],
     lambda c, s, e: c == 0 and s["+"] == ["Lamps", "Lamps"] and "by A" in e and "by B" in e)
case("equal names, one of the two goes", [stay, (nexus("Lamps", 10), "by A"), (nexus("Lamps", 11), "by B")], [stay, (nexus("Lamps", 11), "by B")],
     lambda c, s, e: c == 0 and s == {**none, "-": ["Lamps"]} and "by A" in e)
case("one name, the number of another author", [stay, (nexus("Lamps", 10), "same words")], [stay, (nexus("Lamps", 11), "same words")],
     lambda c, s, e: c == 0 and s == {"+": ["Lamps"], "-": ["Lamps"], "~": []})
case("the mark comes, the mod is the same", [stay, (nexus("Lamps", 10), "light")], [stay, (nexus("Lamps", 10, " · Krinik Modified"), "light")],
     lambda c, s, e: c == 0 and s == {**none, "~": ["Lamps -> Lamps · Krinik Modified"]} and "      was" not in e)
case("the mark goes together with the sentence", [stay, (nexus("Lamps", 10) + " · Russian text only", "old words")], [stay, (nexus("Lamps", 10), "new words")],
     lambda c, s, e: c == 0 and s == {**none, "~": ["Lamps · Russian text only -> Lamps"]} and "old words" in e and "new words" in e)
case("another version and date alone say nothing", [stay, (nexus("Lamps", 10, stamp="<br>1.0 · 1 Dec"), "light")], [stay, (nexus("Lamps", 10, stamp="<br>1.1 · 2 Dec"), "light")],
     lambda c, s, e: c == 0 and s == none)
case("a mod of ours has no number, its link moves", [stay, ("[KrinikX](mods/A/)<br>1", "one")], [stay, ("[KrinikX](mods/B/)<br>2", "two")],
     lambda c, s, e: c == 0 and s == {**none, "~": ["KrinikX"]})
case("a part of a mod has an empty number in the table", [stay], [stay, ("PartOfOurs<br>1.0", "helps")],
     lambda c, s, e: c == 0 and s["+"] == ["PartOfOurs"] and "helps" in e)
case("the second table of our modules, 0.4.1 to 0.4.6", [stay, ("[KrinikX](mods/X/)", "one")], [stay, ("[KrinikX](mods/X/)", "two")],
     lambda c, s, e: c == 0 and s == {**none, "~": ["KrinikX"]} and "one" in e, "| Name | What it does | Version |\n|---|---|---|\n| KrinikX | short words | 1 |\n\n")
case("one number twice is refused aloud", [stay], [stay, (nexus("First", 10), "a"), (nexus("Second", 10), "b")],
     lambda c, s, e: c != 0 and "First" in e and "Second" in e)
case("a numeric local name is distinct from a Nexus ID", [stay], [stay, ("10", "ours"), (nexus("Torch", 10), "another")],
     lambda c, s, e: c == 0 and s["+"] == ["10", "Torch"])
if sys.argv[2:]:
    tree, before, now = sys.argv[2:5]
    code, said, everything = call(before, now, "v0.5.0", tree)
    new = [x for x in said["+"] if x.startswith("ORWO")]
    ok = code == 0 and len(new) == 2 and len(said["+"]) == 23 and "Changes the regional wildlife lists" in everything
    failed += not ok
    print("pass" if ok else "FAIL", f"0.5.0 against today: {len(said['+'])} came, {len(said['-'])} went, {len(said['~'])} changed, ORWO {len(new)}")
print("failed:", failed)
raise SystemExit(bool(failed))
