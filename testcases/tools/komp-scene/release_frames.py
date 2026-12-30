"""Private selection board for the 13 Full additions. Read only closed evidence and original WebP."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import sys
from time import perf_counter

import cv2 as cv

sys.path.insert(0, str(Path(__file__).resolve().parent))
import visual_series as series
import release_gaps
from route_timing import check, measure, read


MATRIX = Path(".work/coord45/npc45/release/MATRIX13.md")
TEXT = {
    "ru": ("Загрузить", "Новая игра", "Вы уверены, что хотите загрузить эту игру?"),
    "en": ("Load", "New", "Are you sure you want to load this game?"),
}
BRANCH = {"D2": 36, "B3": 36, "D1": 37, "B1": 37, "B2": 37}


def matrix(path=MATRIX):
    text = path.read_text("utf8")
    rows = re.findall(r"^\| (\d+) · (\d+) · ([^|]+?) \|", text, re.M)
    points = {int(n): label for n, _, label in rows}
    check(len(rows) == len(points) == 13 and 36 in points and 37 in points, "incomplete matrix")
    targets = {"6F00303A": 36}
    for line in text.splitlines():
        cells = [s.strip() for s in line.strip("|").split("|")]
        if cells[0] in BRANCH:
            check(len(cells) == 6 and re.fullmatch("[0-9A-F]{8}", cells[3])
                  and cells[3] not in targets, "invalid target")
            targets[cells[3]] = BRANCH[cells[0]]
    check(len(targets) == 1+len(BRANCH), "missing targets")
    return points, targets


def language(labels, question):
    fields = labels.split("|")
    check(len(fields) == 6 and fields[2] == "labels" and
          question.startswith("|".join(fields[:2])+"|dialog|"), "crossed menu session")
    words = (fields[4].split("\t")[-1], fields[5].split("\t")[-1], question.split("|")[-1].strip())
    found = [lang for lang, expected in TEXT.items() if words == expected]
    check(len(found) == 1, "unverified menu labels")
    return found[0]


def identity(root, proof):
    who = read(root/"channel-identity.json")
    labels = read(root/"labels_approved.json")
    menu = (root/"manual_0_review.txt").read_text("utf8").strip()
    lang = language(menu, (root/"manual_6_dialog.txt").read_text("utf8"))
    match = re.fullmatch(r"(d\d+)(ru|en)\d+[a-z]+", root.name)
    check(match and match[2] == lang and labels["observed"] == menu and
          labels["boot"] == who["session"], "wrong capture session")
    if proof:
        check(proof["run"] == root.name and proof["session"] == who["session"] and
              proof["receipt"] == labels["receipt"] and proof["language"] == lang
              and proof["profile"] == "full", "unbound operator evidence")
    return match[1], lang


def ray_check(root, number):
    job = read(root/f"op{number:03}.json")
    if job["op"] != "lua" or read(root/f"op{number:03}.out") != "OK ready":
        return False
    lua = "".join(job["arg"][0].split())
    return ('assert(valid(k)andk:GetConsoleVariableFloatValue("r.Lumen.Reflections.Allow")==1'
            'andk:GetConsoleVariableFloatValue("r.Lumen.HardwareRayTracing")==1)') in lua


def quality(proof, rays, preview, comparison):
    if comparison:
        return "Контрольный вид"
    if preview:
        return "Временная расстановка"
    if not rays:
        return "Нет проверки обоих лучей"
    if proof.get("owner_graphics") is not True or proof.get("diagnostic") is not False:
        return "Настройки владельца не подтверждены"
    return ""


def select(run, points, targets, proof=None, gaps=()):
    check(re.fullmatch(r"d\d+(?:ru|en)\d+[a-z]+", run), "invalid run")
    root, folder = series.RUNS/run, series.FRAMES/run
    proof = proof or {}
    build, lang = identity(root, proof)
    if series.RUN.fullmatch(run):
        report = series.Reviewer(build).review(root, folder)
        picks = report["picks"]
    else:
        measure(root)
        picks = []
    explicit = {}
    for mark in proof.get("marks", []):
        i = mark["op"]
        check(type(i) is int and i > 0 and i not in explicit,
              "unknown point or repeated mark")
        if "line" in mark:
            gap = gap_for(mark["line"], lang, mark.get("point"), gaps)
            check(mark.get("point") in points or not mark.get("point") and not gap["point"],
                  "unknown matrix point")
        else:
            check(mark["point"] in points, "unknown point")
        answer = (root/f"op{i:03}.out").read_bytes()
        check(mark["reply_sha256"] == sha256(answer).hexdigest() and mark["title"].strip(),
              "wrong observation")
        check(not any(p["phase"].startswith(f"op{i:03} ") for p in picks),
              "cannot override an automatic observation")
        filename = mark["frame"]
        check(re.fullmatch(r"\d{4,}\.webp", filename), "expected numbered WebP")
        path = folder/filename
        check((root/f"op{i:03}.out").stat().st_mtime <= path.stat().st_mtime <
              (root/f"op{i+1:03}.json").stat().st_mtime and cv.imread(str(path)) is not None,
              "frame outside observation")
        explicit[i] = mark
        picks.append(dict(phase=f"op{i:03} marked", path=str(path), note=mark["title"],
                          status="observed"))

    cards = []
    seen = set()
    for pick in picks:
        op = re.fullmatch(r"op(\d+) (\w+)", pick["phase"])
        if not op or not pick["path"] or pick["status"] != "observed":
            continue
        i, kind = int(op[1]), op[2]
        refs = {targets[r] for r in re.findall(r"\b[0-9A-F]{8}\b", pick["note"]) if r in targets}
        check(len(refs) <= 1, "ambiguous release point")
        point = next(iter(refs), None)
        if i in explicit:
            check(not point or point == explicit[i]["point"], "conflicting release point")
            point = explicit[i].get("point") or "L"+str(explicit[i]["line"])
        if not point:
            continue
        path = Path(pick["path"])
        check(path not in seen and path.is_file(), "missing or repeated source")
        seen.add(path)
        # A preview move changes the evidence for all later frames in this run.
        preview = any(str(read(root/f"op{n:03}.out")).startswith("OK preview true") for n in range(1, i))
        comparison = "6F00303A" in pick["note"]
        ray_op = proof.get("ray_op", 1)
        check(type(ray_op) is int and 0 < ray_op < i, "ray check must precede the frame")
        reason = quality(proof, ray_check(root, ray_op), preview, comparison)
        if run == "d20ru47a" and not reason:
            reason = "Контрольная запись d20"
        cards.append(dict(point=point, lang=lang, run=run, phase=f"op{i:03}", title=pick["note"],
                          source=str(path), reason=reason, line=explicit.get(i, {}).get("line")))

    # A stock quest popup alone does not establish a placement change.
    if any(c["point"] == 36 for c in cards):
        for p in picks:
            if p["phase"].endswith(" quest") and p["status"] == "observed" and p["path"] not in {
                    c["source"] for c in cards}:
                cards.append(dict(point=36, lang=lang, run=run, phase=p["phase"].split()[0],
                                  title="Дневник Гильдии воров", source=p["path"],
                                  reason="Сюжетный контекст"))
    return cards


def gap_for(line, lang, point, gaps):
    found = [g for g in gaps if g["line"] == line and g["lang"] == lang]
    check(len(found) == 1 and (not found[0]["point"] or str(point) == found[0]["point"]),
          "wrong release subject, language or point")
    return found[0]


def render(points, cards, gaps=(), history=None):
    def badge(point, lang):
        found = [c for c in cards if c["point"] == point and c["lang"] == lang]
        if not found:
            return '<span class="empty">—</span>'
        label = "Проверка" if all(c["reason"] for c in found) else "Отбор"
        return f'<a href="#p{point}{lang}">{label} · {len(found)}</a>'

    rows = "".join(f'<tr><td>{p}</td><td>{escape(name)}</td><td>{badge(p, "ru")}</td>'
                   f'<td>{badge(p, "en")}</td></tr>' for p, name in points.items())
    slots, candidates = [], 0
    sections = dict(points)
    for gap in gaps:
        line, lang = gap["line"], gap["lang"]
        matches = [c for c in cards if c.get("line") == line and c["lang"] == lang and not c["reason"]]
        candidates += int(bool(matches))
        subject = escape(gap["title"])
        if not gap["point"]:
            sections["L"+str(line)] = gap["title"]
        link = f'<a href="#slot{line}">Проверить</a>' if matches else 'Нужен материал'
        slots.append(f'<tr><td>{lang.upper()} · {line}</td><td>{subject}</td><td>{link}</td></tr>')
    gaps_html = (f'<h2>Пробелы в заметках · {len(gaps)}</h2><p>Кандидаты для сверки · {candidates}. '
                 'Снимки для диагностики остаются отдельно.</p>'
                 '<details><summary>Показать перечень по языкам</summary><table>'
                 + ''.join(slots) + '</table></details>') if gaps else ''
    provenance = ""
    if history:
        if history.get("unverified"):
            provenance = "<p>Копии настроек d20 не удалось сверить.</p>"
        else:
            restored = "Расстояние камеры восстановлено." if history["camera_restored"] else ""
            check_text = ("Команд изменения графики в журнале не найдено." if not history["commands"]
                          else "Нужно проверить команды графики.")
            provenance = (f'<p>d20ru47a · Совпали файлы настроек ({history["files"]}) и отметки об отсутствии '
                          f'({history["absent"]}). {check_text} '
                          f'{restored} Полное совпадение графики не подтверждено.</p>')
    blocks, anchored = [], set()
    for p, title in sections.items():
        for lang in TEXT:
            group = [c for c in cards if c["point"] == p and c["lang"] == lang]
            if not group:
                continue
            blocks.append(f'<section id="p{p}{lang}"><h2>{p} · {escape(title)} · {lang.upper()}</h2><div class="grid">')
            for c in sorted(group, key=lambda x: (bool(x["reason"]), x["reason"] == "Сюжетный контекст")):
                source = Path(c["source"])
                uri = escape(source.resolve().as_uri())
                state = "Диагностика" if c["reason"] else "Штатная графика"
                caption = escape(c["title"])
                ref = escape(f'{c["run"]}/{source.name}')
                choice = ('<strong>'+escape(c["reason"])+'</strong>' if c["reason"] else
                          '<label><input type="checkbox"> Выбрать для проверки</label>')
                anchor = ""
                if c.get("line") and not c["reason"] and c["line"] not in anchored:
                    anchor = f' id="slot{c["line"]}"'
                    anchored.add(c["line"])
                blocks.append(f'''<article{anchor} class="{"diag" if c["reason"] else "normal"}">
<a href="{uri}" target="_blank" rel="noopener"><img src="{uri}" alt="{caption}"></a>
<p>{state} · {escape(c["phase"])} · {ref}</p><h3>{caption}</h3>{choice}
<input type="text" aria-label="Причина выбора" placeholder="Что видно или что нужно переснять">
<button data-line="Media: {p} · {escape(title)} · Full {lang.upper()} · {ref}">В отчёт</button></article>''')
            blocks.append("</div></section>")
    return f'''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Кадры Full · 0.6.0</title>
<style>
*{{box-sizing:border-box}}body{{margin:0 auto;max-width:1340px;padding:3vw;background:#131918;color:#f5efdf;font:16px/1.5 system-ui}}
h1,h2,h3{{font-family:Georgia,serif;line-height:1.15}}h1{{font-size:clamp(34px,5vw,62px);margin:16px 0}}
a,label{{color:#a1e2cf}}strong{{color:#f3be85}}small{{letter-spacing:2px;color:#dda865}}
p,.empty{{color:#b6c4bd}}table{{width:100%;border-collapse:collapse;text-align:left}}td,th{{border-bottom:1px solid #354440;padding:7px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,405px),1fr));gap:18px}}
article{{background:#202b29;padding:14px;border-radius:8px}}img{{display:block;width:100%;aspect-ratio:16/9;object-fit:contain}}
article p{{font-size:14px;overflow-wrap:anywhere}}section{{padding-top:16px}}label,strong{{display:block}}
input[type=text],textarea{{color:inherit;background:#131918;border:1px solid #596662;padding:10px;width:100%;margin:12px 0}}
textarea{{height:120px}}button{{background:#ddbd88;color:#181e1c;cursor:pointer;border:none;padding:9px 14px;border-radius:5px}}
@media(max-width:550px){{td,th{{padding:5px 3px;font-size:13px}}}}
</style>
<small>KRINIK OBLIVION · FULL 0.6.0</small><h1>Отбор кадров</h1>
<p>Материалы для проверки остаются на стенде. Откройте оригинал и оцените свет, читаемость, ракурс и помехи.</p>
{gaps_html}{provenance}
<h2>Проверки в игре</h2>
<table><thead><tr><th>№</th><th>Пункт выпуска</th><th>RU</th><th>EN</th></tr></thead><tbody>{rows}</tbody></table>
{''.join(blocks)}
<h2>Заметки для отчёта</h2><p>Проверьте формулировку и перенесите её в журнал прогона. Страница ничего не отправляет.</p>
<textarea aria-label="Заметки для отчёта" readonly></textarea>
<script>
const notes = new Map();
for(const button of document.querySelectorAll("button")) button.onclick=()=>{{
 const card=button.closest("article"), box=card.querySelector("input[type=text]");
 if(!box.value.trim()){{box.focus();return}}
 const selected=card.querySelector("input[type=checkbox]")?.checked;
 const decision=card.classList.contains("diag")?"диагностика":selected?"на проверку":"отклонён";
 notes.set(button,button.dataset.line+" · "+decision+" · "+box.value.trim());
 document.querySelector("textarea").value=[...notes.values()].join("\\n");
 button.textContent="Обновить запись";
}};
</script></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", nargs="+")
    parser.add_argument("--matrix", type=Path, default=MATRIX)
    args = parser.parse_args()
    cv.setNumThreads(1)
    start = perf_counter()
    points, targets = matrix(args.matrix)
    coverage = release_gaps.scan()
    gaps = coverage.pop("gaps")
    check(len(args.runs) == len(set(args.runs)), "duplicated run")
    cards = []
    for run in args.runs:
        check(re.fullmatch(r"d\d+(?:ru|en)\d+[a-z]+", run), "invalid run")
        proof = series.REPORTS/f"{run}.media.json"
        cards.extend(select(run, points, targets, read(proof) if proof.exists() else {}, gaps))
    history = release_gaps.history(series.RUNS/"d20ru47a") if "d20ru47a" in args.runs else None
    output = series.REPORTS/"release-frames.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    (output.parent/"release-gaps.tsv").write_text(release_gaps.tsv(gaps), "utf8")
    output.write_text(render(points, cards, gaps, history), "utf8")
    print(json.dumps({"page": str(output), "seconds": round(perf_counter()-start, 3),
                      "points": len(points), "draft": coverage, "history": history, "cards": cards},
                     ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, cv.error) as error:
        sys.exit(str(error))
