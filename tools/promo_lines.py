"""No refused line and no second shout in an advertising text of the pack. The law stands in manuals/cinematography/PROMO_COPY_RU.md.

promo_lines.py <file> [<file> ...]    a speech, a list of captions, the notes of a release. Exit 1 names every fault with its line
promo_lines.py selftest               the check on texts broken on purpose

THREAT:         a line Nikolai refused comes back to him, 27 December 2026 20:08, and one shout is copied through a whole speech
PROVED-AGAINST: version 3 of the speech of film 4 as it stood at 19:53, and the texts of selftest
GAP:            it hears no foolishness. A new weak line passes, only the third reader of step 4 finds it
ON-REAL-PATH:   27 December 2026, .work/council/FINAL.md
"""
from pathlib import Path
import re
import sys

REFUSED = Path(__file__).resolve().parents[1] / "manuals/cinematography/promo_rejected.txt"
SHOUT = re.compile(r"\b[А-ЯЁA-Z]{4,}\b")


def plain(text):
    """Words alone, small, ё as е: punctuation, capitals and a line break change nothing."""
    return " ".join(re.findall(r"[0-9a-zа-я]+", text.lower().replace("ё", "е")))


def refused():
    rows = [line.split("|") for line in REFUSED.read_text("utf8").splitlines() if line.strip() and not line.startswith("#")]
    return [(plain(core), who.strip(), when.strip()) for core, who, when in rows]


def faults(text, rows=None):
    found, shouts = [], []
    for number, line in enumerate(text.splitlines(), 1):
        words = f" {plain(line)} "
        found += [f"{number}: «{core}» was refused by {who}, {when}" for core, who, when in (refused() if rows is None else rows) if f" {core} " in words]
        # A caption of a table stands in a cell of its own, so a shout in one cell is not joined to the mark of another.
        for cell in line.split("|"):
            if "!" in cell and SHOUT.search(cell):
                shouts.append((number, SHOUT.search(cell)[0], bool(re.search("[а-яё]", cell.lower()))))
    # Each language has a speech of its own, one shout is allowed in each.
    for russian in (True, False):
        mine = [s for s in shouts if s[2] == russian]
        if len(mine) > 1:
            found.append(f"{len(mine)} shouts and one is allowed: " + ", ".join(f"{word} in line {number}" for number, word, _ in mine))
    return found


def selftest():
    rows = [("клинок находит нового врага", "N", "t")]
    cases = [("За холмом твой клинок находит НОВОГО врага!", 1), ("Клинок находит... нового врага", 1), ("Найди его", 0), ("Турниры продолжаются ВЕЧНО!", 0),
             ("Турниры ВЕЧНО!\nСила растёт БЕСКОНЕЧНО!", 1), ("| продолжаются ВЕЧНО! | go on FOREVER! |", 0), ("FPS выше. Рывков меньше.", 0)]
    wrong = [(text, want, faults(text, rows)) for text, want in cases if len(faults(text, rows)) != want]
    assert not wrong, wrong
    assert len(refused()) > 15 and all(core and who and when for core, who, when in refused())
    print(f"ok, {len(cases)} texts, {len(refused())} refused lines")


if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        selftest()
    else:
        total = [(name, fault) for name in sys.argv[1:] for fault in faults(Path(name).read_text("utf8"))]
        for name, fault in total:
            print(f"{Path(name).name}:{fault}")
        print("no refused line, no second shout" if not total else f"{len(total)} faults")
        sys.exit(1 if total or not sys.argv[1:] else 0)
