"""Review a closed KOMP archive in one command, using operation times and bounded frame reads."""
import argparse
from bisect import bisect_left
from collections import Counter
from dataclasses import asdict, dataclass
from html import escape
import json
from pathlib import Path
import re
from statistics import median
import sys
from time import perf_counter

import cv2 as cv
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
# The coordinator owns the verified operation reader in the main KUMM tree.
sys.path.append(str(Path("testcases/tools/komp-scene").resolve()))
from route_timing import check, measure, read
from game_route import _classify, _quest_reply, _sample
from visual_evidence import LoadGroups, read_color
from visual_catalog import Catalog, cut


RUNS = Path(".work/coord33/runs")
FRAMES = Path("F:/ai_sandbox/KUMM_TEMP/coord34")
REPORTS = Path(".work/vision")
RUN = re.compile(r"(d19|d20)ru[0-9]+[a-z]+")
TARGETS = {"0003566E": ("00159835", "Сундук Метредель"),
           "6F002138": ("0001E116", "Сундук Метредель"),
           "6F00303A": ("00029D73", "Ящик")}


@dataclass
class Pick:
    phase: str
    status: str
    note: str
    path: str = ""
    score: float = 0
    candidates: int = 0
    delta_ms: int | None = None


class Responses:
    """Validate recorded ticket bindings with the same parsers as GameRoute."""

    def __init__(self):
        self.tickets = set()
        self.visible = None
        self.submitted = None
        self.states = []
        self.issues = []

    def parse(self, op, job, value):
        if value == "OK CONSOLE47 unavailable":
            self.states.append(f"{op} console unavailable")
            self.issues.append(f"{op} · консоль недоступна")
            return None
        args = job.get("arg")
        selector = args[1] if (job["op"] == "lua" and isinstance(args, list)
                               and len(args) == 2 and isinstance(args[1], str)) else ""
        if not (value.startswith(("OK target\t", "OK quest\t")) or
                re.match(r"[0-9a-f]{32} ", selector)):
            return phase(value)
        try:
            ticket, request = selector.split(" ", 1)
            event, echoed, *fields, end = value.split("\t")
            check(re.fullmatch("[0-9a-f]{32}", ticket) and ticket == echoed
                  and ticket not in self.tickets and end == "end", "ticket or end marker")
            self.tickets.add(ticket)
            if event == "OK target":
                check(re.fullmatch("[0-9A-F]{8}", request), "wrong target selector")
                if fields[0] != "sample":
                    check(len(fields) == 2 and fields[0] in ("changed", "ambiguous", "absent"),
                          "invalid target state")
                    self.states.append(f"{op} target {fields[0]}")
                    self.issues.append(f"{op} {fields[0]} · {fields[1]}")
                    return None
                sample = _sample(fields[1:])
                check(request in TARGETS, "unverified target")
                mounted, caption = TARGETS[request]
                state, reason = _classify(sample, request, mounted, caption, "E", "Открыть")
                flag = sample["stealing"]
                self.states.append(f"{op} target {state} · stealing={flag}")
                if state not in ("ready", "locked"):
                    self.issues.append(f"{op} {state} · {reason}")
                    return "focus", f"{request} · {state}"
                if flag != "true":
                    self.issues.append(f"{op} · stealing={flag}, красный значок требует сверки")
                    return "focus", f"{caption} · {request} · stealing={flag}"
                return ("locked" if state == "locked" else "raised"), f"{caption} · {request}"
            check(event == "OK quest", "unrecognized event")
            if request.startswith("continue "):
                check(self.visible and request == "continue " + self.visible["signature"]
                      and not self.submitted, "stale quest signature")
                data = _quest_reply(fields, sending=True, binding=self.visible["binding"])
                self.visible = None
                check(data["state"] == "submitted", "missing quest acknowledgment")
                self.submitted = data["binding"]
            else:
                check(request in ("read", "verify"), "invalid quest selector")
                data = _quest_reply(fields)
                if request == "verify":
                    check(self.submitted and data == dict(state="absent", binding=self.submitted),
                          "unconfirmed quest closure")
                    self.submitted = None
                elif data["state"] == "visible":
                    check(not self.submitted and data["button"] == ["Продолжить"] and
                          all(data["text"].count(t) == 1 for t in
                              ("Задание добавлено", "Победит лучший вор")), "quest label mismatch")
                    self.visible = data
                else:
                    self.visible = None
                    self.issues.append(f"{op} quest · {data['state']}")
            self.states.append(f"{op} quest {request.split()[0]} · {data['state']}")
            if data["state"] == "visible":
                return "quest", "Победит лучший вор · Продолжить"
        except (ValueError, KeyError, TypeError, IndexError) as error:
            self.visible = None
            self.issues.append(f"{op} · {error}")
        return None


