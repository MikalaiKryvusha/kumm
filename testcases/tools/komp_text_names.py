"""The names of things, people and places in our Russian release texts against the names the Russian game shows. Round thirteen of 0.6.0, audit82: «вампирская пыль» stood in
the notes, the guide and the README, the bag of the player says «Прах вампира», and nobody finds a thing under a name it does not have.

  komp_text_names.py EN.json RU.json GITHUB [VERSION]   two tables {key: text} of a composed pack and the public tree. Notes, guide and README, every pair of paragraphs
  komp_text_names.py selftest                           the fault of round thirteen has to be found, the repaired sentence has to pass

How: every name of the English tables that stands in an English paragraph is looked up by its key in the Russian table, one of its Russian names has to stand in the Russian
paragraph, compared by the beginnings of its words, so the case endings do not matter. What differs is printed once with its paragraph, a person decides. Exit 1 when something is printed.
GAP: a name our English text does not use either is not seen, nor is a word of the menu of a mod that stands in no table.
Work: one read of five files, a few seconds, no game.
[TESTED: 2027-01-02 · the fault of round thirteen in the selftest, four names found in the texts of d67 · testcases/reports/2027-01-02_coord77.md]
"""
import collections
import json
from pathlib import Path
import re
import sys

WORD = re.compile(r"[A-Za-zÀ-ÿ’'\-]+")
# Words of the language that are names of something in the tables too, a paragraph that uses them names nothing.
COMMON = {"the", "a", "an", "of", "and", "in", "on", "to", "for", "with", "from", "is", "are", "it", "you", "your", "i", "no", "yes", "full", "new", "load", "save", "continue", "back"}


def clean(text):
    """The words alone: no markup, no link, no code."""
    text = re.sub(r"`[^`]*`|<[^>]*>|\]\([^)]*\)|https?://\S+|[*_\[\]#|]", " ", text)
    return re.sub(r"\s+", " ", text).replace("'", "’").strip()


def names(en, ru):
    """{english name in small letters: {russian names}} of every short text that has a Russian twin."""
    out = collections.defaultdict(set)
    for key, text in en.items():
        other, text = ru.get(key), clean(str(text))
        if not other or not 3 < len(text) < 46 or re.search(r"[.!?:{}%]", text) or not text[0].isupper() or not re.search("[А-Яа-яЁё]", str(other)):
            continue
        if len(WORD.findall(text)) <= 5:
            out[text.lower()].add(clean(str(other)))
    return out


def stems(name):
    """A pattern for every word of a name: its beginning without the ending, a vowel that comes and goes in the last syllable may be there or not, камень and камня, бутылка and бутылок."""
    words = [w.lower().replace("ё", "е") for w in re.findall(r"[А-Яа-яЁё]+", name)]
    out = []
    for w in [w for w in words if len(w) > 3] or words:
        stem = re.sub(r"(?:ый|ий|ой|ая|яя|ое|ее|ые|ие)$", "", w) if len(w) > 5 else w
        stem = stem.rstrip("аеиоуыэюяйь") if len(stem.rstrip("аеиоуыэюяйь")) > 2 else stem
        vowel = re.fullmatch(r"(.{2,})[ео]([^аеиоуыэюяйь])", stem)
        twin = re.fullmatch(r"(.{2,}[^аеиоуыэюяйь])ь?([^аеиоуыэюяйь])", stem)
        out.append(re.escape(vowel[1]) + "(?:[ео]|ь)?" + vowel[2] if vowel else re.escape(twin[1]) + "[ео]?" + twin[2] if twin else re.escape(stem))
    return out


def stands(name, low):
    return all(re.search(r"(?<![а-я])" + s, low) for s in stems(name))


