"""Print Agni's shot list or review an already closed branch. Never drive the game."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from types import SimpleNamespace


SCENE = Path("testcases/tools/komp-scene")
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(SCENE.resolve())]
from route_timing import check, measure, read


TOPICS = {"control": 0x55E0, "truth": 0x55E4, "comfort": 0x55E6}
BRANCHES = ("opening", "setup", "inspect", "take", *TOPICS)
DIALOGUE = Path(".work/coord30/world30/settlements/dialogue.csv")


def dialogue(lang):
    data = DIALOGUE.read_bytes()
    check(sha256(data).hexdigest() == "bd9932346623dd4ced97e76bdba098fbbece7c8468c10aa10c90a498a44da1d8",
          "recheck dialogue revision")
    return {int(r["topic"], 16): r for r in csv.DictReader(data.decode("utf-8-sig").splitlines())
            if r["language"] == lang}


def plan(branch, lang):
    shots = {}
    if branch == "opening":
        lines = dialogue(lang)
        return {f"{t:04X}": "Агни · " + lines[t]["choice"]
                for t in (0x4EA0, 0x4EA4, 0x4EA6, 0x4EA2)}
    if branch == "setup":
        shots.update(quest10="Начало задания, заголовок и первая запись, если появятся",
                     quest30="Обновление после дневника, если появится")
    if branch in ("setup", "inspect", "take"):
        shots["body"] = "Реман в пещере, имя и действие обыска"
        if branch != "setup":
            shots["key"] = "Окно обыска, владелец, ключ от часовни и количество"
        if branch == "take":
            shots["after"] = "То же окно после переноса ключа"
    else:
        lines = dialogue(lang)
        shots["speaker"] = "Агни в «Разбитой бочке», имя и действие разговора"
        for topic in (0x55E2, TOPICS[branch]):
            row = lines[topic]
            shots[row["topic"]] = "Варианты ответа · " + row["choice"]
            for i, line in enumerate(row["responses"].split(" / "), 1):
                shots[f'{row["info"]}.{i}'] = "Субтитры · " + line
        if branch != "control":
            shots["journal"] = "Выполненное задание и полный текст записи"
    return shots


class Binding:
    """Consume only structured observations from a single verified operation stream."""

    def __init__(self, branch, lang, slot):
        import route_agni as ag
        self.branch, self.lang, self.prefix = branch, lang, slot << 24
        self.reman, self.search, self.key, self.speaker, self.talk = ag.WORDS[lang]
        self.pending = self.window = self.actor = None
        self.used, self.found = set(), {}
        self.lines = dialogue(lang)
        self.expected = plan(branch, lang)
        self.topic = None

    def consume(self, i, job, reply):
        if job["op"] != "lua" or not isinstance(reply, str):
            return
        if self.branch == "opening":
            words = reply.split("\t")
            if len(words) == 5 and words[:3] == ["OK speaker", self.speaker, "false"]:
                offers = words[4].split(" / ")
                check(all(re.fullmatch(r"[0-9]+=.+", item) for item in offers), "incomplete choices")
                labels = [item.split("=", 1)[1] for item in offers]
                for key in self.expected:
                    expected = [self.lines[int(key, 16)]["choice"]]
                    if key == "4EA2":
                        expected.append(self.lines[0x4EA3]["choice"])
                    if labels == expected:
                        self.found.setdefault(key, i)
            return
        event, *fields = reply.split("\t")
        if event not in ("OK agni", "OK visit", "OK talk", "OK quest"):
            return
        ticket, *args = job["arg"][1].split()
        check(re.fullmatch("[0-9a-f]{32}", ticket) and ticket not in self.used and
              len(fields) >= 3 and fields[0] == ticket and fields[-1] == "end", "unbound response")
        self.used.add(ticket)
        fields = fields[1:-1]
        if fields[0] in ("refused", "changed", "ambiguous", "absent", "blocked"):
            self.pending = None
            return
        if event == "OK quest":
            if self.branch != "setup" or args != ["read"]:
                return
            from game_route import _quest_reply
            popup = _quest_reply(fields)
            setup = SCENE/"agni_setup_text.json"
            if not setup.is_file():
                setup = Path(".work/ft_routes47")/setup
            words = read(setup)[self.lang]
            button = "Продолжить" if self.lang == "ru" else "Continue"
            headings = (("Задание добавлено", "Задание обновлено") if self.lang == "ru"
                        else ("Quest Added", "Quest Updated"))
            for stage in ("10", "30"):
                if (popup["text"].count(words["title"]) == popup["text"].count(words[stage]) == 1
                        and sum(popup["text"].count(h) for h in headings) == 1
                        and (stage == "30" or headings[0] in popup["text"])
                        and popup["button"] == [button]):
                    self.found.setdefault("quest"+stage, i)
        elif event == "OK agni":
            if fields[0] not in ("speaker", "body"):
                return
            mode, ref, mounted, actor, name, action, depth, wall, obstacle = fields
            target, base, title, verb = ((0x4775, "0003B302", self.reman, self.search) if mode == "body"
                                         else (0x20DC, "000234B7", self.speaker, self.talk))
            check(fields[:3] == args == [mode, f"{self.prefix|target:08X}", base] and
                  (name, action) == (title, verb) and int(actor) > 0 and
                  0 < float(depth) < 600 and 0 < float(wall) <= 600 and int(obstacle) >= 0 and
                  (actor == obstacle or float(depth) < float(wall)), "wrong or obstructed actor")
            if mode in self.expected:
                self.found.setdefault(mode, i)
        elif event == "OK visit":
            self.visit(i, args, fields)
        else:
            self.conversation(i, args, fields)

    def visit(self, i, args, fields):
        from route_agni_visit import _check_review
        tag, verb, ref, encoded, prior = args
        check(tag == "agni47" and ref == f"{self.prefix|0x4775:08X}" and
              bytes.fromhex(encoded).decode() == self.key, "wrong actor or key")
        if fields[0] != "review" or self.branch not in ("inspect", "take"):
            return
        check(prior == "-" and verb in (("open", "leave") if self.branch == "inspect"
                                       else ("open", "take", "finish")), "wrong body branch")
        probe = SimpleNamespace(prefix=self.prefix, reman=self.reman, search=self.search, key=self.key)
        view = _check_review(probe, verb, fields)
        stamp = view["origin"], view["actor"]
        check(self.actor in (None, stamp), "actor changed")
        self.actor = stamp
        if verb != "open":
            check(self.window in (None, view["window"]), "inventory replaced")
            self.window = view["window"]
        self.found.setdefault({"open":"body", "leave":"key", "take":"key", "finish":"after"}[verb], i)

    def conversation(self, i, args, fields):
        import route_agni_talk as talk
        tag, mode, ref, encoded, prior = args
        check(tag == "talk47" and ref == f"{self.prefix|0x20DC:08X}" and
              self.branch in TOPICS, "wrong speaker or branch")
        word = talk.decode(encoded)
        if fields[0] == "journal":
            path, label = map(talk.decode, fields[1:])
            check(mode == "journal" and "journal" in self.expected and "textblock" in path.lower()
                  and "questadded" not in path.lower() and re.search("quest|journal", path, re.I)
                  and word == label == talk.ag.agni326.END[self.lang], "wrong journal")
            self.found.setdefault("journal", i)
            return
        if fields[0] == "options":
            check(mode == "review" and prior == "-" and len(fields) == 2, "wrong dialogue review")
            window, subtitle, offered, visible, _ = talk.options(fields[1], word, self.speaker)
            check(self.window in (None, window), "dialogue replaced")
            self.window = window
            topic = 0x55E2 if self.topic is None else TOPICS[self.branch]
            check(self.lines[topic]["choice"] == word, "wrong dialogue choice")
            ends = {self.lines[t]["choice"] for t in (0x55E4, 0x55E6)}
            if topic == 0x55E2:
                check(not ends & offered and not any(visible[s] for s in ends), "early ending")
            else:
                wait = self.lines[0x55E0]["choice"]
                valid = (offered == {wait} and not any(visible[s] for s in ends)
                         if self.branch == "control" else ends <= offered <= ends | {wait})
                check(valid and subtitle == self.lines[0x55E2]["responses"], "wrong follow-up")
            self.pending = i+1, word, fields[1], topic
            self.found.setdefault(f"{topic:04X}", i)
            return
        if fields[0] == "speaking":
            return
        state, window, who, subtitle = fields
        check(self.window == window and talk.decode(who) == self.speaker, "changed subtitle owner")
        if state == "submitted":
            check(mode == "choose" and self.pending and self.pending[:3] == (i, word, prior),
                  "stale or unreviewed choice")
            self.topic, self.pending = self.pending[3], None
        else:
            check(state == "line" and mode == "listen" and word == self.speaker and
                  prior == window and self.topic is not None, "unbound line")
        row = self.lines[self.topic]
        for n, line in enumerate(row["responses"].split(" / "), 1):
            if talk.decode(subtitle) == line:
                check(n == 1 or f'{row["info"]}.{n-1}' in self.found, "earlier subtitle missed")
                self.found.setdefault(f'{row["info"]}.{n}', i)


def still(root, number):
    """Keep a dedicated full-size view only between identical dialogue observations."""
    initial = read(root/f"op{number:03}.out")
    for i in range(number+1, number+3):
        image = root/f"op{i:03}.webp"
        if i > number+1:
            between = root/f"op{i-1:03}.out"
            if not between.exists() or not str(read(between)).startswith("OK actions "):
                return None
        if (image.is_file() and read(image.with_suffix(".json"))["op"] == "view" and
                read(image.with_suffix(".out")) == "captured" and
                image.with_suffix(".json").stat().st_mtime <= image.stat().st_mtime <=
                image.with_suffix(".out").stat().st_mtime and
                (root/f"op{i+1:03}.out").is_file() and read(root/f"op{i+1:03}.out") == initial):
            return image
    return None


def review(run, branch, lang):
    from dataclasses import asdict
    import cv2 as cv
    import visual_series as series
    from release_frames import identity
    version = "d19" if run == "d19ru46b" and branch == "opening" else "d20"
    check(re.fullmatch(version+lang+r"[0-9]+[a-z]+", run), "unsupported run")
    root, folder = series.RUNS/run, series.FRAMES/run
    metadata = measure(root)
    check(identity(root, {}) == (version, lang), "wrong language")
    catalog = (Path(".work/komp051")/version/"catalog.json").read_bytes()
    from route_stand import D20
    pin = D20 if version == "d20" else "c233b69b7ffeaddb37c66d0dfadd29448fde06adb5175a0b8a89eae331ef1288"
    check(sha256(catalog).hexdigest() == pin, "different build")
    labels = read(root/"labels_approved.json")
    data = json.loads(catalog)
    profile, = (p for p in data["profiles"]+data["voiceVariants"]
                if (p["id"], p["language"], p["voice"]) == ("full", lang, labels["voice"]))
    bound = Binding(branch, lang, profile["plugins"].index("LI_EmpireHeart.esp"))
    for i in range(1, metadata["replies"]+1):
        bound.consume(i, read(root/f"op{i:03}.json"), read(root/f"op{i:03}.out"))
    cv.setNumThreads(1)
    timeline = series.Timeline(folder)
    picks = []
    for key, title in bound.expected.items():
        i = bound.found.get(key)
        result = series.Pick(key, "missing", title+" · нет связанного ответа")
        if i:
            result.phase = f"op{i:03} {key}"
            result.note = title+" · кадр недоступен"
            reply = (root/f"op{i:03}.out").stat().st_mtime
            stop = (root/f"op{i+1:03}.json").stat().st_mtime
            full = still(root, i) if branch == "opening" else None
            view = cv.imread(str(full)) if full else None
            if view is not None and view.shape == (2160, 3840, 3):
                result.path, result.status = str(full), "review"
                result.delta_ms = round((full.stat().st_mtime - reply)*1000)
                result.note, result.candidates = title+" · одинаковые ответы до и после снимка", 1
            for path, image in (() if result.path else timeline.candidates(reply, stop)):
                result.candidates += 1
                if image is None or image.shape != (720, 1280, 3):
                    continue
                # Sharpness ranks candidates only. The operator reads the original.
                area = image[95:650, 200:1080]
                score = cv.Laplacian(cv.cvtColor(area, cv.COLOR_BGR2GRAY), cv.CV_32F).var().item()
                if score > result.score:
                    result.score, result.path = score, str(path)
                    result.delta_ms = round((path.stat().st_mtime - reply)*1000)
                    result.status, result.note = "review", title
        picks.append(asdict(result))
    return dict(run=run, branch=branch, lang=lang, indexed=len(timeline.times), decoded=timeline.decoded,
                median_interval_s=round(timeline.interval, 4), long_intervals=timeline.gaps,
                states=[], issues=timeline.issues, picks=picks, counts=dict(series.Counter(
                    p["status"] for p in picks)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("branch", choices=BRANCHES)
    parser.add_argument("lang", choices=("ru", "en"))
    parser.add_argument("--run")
    args = parser.parse_args()
    if not args.run:
        for key, text in plan(args.branch, args.lang).items():
            print(f"{key}\t{text}")
        return 0
    import visual_series as series
    report = review(args.run, args.branch, args.lang)
    series.REPORTS.mkdir(parents=True, exist_ok=True)
    (series.REPORTS/f"{args.run}-{args.branch}.html").write_text(series.render(report), "utf8")
    print(json.dumps(report, ensure_ascii=False))
    return int(bool(report["issues"] or report["counts"].get("missing")))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, TypeError, IndexError) as error:
        sys.exit(str(error))
