"""Which release holds the mod of a card: every ideas/oblivion/nexus-<N>.md against the lists of mods of the public packs.

komp_cards.py <public repository> [next mods.json]          one line for each card: in the pack since ..., left with ..., never
komp_cards.py <public repository> [next mods.json] write    puts the table between its marks into ideas/oblivion/README.md

The lists are read from the tags v0.4.0 and later, docs/guide/mods.json, by the number in the address of the mod. The optional last list
is a pack that is not released yet. A card says why a mod was wished and read, this table says whether a player has it: before a mod is
proposed to Nikolai its line here is read. [OWNER] 24 December 2026 20:21 Minsk, he was offered a thing that had been public for days.
"""
import json
from pathlib import Path
import re
import subprocess
import sys

IDEAS = Path(__file__).resolve().parents[2] / "ideas/oblivion"
# What a list of mods cannot say. Sources: OblivionRemastered plans 96 and 104 with his words of 12 to 14 December 2026, interviews 044 and 054,
# the notes of 0.4.0 to 0.4.5, the cards of 23 December, interview 063 of 25 December. A number that enters a pack loses its line here by itself, the list wins.
OURS = {58: "KrinikOblivionDifficultySettings, 0.4.3", 377: "KrinikCast, 0.4.0", 1458: "KrinikOblivionCharacterSaver, 0.4.0",
        1921: "KrinikOblivionStealth, 0.4.3", 1971: "KrinikOblivionGraphics, 0.4.2", 2303: "KrinikOblivionGraphics, 0.4.2",
        2656: "KrinikOblivionSmartSoulGems, 0.4.5", 2745: "KrinikOblivionCombat, 0.4.3", 3289: "KrinikOblivionDialogueNames, 0.4.3, the name alone",
        3354: "KrinikOblivionSlowMotion, 0.4.1", 3484: "KrinikOblivionMagicAltars, 0.4.5", 4041: "KrinikOblivionChameleon, 0.4.2",
        4498: "KrinikOblivionStealth, 0.4.3", 5758: "KrinikOblivionMagicLight, 0.4.1", 5780: "KrinikOblivionChameleon, 0.4.2",
        5889: "KrinikOblivionTweaks, 0.4.5"}
YES = {384: "for 0.4.8, 25 December, he looks at it first",
       732: "for 0.4.8, 25 December",
       1701: "for 0.4.8, 25 December, campfires alone",
       2716: "for 0.4.8, 25 December",
       2954: "for 0.4.8, 25 December, our own",
       2967: "for 0.4.8, 25 December",
       3787: "for 0.4.8, 25 December",
       3944: "for 0.4.8, 25 December",
       3950: "for 0.4.8, 25 December",
       4428: "for 0.4.8, 25 December",
       259: "for 0.4.9, 25 December",
       1496: "for 0.4.9, 25 December",
       1834: "for 0.4.9, 25 December",
       3433: "for 0.4.9, 25 December",
       3967: "for 0.4.9, 25 December",
       4171: "for 0.4.9, 25 December",
       5505: "for 0.4.9, 25 December, our own",
       5672: "for 0.4.9, 25 December, our own",
       5797: "for 0.4.9, 25 December, our own, four times farther",
       5868: "for 0.4.9, 25 December, our own",
       309: "for 0.5.0, 25 December, rare Daedra",
       2207: "for 0.5.0, 25 December",
       2228: "for 0.5.0, 25 December",
       2792: "for 0.5.0, 25 December",
       2973: "for 0.5.0, 25 December",
       4028: "for 0.5.0, 25 December",
       4040: "for 0.5.0, 25 December, a limit and seven days",
       4173: "for 0.5.0, 25 December",
       1797: "for 0.5.1, 25 December",
       2727: "for 0.5.1, 25 December, he looks at it first",
       2892: "for 0.5.1, 25 December",
       3876: "for 0.5.1, 25 December",
       4043: "for 0.5.1, 25 December, the Elven Gardens alone",
       4405: "for 0.5.1, 25 December",
       4497: "for 0.5.1, 25 December"}