def faults(english, russian, table):
    """(english name, russian names) of every name of the English paragraph that its Russian twin calls something else."""
    words, low = clean(english).split(" "), clean(russian).lower().replace("ё", "е")
    bare = [re.sub(r"^[^\w]+|[^\w]+$", "", w) for w in words]
    at, out = 0, []
    while at < len(words):
        for size in range(min(6, len(words) - at), 0, -1):
            part = bare[at:at + size]
            if any(re.search(r"[.,;:!?)]$", w) for w in words[at:at + size - 1]):
                continue
            name = " ".join(part).lower()
            capital = part[0][:1].isupper() and (at > 0 and not re.search(r"[.!?:]$", words[at - 1]))
            found = table.get(name) or (table.get(re.sub(r"s$", "", name)) if size > 1 or capital else None)
            if not found or (size == 1 and (not capital or name in COMMON)):
                continue
            if not any(stands(x, low) for x in found):
                out.append((" ".join(words[at:at + size]), sorted(found)[:4]))
            at += size - 1
            break
        at += 1
    return out


def pairs(github, version):
    """(where, english, russian) of the notes, the guide and the README."""
    def halves(lines, first, second):
        a, b = lines.index(first), lines.index(second)
        one, two = [[x for x in part if x.strip(" -")] for part in (lines[min(a, b):max(a, b)], lines[max(a, b):])]
        ru, en = (one, two) if first == "## Русский" else (two, one)
        return ru, en

    notes = (github / f"docs/releases/{version}.md").read_text("utf8").splitlines()
    ru, en = halves(notes, "## Русский", "## English")
    if len(ru) != len(en):
        sys.exit(f"notes: {len(ru)} Russian lines and {len(en)} English ones")
    yield from ((f"notes {i}", e, r) for i, (e, r) in enumerate(zip(en, ru)))

    def walk(e, r, where):
        if isinstance(e, dict):
            for k in e:
                if k in r:
                    yield from walk(e[k], r[k], f"{where}/{k}")
        elif isinstance(e, list) and isinstance(r, list) and len(e) == len(r):
            for i, (x, y) in enumerate(zip(e, r)):
                yield from walk(x, y, f"{where}/{i}")
        elif isinstance(e, str) and isinstance(r, str) and " " in e:
            yield where, e, r
    guide = json.loads((github / "docs/guide/chapters.json").read_text("utf8"))
    yield from walk(guide["en"], guide["ru"], "guide")
    yield from ((f"guide/component {c['name']}", c["en"], c["ru"]) for c in guide["krinikComponents"])
    readme = [x for x in (github / "README.md").read_text("utf8").splitlines() if x.strip()]
    english = readme.index("## What’s new in " + version)
    russian = readme.index("## Что нового в " + version)
    head = lambda rows: [i for i, x in enumerate(rows) if x.startswith("#")]  # noqa: E731
    first, second = readme[english:russian], readme[russian:]
    one, two = head(first), head(second)
    for i, (a, b) in enumerate(zip(one, two)):
        x, y = first[a:(one + [len(first)])[i + 1]], second[b:(two + [len(second)])[i + 1]]
        if len(x) == len(y):
            yield from ((f"README {second[b]} {k}", e, r) for k, (e, r) in enumerate(zip(x, y)))
        else:
            yield f"README {second[b]}", " ".join(x), " ".join(y)


def selftest():
    table = names({"LOC_FN_VampireDust": "Vampire Dust", "k": "Anvil"}, {"LOC_FN_VampireDust": "Прах вампира", "k": "Анвил"})
    english = "The game counts Vampire Dust the right way in Anvil."
    bad = faults(english, "Игра правильно подсчитывает вампирскую пыль в Анвиле.", table)
    good = faults(english, "Игра правильно подсчитывает прах вампира в Анвиле.", table)
    assert [x[0] for x in bad] == ["Vampire Dust"] and not good, (bad, good)
    print("the fault of round thirteen is found, the repaired sentence passes")


if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        sys.exit(selftest())
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    tables = [json.loads(Path(p).read_text("utf8")) for p in sys.argv[1:3]]
    table, seen, count = names(*tables), {}, 0
    for where, e, r in pairs(Path(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "0.6.0"):
        count += 1
        for name, found in faults(e, r, table):
            seen.setdefault((name.lower(), tuple(found)), []).append((where, clean(r)))
    for (name, found), places in sorted(seen.items()):
        print(f"{name} · {' | '.join(found)}\n    {len(places)} · {places[0][0]} · {places[0][1][:300]}")
    print(f"{count} pairs of paragraphs, {len(table)} names, {len(seen)} to read")
    sys.exit(bool(seen))
