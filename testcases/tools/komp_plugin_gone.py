"""What the plugins of Full take out of the records of the game without saying so. The finished load order, the Bashed Patch included. Epic 180, phase 3.

  komp_plugin_gone.py <composed pack> <en|ru>     Full, original voices, five seconds. Two lists, the fields of the remaster first:
      gone   a field the game has in a record and the plugin that stands last has not. An old tool drops what it does not know: so the threat level of
             152 dungeons was lost, KUMM bug 290
      2006   a field the remaster has changed and that stands at the value of 2006 again

The sister of komp_plugin_undo.py, which asks for changes of a mod that another one takes back. Every row is a question. What the unofficial patch takes out,
scripts, conditions and packages, is its work. Placed things, REFR, ACHR and ACRE, and lines of a talk are left out.
"""
from collections import defaultdict
import json
from pathlib import Path
import runpy
import sys

UNDO = runpy.run_path(str(Path(__file__).resolve().parent / "komp_plugin_undo.py"))
FILE, GAME, DATA, stock, values, text = (UNDO[n] for n in ("FILE", "GAME", "DATA", "is_stock", "values", "text"))
FIRST = "Oblivion.esm"
SKIP = UNDO["SKIP"] | {b"DIAL"}


def load(pack, language):
    """[(name, how to read it)] of the finished load order."""
    cat = json.loads((Path(pack) / "catalog.json").read_bytes())
    profile = next(p for p in cat["profiles"] if (p["id"], p["language"]) == ("full", language))
    files = {cat["artifacts"][k]["path"]: cat["artifacts"][k] for k in profile["artifacts"]}
    order = [(n, Path(pack) / files[DATA + n]["source"] if DATA + n in files else GAME / n) for n in profile["plugins"]]
    return [(n, p) for n, p in order if p.is_file()]


def main(pack, language):
    old, game, last, known = {}, {}, {}, defaultdict(set)
    for name, path in load(pack, language):
        raw = path.read_bytes()
        form = FILE["resolver"](raw, name)
        for r in FILE["walk"](raw, name):
            if r.tag in SKIP:
                continue
            if name == FIRST:
                old[r.form] = r, form
                known[r.tag] |= {t for t, _, _ in FILE["fields"](r.body)}
            if stock(name):
                game[r.form] = r, form
            elif r.form in game:
                last[r.form] = name, r, form
    gone, back = defaultdict(list), defaultdict(list)
    for f, (name, r, form) in last.items():
        end, now = values(r, form), values(*game[f])
        first = values(*old[f]) if f in old else {}
        label = next((text(v) for v in end.get(b"EDID", ())), f"{f[1]:06X}")

        def show(v):
            return " | ".join(text(x) for x in (v or ()))[:60] or "none"
        for tag in now.keys() - end.keys():
            gone[tag not in known[r.tag], r.tag.decode(), tag.decode("latin-1"), name].append(f"{label} {show(now[tag])}")
        for tag in first.keys() | now.keys() if r.tag != b"INFO" else ():
            if first.get(tag) != now.get(tag) and end.get(tag) == first.get(tag):
                back[tag == b"FULL", r.tag.decode(), tag.decode("latin-1"), name].append(f"{label} {show(now.get(tag))} -> {show(end.get(tag))}")
    print(len(last), "records of the game end in a mod")
    for word, groups in (("gone", gone), ("2006", back)):
        print(word, sum(map(len, groups.values())), "fields")
        for (first_, tag, field, name), rows in sorted(groups.items(), key=lambda x: (x[0][0] is (word == "2006"), -len(x[1]))):
            print(f"  {word}{' REMASTER' if word == 'gone' and first_ else ''} {tag} {field} {len(rows)} · {name} · {'; '.join(rows[:3])[:240]}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
