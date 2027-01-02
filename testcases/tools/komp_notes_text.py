"""Are these notes of a release news for a player, or a report of our work? Asked by komp043_publish.py before `check` and `publish`, KUMM bugs/357.

  komp_notes_text.py <notes.md> [older.md older.md]   without older ones the last two releases beside the file are taken, by their numbers

It reads the text a player sees above the chapter on the installation, each language for itself. Four limits, all out of the releases 0.4.6 and 0.5.0:
a point of more than LONGEST words · a half with more words than LARGER times the larger of the two older halves · a word of our workshop · a word that frightens.
A word that is right in its place is allowed by a line `<!-- word ok: <word>, <reason> -->` in the notes.

@guard komp_notes_text
THREAT:         a page of 60 KB that tells how houses are spawned and what was not touched, public on 2 January 2027 for an hour and a half
PROVED-AGAINST: docs/releases/0.6.0.md at 89734f2 is red by all four limits, 0.5.0.md, 0.4.6.md and the page written anew are green, test_komp_notes_text.py
GAP:            a short line that gives the player nothing, a wrong fact, an invented name. A fresh reader and KRINIK see those, no program does
ON-REAL-PATH:   NOT YET
"""
from pathlib import Path
import re
import sys

LONGEST, LARGER = 60, 1.65     # 1.3 until 2 January 2027 18:20, then KRINIK asked that every repair says what was wrong before, 1.6 until 21:58, then he ordered a point of its own for the soul gems. The refused page had 2.9
INSTALL = ("### Как установить", "### Installing")
WORKSHOP = ("скрипт", "ue4ss", "процессор", "в каждом кадре", "частоте кадров", "участок мира", "догружа", "жеребьёв", "целого файла", "запись настроек", "повторной ошибке", "чёрных квадрат",
            "script", "processor", "frame rate", "every frame", "the draw names", "intact file", "black squares", "attempt to save")
UNTOUCHED = ("остаются прежними", "остался прежним", "как и прежде", "ничего не меняет", "stay as they were", "stayed as they were", "changes nothing", "keeps its original")
ORNAMENT = ("выросли нов", "новые тайны", "прибавилось опасностей", "загореться новые", "hides new secrets", "flare up")
FRIGHTENS = ("меняют города", "меняет города", "ломает", "портит", "change the towns", "breaks the")


def halves(text):
    """{language: [lines a player reads before the installation]}"""
    text = re.sub(r"(?s)<!--.*?-->", "", text.replace("\r", ""))
    out = {}
    for part in re.split(r"(?m)^## ", text)[1:]:
        name, _, body = part.partition("\n")
        for head in INSTALL:
            body = body.split("\n" + head)[0]
        body = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", lambda m: "" if m[0][0] == "!" else m[1], re.sub(r"<[^>]+>", "", body))
        out[name.strip()] = [line for line in body.split("\n") if line.strip() and "SHA-256" not in line]
    return out


def words(line):
    return len(re.findall(r"[\w’'-]+", line))


def faults(text, older):
    allowed = {w.strip().lower() for w in re.findall(r"<!-- word ok: ([^,]+),", text)}
    found, sizes = [], [{k: sum(map(words, v)) for k, v in halves(t).items()} for t in older]
    for language, lines in halves(text).items():
        size, before = sum(map(words, lines)), max((s.get(language, 0) for s in sizes), default=0)
        if before and size > LARGER * before:
            found.append(f"{language}: {size} words, the two releases before had at most {before}")
        for line in lines:
            if words(line) > LONGEST and line.lstrip().startswith("- "):
                found.append(f"{language}: a point of {words(line)} words: {line[:70]}")
            low = line.lower()
            for kind, table in (("of our workshop", WORKSHOP), ("about what was not touched", UNTOUCHED), ("that frightens", FRIGHTENS), ("for ornament", ORNAMENT)):
                found += [f"{language}: a word {kind}, «{w}»: {line[:70]}" for w in table if w in low and w not in allowed]
    return found


def before(path):
    """The two releases of the pack before this one, out of the same folder."""
    number = lambda p: tuple(map(int, p.stem.split(".")))
    every = sorted((p for p in path.parent.glob("*.md") if re.fullmatch(r"\d+\.\d+\.\d+", p.stem) and p.stat().st_size > 5000), key=number)
    return [p for p in every if not re.fullmatch(r"\d+\.\d+\.\d+", path.stem) or number(p) < number(path)][-2:]


def main(name, *older):
    path = Path(name)
    older = [Path(p) for p in older] or before(path)
    if len(older) < 2:
        raise SystemExit("name the two releases before this one")
    found = faults(path.read_text("utf8"), [p.read_text("utf8") for p in older])
    print("\n".join(found) or "the notes are short and speak of the player")
    print("compared with", ", ".join(p.name for p in older), "· faults", len(found))
    return 1 if found else 0


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