NO = {234: "25 December", 833: "25 December", 2269: "25 December", 2357: "25 December, the price of a sheep", 3776: "25 December, his chain of bottles", 3782: "25 December, a reference for our Marksman", 5865: "25 December, no fault on our version of the game", 2118: "4405 holds all four of Lived In", 3125: "4405 holds all four of Lived In", 3488: "4405 holds all four of Lived In",
      4049: "4405 holds all four of Lived In", 157: "13 December", 182: "13 December, levels of our own", 998: "23 December", 1365: "13 December", 1791: "13 December", 2466: "13 December",
      2499: "13 December, levels of our own", 3786: "not for now, 23 December", 4046: "13 December", 5349: "23 December", 5763: "23 December",
      5880: "put off, 23 December"}
# In Full since 0.4.1 at the latest and in no list before 0.4.6, KUMM bugs/291.
UNLISTED = {1201, 2440}

BEGIN, END = "<!-- komp_cards -->", "<!-- /komp_cards -->"


def numbers(mods):
    """Nexus numbers of a list, a row of ours names the mods it replaced nowhere, so it has none."""
    found = {re.search(r"/mods/(\d+)", m.get("url", "")) for m in mods}
    return {int(m[1]) for m in found if m}


def packs(repository, coming=None):
    def git(*args):
        return subprocess.run(["git", *args], cwd=repository, capture_output=True, check=True).stdout.decode("utf8")

    tags = sorted((t for t in git("tag").split() if re.fullmatch(r"v\d+\.\d+\.\d+", t)), key=lambda t: [int(x) for x in t[1:].split(".")])
    lists = []
    for tag in tags:
        if "docs/guide/mods.json" in git("ls-tree", "-r", "--name-only", tag, "docs/guide").split():
            lists.append((tag[1:], numbers(json.loads(git("show", f"{tag}:docs/guide/mods.json")))))
    if coming:
        lists.append(("the next pack", numbers(json.loads(Path(coming).read_text("utf8")))))
    return lists


def state(number, lists):
    has = [name for name, ids in lists if number in ids]
    if not has or has[-1] != lists[-1][0] and number in OURS:
        for table, words in ((OURS, "our own"), (YES, "🎯 he wants it, in no pack"), (NO, "he does not take it")):
            if number in table:
                return f"{words}: {table[number]}"
        return "in no pack, no decision written down"
    if has[-1] != lists[-1][0]:
        return f"{has[0]} to {has[-1]}, left the pack"
    if number in UNLISTED:
        return "since 0.4.1 or earlier, listed since 0.4.6"
    return f"since {has[0]}" if has[0] != lists[0][0] else f"since {has[0]} or earlier"


def main():
    args = [a for a in sys.argv[1:] if a != "write"]
    lists = packs(args[0], args[1] if len(args) > 1 else None)
    rows = []
    for card in sorted(IDEAS.glob("nexus-*.md"), key=lambda p: int(re.search(r"\d+", p.name)[0])):
        number = int(re.search(r"\d+", card.name)[0])
        title = next(l for l in card.read_text("utf-8-sig").splitlines() if l.startswith("# "))[2:]
        title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title).split(" · ")[0]
        title = re.sub(r"^(Nexus )?\d+\s*[·:—-]\s*", "", title).strip()
        rows.append((number, title, card.name, state(number, lists)))
    if "write" not in sys.argv:
        for number, title, _, where in rows:
            print(f"{number:5}  {where:28}  {title}")
    carded = {n for n, *_ in rows}
    print(len(rows), "cards,", sum(w.startswith("since") for *_, w in rows), "in", lists[-1][0] + ",",
          ", ".join(f"{sum(mark in w for *_, w in rows)} {name}" for mark, name in (
              ("left the pack", "left"), ("our own: Krinik", "done by a mod of ours"), ("he wants", "wanted and in no pack"),
              ("he does not", "refused"), ("no decision", "without a decision"))) + ". In the pack without a card:",
          " ".join(map(str, sorted(lists[-1][1] - carded))))
    if "write" in sys.argv:
        page = IDEAS / "README.md"
        text = page.read_bytes().decode("utf8")
        head = "| Nexus ID | Mod | Does a player have it |\n|---:|---|---|\n"
        table = head + "".join(f"| {n} | [{t}]({f}) | {w} |\n" for n, t, f, w in rows)
        assert text.count(BEGIN) == text.count(END) == 1, "the marks are missing in README.md"
        before, rest = text.split(BEGIN)
        page.write_bytes((before + BEGIN + "\n" + table + END + rest.split(END)[1]).encode("utf8"))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main()
