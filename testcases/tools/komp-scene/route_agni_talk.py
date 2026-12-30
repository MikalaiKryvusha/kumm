"""Review the two Agni choices, observe complete replies and audit independent endings."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_agni as ag
import route_stand as ag_stand
from route_stand import Stand, WORK, digest, need, pre

SCRIPT = (ag.HERE/"agni_talk.lua").read_text("utf8")
TOPICS = {"control": 0x55E0, "truth": 0x55E4, "comfort": 0x55E6}


def decode(value):
    return bytes.fromhex(value).decode()


def options(raw, word, speaker):
    identity, owner, subtitle, position, rows, visible = raw.split(";")
    parts = identity.split(".")
    need(len(set(parts)) == len(parts) == 6 and all(re.fullmatch("[1-9][0-9]*", p) for p in parts),
         "invalid window")
    choices = [(int(i), decode(text)) for i, text in (row.split("=") for row in rows.split(","))]
    ids = {i for i, _ in choices}
    names = {name for _, name in choices}
    words = Counter(map(decode, visible.split(",")))
    need(decode(owner) == speaker and words[speaker] == 1, "wrong or hidden speaker")
    need(0 < len(choices) == len(names) == len(ids) < 100 and min(ids) >= 0
         and all(name and words[name] == 1 for name in names), "unconfirmed responses")
    index = int(position)
    need(0 <= index < len(choices) and choices[index][1] == word, "changed choice")
    return identity, decode(subtitle), names, words, choices[index][0]


def check_state(native, slot, carried, final=False):
    base = slot << 24
    for field, local in (("cell",0x2011), ("reference",0x20DC), ("base",0x11E4),
                         ("quest",0x4772), ("key",0x4773)):
        need(native[field] == f"{base | local:08X}", "wrong " + field)
    need(type(native["carried"]) is int and native["carried"] == carried
         and not native["ref_flags"] & 0x820, "key or speaker changed")
    expected = ("end",100) if final else ("choice" if carried else "nokey",50)
    need((native["phase"],native["stage"]) == expected and bool(native["flags"] & 2) == final,
         "unexpected stage or completion")


class Conversation:
    """The same response checks run on the live observations and their archived sequence."""

    def __init__(self, stand, branch, exchange, decide):
        self.slot, self.lang = stand.slot, stand.lang
        self.branch, self.carried = branch, int(branch != "control")
        self.speaker = ag.WORDS[self.lang][3]
        self.lines = ag.agni326.dialogue()
        self.exchange, self.decide = exchange, decide
        self.window = None
        self.player = None
        self.completed = False

    def send(self, mode, text, prior="-", *, final_possible=False):
        fields, native = self.exchange(mode, text, prior)
        self.completed = self.completed or (final_possible and native["stage"] == 100)
        check_state(native, self.slot, self.carried, self.completed)
        if self.player is None:
            self.player = native["player"]
        need(self.player == native["player"], "player changed")
        need(fields and fields[0] != "refused", "dialogue refused " + str(fields)[:150])
        return fields

    def line(self, result, state):
        tag, window, who, subtitle = result
        need(tag == state and decode(who) == self.speaker, "wrong speaker response")
        if self.window is None:
            self.window = window
        need(window == self.window, "dialogue replaced")
        return decode(subtitle)

    def topic(self, number, first):
        line = self.lines[self.lang, number]
        label = line["choice"]
        expected = line["responses"].split(" / ")
        ends = {self.lines[self.lang, n]["choice"] for n in (0x55E4, 0x55E6)}
        waiting = self.lines[self.lang, 0x55E0]["choice"]
        for _ in range(12):
            view = self.send("review", label)
            if view[0] != "speaking":
                break
            self.line(view, "speaking")
        need(len(view) == 2 and view[0] == "options", "responses did not settle")
        window, prior, offered, visible, response_id = options(view[1], label, self.speaker)
        if self.window is None:
            self.window = window
        need(self.window == window, "different menu")
        if first:
            need(not offered & ends and not any(visible[x] for x in ends), "unexpected final options")
        else:
            need(prior == self.lines[self.lang, 0x55E2]["responses"], "wrong follow-up")
            if self.carried:
                need(ends <= offered <= ends | {waiting}, "missing or extra ending")
            else:
                need(offered == {waiting} and not any(visible[x] for x in ends), "ending without a key")

        self.decide(number, label, view[1], response_id)
        finish = bool(self.carried and not first)
        result = self.send("choose", label, view[1], final_possible=finish)
        current = self.line(result, "submitted")
        heard = []
        for attempt in range(17):
            last = heard[-1] if heard else prior
            if current and current != last:
                need(len(heard) < len(expected) and current == expected[len(heard)],
                     "missed, wrong or reordered subtitle")
                heard.append(current)
            if heard == expected and (not finish or self.completed):
                return dict(topic=f"{number:04X}", response_id=response_id, choice=label, subtitles=heard)
            if attempt < 16:
                result = self.send("listen", self.speaker, window, final_possible=finish)
                current = self.line(result, "line")
        raise ValueError("unconfirmed spoken sequence or completion")

    def run(self):
        return [self.topic(0x55E2, True), self.topic(TOPICS[self.branch], False)]


def selector(slot, mode, word, prior):
    return f"talk47 {mode} {(slot << 24) | 0x20DC:08X} {word.encode().hex()} {prior}"


def bind(stand, who, sha, branch):
    return dict(identity=who, run=stand.run, recipe=stand.recipe, receipt=sha,
                lang=stand.lang, voice=stand.voice, branch=branch, operations=[])


class Talk:
    def __init__(self, probe, stand, branch, sha):
        self.probe, self.stand = probe, stand
        self.proof = bind(stand, probe.who, sha, branch)
        self.used = False
        self.pending = None
        self.until = 0

    def exchange(self, mode, word, prior):
        route = self.probe.route
        native = self.probe.state()
        index = self.probe.desk.n
        if mode == "choose":
            need(self.pending == (index, native, prior), "changed after operator review")
            self.pending = None
        elif mode == "review":
            check_state(native, self.stand.slot, int(self.proof["branch"] != "control"))
        arg = selector(self.stand.slot, mode, word, prior)
        def parse(fields):
            need(fields and fields[0] != "refused", "refused dialogue: " + repr(fields)[:150])
            return dict(state=fields[0], fields=fields)
        if mode == "choose" or not self.until:
            self.until = time.monotonic() + 35
        reply = route._exchange("talk", SCRIPT, arg, min(self.until, time.monotonic()+route.timeout), parse)
        after = self.probe.state()
        if mode in ("review", "journal"):
            need(native == after, "state changed during read")
        need(self.probe.desk.n == index+1, "wrong operation count")
        self.proof["operations"].append(dict(n=index, ticket=route.calls[-1]["ticket"], native=after))
        return reply["fields"], after

    def run(self, decide):
        need(not self.used and self.proof["branch"] in TOPICS, "spent conversation")
        self.used = True
        for path in self.probe.desk.run.glob("op*.intent"):
            row = pre.decode(path.read_bytes())
            if row["op"] == "lua":
                need(" talk47 choose " not in row["arg"][1], "prior decision in this run")
        def authorize(number, label, state, response_id):
            op = self.proof["operations"][-1]
            mark = digest(json.dumps([self.proof, state], sort_keys=True).encode())
            decision = decide(dict(topic=f"{number:04X}", response_id=response_id, choice=label,
                                   branch=self.proof["branch"], native=dict(op["native"]), decision=mark))
            need(decision == mark, "decision not given")
            self.pending = (op["n"]+1, op["native"], state)
        self.proof["answers"] = Conversation(self.stand, self.proof["branch"], self.exchange, authorize).run()
        return self.proof

    def journal(self):
        need(not self.used and self.proof["branch"] in ("truth","comfort"), "wrong journal branch")
        self.used = True
        check_state(self.probe.state(), self.stand.slot, 1, True)
        result, snapshot = self.exchange("journal", ag.agni326.END[self.stand.lang], "-")
        self.proof["journal"] = journal_text(self.stand, result, snapshot)
        return self.proof


def journal_text(stand, fields, native):
    check_state(native, stand.slot, 1, True)
    kind, path, text = fields
    name = decode(path).lower()
    need(kind == "journal" and "textblock" in name and "questadded" not in name
         and ("quest" in name or "journal" in name) and decode(text) == ag.agni326.END[stand.lang],
         "wrong journal entry")
    return decode(text)


def replay(stand, proof):
    """Check all request bodies, intent equality, order, selected labels and observed effects."""
    who, records = proof["identity"], proof["operations"]
    need(proof["run"] == stand.run and proof["recipe"] == stand.recipe
         and (proof["lang"], proof["voice"]) == (stand.lang, stand.voice), "wrong catalog or locale")
    need(who == pre.decode((stand.archive/"channel-identity.json").read_bytes()) and
         who["folder"] == str(stand.archive), "wrong archive identity")
    need(pre.decode((stand.archive/"labels_requested.json").read_bytes())["receipt"] == proof["receipt"],
         "wrong installation")
    indices = [row["n"] for row in records]
    need(indices and all(type(i) is int and 1 <= i < 500 for i in indices) and
         indices == list(range(indices[0], indices[0]+len(records))) and
         len(set(row["ticket"] for row in records)) == len(records), "non-contiguous evidence")
    pending = iter(records)

    def read(mode, word, prior):
        item = next(pending, None)
        need(item is not None, "incomplete transcript")
        ticket = item["ticket"]
        code, arg, reply = ag.agni326.operation(stand.archive, who, item["n"])
        need(re.fullmatch("[a-f0-9]{32}", ticket) and code == ag_stand.desk.o.lua(SCRIPT)[1][0]
             and arg == ticket + " " + selector(stand.slot, mode, word, prior), "different submitted choice")
        row = reply.split("\t")
        need(row[:2] == ["talk", ticket] and row[-1] == "end", "unbound response")
        return row[2:-1], item["native"]

    if "journal" in proof:
        need("answers" not in proof and proof["branch"] in ("truth","comfort"), "mixed evidence")
        result = journal_text(stand, *read("journal", ag.agni326.END[stand.lang], "-"))
        need(proof["journal"] == result, "different journal")
    else:
        need(proof["branch"] in TOPICS, "unknown branch")
        result = Conversation(stand, proof["branch"], read, lambda *_: None).run()
        need(proof["answers"] == result, "different answers")
    need(next(pending, None) is None, "extra evidence")
    return result


def compare(pairs):
    results = []
    for expected, (stand, conversation, journal) in zip(("truth", "comfort"), pairs, strict=True):
        need(conversation["branch"] == journal["branch"] == expected
             and conversation["identity"] == journal["identity"]
             and conversation["operations"][-1]["n"] < journal["operations"][0]["n"]
             and conversation["operations"][-1]["native"]["player"] == journal["operations"][0]["native"]["player"],
             "wrong branch or journal order")
        results.append((replay(stand, conversation)[1], replay(stand, journal)))
    left, right = (pair[1] for pair in pairs)
    need(left["run"] != right["run"] and left["identity"]["session"] != right["identity"]["session"]
         and (left["identity"]["pid"],left["identity"]["started"]) !=
         (right["identity"]["pid"],right["identity"]["started"])
         and all(left[key] == right[key] for key in ("lang","voice","recipe","receipt")),
         "require independent runs of the same installed profile")
    need(results[0][0]["subtitles"] != results[1][0]["subtitles"] and results[0][1] == results[1][1],
         "different common journal or identical dialogue")
    return dict(state="matched", journal=results[0][1], replies=[r[0] for r in results])


def operator(review):
    print(json.dumps(review, ensure_ascii=False), flush=True)
    return input("Approve this exact response (blank stops): ")


def cli():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("talk", "journal"):
        p = commands.add_parser(name, allow_abbrev=False)
        p.add_argument("branch", choices=tuple(TOPICS) if name == "talk" else ("truth","comfort"))
        p.add_argument("run")
        p.add_argument("lang", choices=("ru", "en"))
        p.add_argument("boot")
        p.add_argument("pid", type=int)
        p.add_argument("started")
        p.add_argument("n", type=int)
        p.add_argument("--copies", type=Path, required=True)
        p.add_argument("--sha", required=True)
        p.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
        p.add_argument("--catalog-sha")
        p.add_argument("--output", type=Path, required=True)
    commands.add_parser("compare").add_argument("files", nargs=4, type=Path)
    commands.add_parser("replay").add_argument("files", nargs=1, type=Path)
    args = parser.parse_args()
    if args.action in ("compare", "replay"):
        need(len(set(p.resolve(strict=True) for p in args.files)) == len(args.files), "repeated file")
        docs = [pre.decode(pre.text_input(p)) for p in args.files]
        def source(doc):
            return Stand(doc["run"], doc["lang"], doc["voice"], catalog_sha=doc["recipe"])
        if args.action == "replay":
            result = replay(source(docs[0]), docs[0])
        else:
            result = compare([(source(docs[i]), docs[i], docs[i+1]) for i in (0,2)])
        print(json.dumps(result, ensure_ascii=False))
        return
    target = args.output.absolute()
    need(target.parent.resolve(strict=True) == target.parent and target.is_relative_to(WORK)
         and target.suffix == ".json" and not target.exists(), "fresh private output required")
    s = Stand(args.run, args.lang, args.voice, catalog_sha=args.catalog_sha)
    need(not target.is_relative_to(s.archive) and not target.is_relative_to(s.folder), "keep evidence separate")
    cam = s.camera(args.copies, args.sha, args.boot, args.pid, args.started, args.n)
    sys.path.insert(0, str(WORK.parent/"testcases/tools"))
    from komp_forms import Forms
    session = Talk(ag.AgniRoute(cam, Forms(args.pid), s), s, args.branch, args.sha)
    with target.open("xb") as stream:
        proof = session.run(operator) if args.action == "talk" else session.journal()
        replay(s, proof)
        stream.write(json.dumps(proof, ensure_ascii=False, allow_nan=False).encode())
    print(json.dumps(dict(output=str(target), next=cam.desk.n), ensure_ascii=False))


if __name__ == "__main__":
    cli()