class Timeline:
    """Map the recorder clock to file times, then check every candidate against the actual window."""

    def __init__(self, folder):
        self.folder = folder
        self.times = []
        for i, row in enumerate((folder/"time.txt").read_text("utf8").splitlines()):
            n, counter, ok, *_ = row.split()
            t = float(counter)
            check(int(n) == i and ok == "1" and np.isfinite(t) and
                  (not i or t > self.times[-1]), f"unreliable frame index at {i:04}")
            self.times.append(t)
        check(len(self.times) >= 3, "short frame index")
        offsets = [self.path(i).stat().st_mtime - self.times[i]
                   for i in (0, len(self.times)//2, len(self.times)-1)]
        check(max(offsets)-min(offsets) < 1, "frame clock drift or retimed archive")
        self.base = median(offsets)
        self.decoded = 0
        self.issues = []
        diffs = [b-a for a, b in zip(self.times, self.times[1:])]
        self.interval = median(diffs)
        self.gaps = [(i, i+1, round(dt, 3)) for i, dt in enumerate(diffs) if dt > 2*self.interval]

    def path(self, i):
        return self.folder/f"{i:04}.webp"

    def candidates(self, reply, stop):
        start = bisect_left(self.times, reply-self.base-1)
        end = min(stop, reply+2.5)
        count = 0
        for i in range(start, min(start+10, len(self.times))):
            if self.times[i]+self.base > end+1 or count == 3:
                break
            path = self.path(i)
            if not path.is_file():
                if reply <= self.times[i]+self.base < end:
                    self.issues.append(f"{path.name} · отсутствует файл")
                continue
            stamp = path.stat().st_mtime
            if abs(stamp-self.base-self.times[i]) >= 1:
                self.issues.append(f"{path.name} · расходятся метки времени")
            elif reply <= stamp < end:
                count += 1
                self.decoded += 1
                image = cv.imread(str(path))
                if image is None or image.shape != (720, 1280, 3):
                    self.issues.append(f"{path.name} · повреждён или неверный размер")
                yield path, image


def phase(value):
    """Derive the requested visual state from a real response, never from an operation ordinal."""
    if value.startswith("OK quests 1 ") and "WBP_ModernMenu_QuestAdded_C" in value:
        return "quest", "Задание добавлено · текст проверен по снимку, ответ обрезан"
    if value.startswith("OK inspect corner"):
        return "corner", "Место между столом и полкой"
    if value.startswith("OK focus "):
        ref = value.split(" ", 3)[2]
        hud = re.search(r" label (.+?) E \| Открыть \| (.+?)(?: \| (.+))?$", value)
        if (hud and hud[1] == hud[2] and hud[3] in (None, "Легкий", "Лёгкий") and
                re.fullmatch(r"[0-9A-F]{8}", ref)):
            return ("locked" if hud[3] else "raised"), f"{hud[1]} · {ref}"
        return "focus", f"{ref} · нет полного текста подсказки"
    if value.startswith("OK page|"):
        return "page", "Система"
    if "|sQuitPastMainMenu|" in value:
        return "exit", "Выход из игры"
    return None


def similarity(image, ref, boxes):
    values = []
    for box in boxes:
        a, b = cut(image, box), cut(ref, box)
        if cv.norm(a, b, cv.NORM_L1) / a.size > 12:
            return 0
        values.append(float(cv.matchTemplate(a, b, cv.TM_CCOEFF_NORMED)[0, 0]))
    return min(values)


class Reviewer:
    def __init__(self, version="d19"):
        self.catalog = Catalog()
        self.version = version
        self.hud = f"{version}/ru/1280x720/default/keyboard"
        self.menu = f"{version}/ru/1600x900/default/keyboard"
        check(("exit.question", self.menu) in self.catalog.rules, "unverified menu profile")
        self.quest = read_color(FRAMES/"d19ru47a/0882.webp")
        self.page = read_color(RUNS/"d19ru46b/menu44_page.webp")
        self.groups = LoadGroups(read_color(RUNS/"d1743ruroute45b/rows_expand_1.webp"))

    def hit(self, image, key, profile=None):
        part = self.catalog.part(key, profile or self.hud)
        return part.inspect(cut(image, part.region))

    def score(self, kind, image):
        if image is None:
            return 0
        if kind in ("page", "exit"):
            if image.shape != (900, 1600, 3):
                return 0
            if kind == "page":
                score = similarity(image, self.page, [(178, 126, 337, 40), (155, 316, 200, 36)])
                return score if score >= 0.94 else 0
            hits = [self.hit(image, "exit."+name, self.menu)
                    for name in ("question", "game", "warning", "lost", "yes", "no")]
            return min(h.score for h in hits) if all(h.kind == "match" for h in hits) else 0
        if image.shape != (720, 1280, 3):
            return 0
        if kind == "quest":
            score = similarity(image, self.quest, [(529, 230, 222, 31), (450, 302, 274, 38),
                                                   (788, 466, 126, 26)])
            return score if score >= 0.94 else 0
        if kind == "corner":
            # A sharp view is a review candidate only. Pixels cannot prove placement.
            return cv.Laplacian(image[180:540, 360:920], cv.CV_32F).var().item()
        lock, key, label, marker = (self.hit(image, name) for name in
                                    ("container.lock", "container.key", "container.open", "reticle.theft"))
        if any(h.kind != "match" for h in (key, label, marker)):
            return 0
        if lock.kind == "match" and abs(key.dy) <= 2 and abs(label.dy) <= 2 and kind != "raised":
            return min(lock.score, key.score, label.score, marker.score)
        if (lock.kind == "unknown" and lock.score < 0.70 and
                abs(key.dy+20) <= 2 and abs(label.dy+20) <= 2 and kind != "locked"):
            return min(key.score, label.score, marker.score)
        return 0

    def pick(self, root, timeline, i, kind, note):
        op = f"op{i:03}"
        first = (root/f"{op}.json").stat().st_mtime
        reply = (root/f"{op}.out").stat().st_mtime
        stop = (root/f"op{i+1:03}.json").stat().st_mtime
        result = Pick(f"{op} {kind}", "missing", note)
        if kind in ("page", "exit"):
            path = root/("menu44_page.webp" if kind == "page" else "menu44_confirm.webp")
            candidates = [(path, cv.imread(str(path)))] if (
                path.is_file() and first <= path.stat().st_mtime <= reply) else []
        else:
            candidates = timeline.candidates(reply, stop)
        for path, image in candidates:
            result.candidates += 1
            score = self.score(kind, image)
            if score > result.score:
                result.path, result.score = str(path), score
                result.delta_ms = round(1000 * (path.stat().st_mtime - reply))
                result.status = "review" if kind in ("focus", "corner") else "observed"
        if result.path and Path(result.path) == FRAMES/"d19ru47a/1111.webp":
            result.note += " · эталонный кадр"
        if not result.path:
            result.note += (" · кадр недоступен, признаки не совпали" if result.candidates else
                            " · кадр недоступен, нет снимка в пределах команды")
        return result

    def review(self, root, frames):
        tag = RUN.fullmatch(root.name)
        check(root.name == frames.name and tag and tag[1] == self.version,
              "unverified or crossed capture profile")
        metadata = measure(root)
        timeline = Timeline(frames)
        picks = []
        for n, stage in enumerate(("open_0", "expand_1")):
            path = root/f"rows_{stage}.webp"
            result = Pick(stage, "missing", "Группы сохранений")
            model = root/f"list_{stage}.txt"
            if path.exists() and model.exists():
                result.candidates = 1
                groups = self.groups.inspect(cv.imread(str(path)))
                if (groups.kind == "visible" and groups.expanded == bool(n) and
                        model.read_text("utf8").strip() == f"OK headers 5 exact slots {n}"):
                    result.path, result.status = str(path), "observed"
                else:
                    result.note += f" · {groups.kind}, проверка состояния не пройдена"
            if not result.path:
                result.note += " · кадр недоступен"
            picks.append(result)
        responses = Responses()
        for i in range(1, metadata["replies"]+1):
            value = read(root/f"op{i:03}.out")
            if not isinstance(value, str):
                continue
            state = responses.parse(f"op{i:03}", read(root/f"op{i:03}.json"), value)
            if state:
                picks.append(self.pick(root, timeline, i, *state))
        if responses.submitted:
            responses.issues.append("Нет подтверждения закрытия задания после отправки")
        if len(picks) == 2:
            responses.issues.append("Не найдено поддерживаемых ответов игры")
        return {"run": root.name, "indexed": len(timeline.times), "decoded": timeline.decoded,
                "median_interval_s": round(timeline.interval, 4), "long_intervals": timeline.gaps,
                "counts": dict(Counter(p.status for p in picks)),
                "reference_frames": 3,
                "states": responses.states, "issues": responses.issues + timeline.issues,
                "picks": [asdict(p) for p in picks]}


def render(report):
    """Reference existing images without copying or embedding their pixels."""
    rows = []
    labels = {"observed": "Видно", "review": "Нужна проверка", "missing": "Кадр недоступен"}
    for p in report["picks"]:
        path = Path(p["path"])
        image = ""
        if p["path"]:
            uri = escape(path.resolve().as_uri())
            image = f'<a href="{uri}"><img src="{uri}" alt="{escape(path.name)}">{escape(path.name)}</a>'
        elapsed = "" if p["delta_ms"] is None else f' · к ответу {p["delta_ms"]:+} мс'
        rows.append(f'<section class="{p["status"]}"><b>{labels[p["status"]]} · {escape(p["phase"])}</b>'
                    f'<p>{escape(p["note"])}{elapsed}</p>{image}</section>')
    notices = "".join(f'<li>{escape(text)}</li>' for text in report["issues"])
    states = "".join(f'<li>{escape(text)}</li>' for text in report["states"])
    intervals = ", ".join(f"{a:04}→{b:04} ({dt} с)" for a, b, dt in report["long_intervals"])
    counts = " · ".join(f"{labels[status]} {n}" for status, n in report["counts"].items())
    return f"""<!doctype html><html lang="ru"><meta charset="utf-8"><title>{escape(report["run"])}</title>
<style>body{{margin:3%;background:#151919;color:#ebe6d9;font:17px system-ui}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(520px,100%),1fr));gap:18px}}
section{{padding:16px;background:#232929}}img{{display:block;width:100%;margin-bottom:8px}}
a,b{{color:#99ded0}}.review b{{color:#ffcb72}}.missing b{{color:#ff9087}}</style>
<h1>{escape(report["run"])} · Проверка записи</h1>
<b>{counts}</b>
<p>Для сверки выбрано {report["decoded"]} кандидатов из {report["indexed"]} кадров.
Эталоны и снимки меню проверены отдельно.
Подсказка на экране не доказывает, что игрок открыл ёмкость или переложил предмет.</p>
<ul style="color:#ffcb72">{notices}</ul><ul>{states}</ul>
<details><summary>Интервалы длиннее двух медиан · {len(report["long_intervals"])}</summary>
<p>Медиана {report["median_interval_s"]} с. Долгий интервал сам по себе не доказывает потерю файла.</p>
{intervals}</details>
<main>{''.join(rows)}</main></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run")
    args = parser.parse_args()
    tag = RUN.fullmatch(args.run)
    check(tag, "Expected a supported run name")
    cv.setNumThreads(1)
    start = perf_counter()
    report = Reviewer(tag[1]).review(RUNS/args.run, FRAMES/args.run)
    REPORTS.mkdir(parents=True, exist_ok=True)
    path = REPORTS/(report["run"]+".html")
    path.write_text(render(report), "utf8")
    print(json.dumps({**report, "report": str(path), "seconds": round(perf_counter()-start, 3)},
                     ensure_ascii=False))
    return int(bool(report["issues"]) or any(p["status"] == "missing" for p in report["picks"]))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, TypeError, cv.error) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
