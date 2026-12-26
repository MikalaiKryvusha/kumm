"""The lines the launcher shows while the game starts: form, doubles, length, and every name against the game's own Russian.

  komp_cyrodiil_lines.py <Cyrodiil.txt> [--wanted 300]

Reads the texts through komp_lore.py. A word that begins with a capital letter inside a Russian line has to stand in the game's texts, in any of its endings:
the endings are cut on both sides, so Анвила finds Анвил. Exit 1 on any gap. Work: one pass over the texts and one over the lines, about two seconds.
"""
import re
import runpy
import sys
from pathlib import Path

file = Path(sys.argv[1])
wanted = int(sys.argv[sys.argv.index("--wanted") + 1]) if "--wanted" in sys.argv else 300
LONG = 62
# Plain words at the beginning of a line that the texts of the game do not hold.
PLAIN = {"Газетчики", "Сестры-орки", "Чайки", "Ивы", "Садовники", "Радуга"}
rows, bad = [], []
for n, line in enumerate(file.read_text("utf8").splitlines(), 1):
    if not line.strip() or line.startswith("#"):
        continue
    parts = [p.strip() for p in line.split("|")]
    if len(parts) != 2 or not all(p.endswith("…") for p in parts):
        bad.append(f"{n}: form: {line}")
        continue
    rows.append((n, *parts))
    if len(parts[0]) > LONG or len(parts[1]) > LONG + 14:
        bad.append(f"{n}: {len(parts[0])}/{len(parts[1])} letters: {line}")
    if re.search(r"[—–]|\bснова\b", parts[0]) or re.search("[a-z]", parts[0], re.I):
        bad.append(f"{n}: a dash or a foreign letter: {parts[0]}")
for side in (1, 2):
    seen = {}
    for row in rows:
        key = row[side].lower()
        if key in seen:
            bad.append(f"{row[0]}: the same as line {seen[key]}: {row[side]}")
        seen[key] = row[0]
text = "\n".join(r for _, r, _ in runpy.run_path(str(Path(__file__).with_name("komp_lore.py")), run_name="x")["pairs"]()).replace("ё", "е")
words = set(re.findall(r"[А-Я][а-яА-Я'-]+", text))
small = set(re.findall(r"[а-я][а-яА-Я'-]+", text))
END = re.compile("(ами|ями|ого|его|ому|ему|ой|ей|ом|ем|ам|ям|ах|ях|ый|ий|ая|яя|ое|ее|ые|ие|ую|юю|ых|их|[аяоеуюыийь])$")
END = re.compile("(ами|ями|ого|его|ому|ему|ой|ей|ом|ем|ам|ям|ах|ях|ый|ий|ая|яя|ое|ее|ые|ие|ую|юю|ых|их|[аяоеуюыийь])$")
stems = {END.sub("", w) for w in words}
for n, russian, _ in rows:
    for word in re.findall(r"(?<![а-яё'-])[А-ЯЁ][а-яёА-ЯЁ'-]+", russian):
        plain = word.replace("ё", "е")
        if plain not in PLAIN and plain not in words and plain.lower() not in small and not END.sub("", plain) in stems:
            bad.append(f"{n}: not in the game: {word} · {russian}")
if len(rows) != wanted:
    bad.append(f"{len(rows)} lines, wanted {wanted}")
print("\n".join(bad))
print(len(rows), "lines, bad", len(bad), "· longest", max(len(r[1]) for r in rows), max(len(r[2]) for r in rows))
sys.exit(bool(bad))
