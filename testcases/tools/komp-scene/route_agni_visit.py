"""Single-process operator reviews on a disposable Agni branch. No automatic authorizations."""

import argparse
import json
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_agni as ag
from route_stand import Stand, WORK, digest, need, pre, stack

TEXT = pre.decode((ag.HERE/"agni_setup_text.json").read_bytes())
BRANCHES = {"inspect": ("open", "leave"), "take": ("open", "take", "finish"), "talk": ("talk",)}
FINAL = {"inspect": "untaken", "take": "taken"}


def world_reader(stand):
    """Reuse the actual stack-aware gameplay predicate without any System actions."""
    world, delimiter, _ = stack.body(stand.template()["menu19.py"]).partition(
        'local menu=unique("WBP_Modern_SettingsMenu_C"')
    need(delimiter and 'return "world|"..actor' in world and stack.STACK.rstrip() in world, "world guard")
    return "local function check_world(arg)\n" + world + "\nend\n"


def script(stand):
    gate = (ag.HERE/"agni_visit.lua").read_text("utf8")
    return (world_reader(stand) +
            "local function observe(arg)\n" + ag.BODY + "\nend\n" + gate)


def _identity(text, count):
    parts = text.split(".")
    need(len(parts) == len(set(parts)) == count and all(re.fullmatch("[1-9][0-9]{0,18}", x) for x in parts),
         "invalid or aliased addresses")
    return text


def target(probe, verb):
    """Agni for the start of a conversation, Reman for everything else."""
    return f"{probe.prefix | (0x20DC if verb == 'talk' else 0x4775):08X}"


def _check_review(probe, verb, fields):
    need(fields[0] == "review", "refused review: " + repr(fields))
    _, origin, actor, window, item, mark, *data = fields
    _identity(origin, 3)
    _identity(actor, 2)
    aimed = verb in ("open", "talk")
    if aimed:
        name, action, depth, wall, obstacle = data
        expected = (probe.reman, probe.search) if verb == "open" else (probe.agni, probe.talk)
        need(window == item == "-" and (name, action) == expected, "wrong actor or action")
        need(0 < float(depth) < 600 and 0 < float(wall) <= 600 and
             (obstacle == actor.split(".")[0] or float(depth) < float(wall)), "blocked")
        details = dict(name=name, action=action, contact_cm=float(depth), blocking_cm=float(wall))
    else:
        _identity(window, 4)
        rows, words = ag._rows(data, 3)
        need(words[probe.reman] == 1 and all(int(row[1]) > 0 for row in rows), "wrong owner or counts")
        keys = [row for row in rows if row[-1] == probe.key]
        if verb == "finish":
            need(not keys and item == "-" and not words[probe.key], "key remains on body")
        else:
            need(keys == [[item, "1", probe.key]] and words[probe.key] == 1, "wrong key or row")
        details = dict(owner=probe.reman, key=probe.key, index=item)
    mark_fields = bytes.fromhex(mark).decode().split("\t")
    need(mark_fields[:6] == [verb, target(probe, verb), origin, actor, window, item],
         "unbound review")
    if aimed:
        need(mark_fields[6:9] == [name, action, obstacle] and len(mark_fields) == 10, "different aim")
    else:
        need(mark_fields[6:] == data, "different menu")
    return dict(state="review", origin=origin, actor=actor, window=window, mark=mark, details=details)


class AgniVisit:
    """One branch per fresh session. The operator supplies a separate decision for each action."""

    def __init__(self, cam, forms, stand, branch):
        need(branch in BRANCHES, "branch")
        self.probe = ag.AgniRoute(cam, forms, stand)
        self.desk = cam.desk
        self.lang = stand.lang
        self.branch = branch
        self.sequence = iter(BRANCHES[branch])
        self.body = script(stand)
        self.pending = None
        self.origin = self.actor = self.window = None
        self.started = False

    def _call(self, verb, mark, parse):
        route = self.probe.route
        selector = f"agni47 {verb} {target(self.probe, verb)} {self.probe.key.encode().hex()} {mark}"
        return route._exchange("visit", self.body, selector, time.monotonic() + route.timeout, parse)

    def start(self):
        need(not self.started, "visit already attempted")
        self.started = True
        self.desk.ready()
        for path in self.desk.run.glob("op*.intent"):
            previous = pre.decode(path.read_bytes())
            if previous["op"] == "lua":
                # A visit of the body and one conversation fit into the same run, two of a kind do not.
                need(f" agni47 {BRANCHES[self.branch][0]} " not in previous["arg"][1],
                     "prior visit, require an independent copy")
        return self._review(BRANCHES[self.branch][0])

    def _review(self, expected):
        verb = next(self.sequence)
        need(verb == expected, "branch order")
        native = self.probe.state()
        phases = {"open": ("direct", "before"), "take": ("untaken",),
                  "leave": ("untaken",), "finish": ("taken",), "talk": ("nokey", "choice")}
        need(native["phase"] in phases[verb], "unexpected inventory or stage")
        sample = self._call(verb, "-", lambda data: _check_review(self.probe, verb, data))
        need(self.probe.state() == native, "drift during review")
        if self.origin is None:
            self.origin, self.actor = sample["origin"], sample["actor"]
        need((sample["origin"], sample["actor"]) == (self.origin, self.actor), "actor changed")
        if verb not in ("open", "talk"):
            if self.window is None:
                self.window = sample["window"]
            need(self.window == sample["window"], "replaced window")
        ticket = self.probe.route.calls[-1]["ticket"]
        decision = digest(json.dumps([self.probe.who, self.branch, self.desk.n, ticket,
                                      native, sample["mark"]], sort_keys=True).encode())
        self.pending = (verb, self.desk.n, dict(native), sample, decision)
        return dict(state="review", branch=self.branch, action=verb, native=native,
                    detail=sample["details"], next=self.desk.n, decision=decision)

    def opened(self, reads=6):
        """After the single open, close the quest update of stage 50 above the list, then review the list.

        The game shows the update over the loot, seen in d20ru60a op017 and op018. Until the popup is
        there only a passive read is repeated. Its Continue is submitted once by continue_quest.
        """
        words = TEXT[self.lang]
        for _ in range(reads):
            ui = self.probe.route.continue_quest(title=words["title"], body=words["50"], language=self.lang,
                                                 allow_update=True, over_list=True)
            if ui["state"] == "closed":
                return self._review("take" if self.branch == "take" else "leave")
            need(ui["state"] == "absent" or ui.get("reason") == "list not open",
                 "unexpected window after open: " + repr(ui))
            time.sleep(0.5)
        raise ValueError("no quest update of stage 50 above the list")

    def confirm(self, decision):
        need(self.pending is not None, "no pending decision")
        verb, number, before, view, expected = self.pending
        self.pending = None
        need(decision == expected and self.desk.n == number, "wrong decision or interleaved request")
        need(self.probe.state() == before, "changed native state")

        def accepted(fields):
            need(fields == ["submitted", verb, self.origin, self.actor, view["window"]],
                 "changed observation or unconfirmed action")
            return dict(state="submitted")

        self._call(verb, view["mark"], accepted)
        if verb == "open":
            return self.opened()
        if verb == "take":
            return self._review("finish")
        if verb == "talk":
            # The dialogue itself is proven by the first read of route_agni_talk.py, never by this receipt.
            return dict(state="submitted", branch=self.branch, native=before, next=self.desk.n)

        def control(fields):
            need(fields == ["control", "world|" + self.origin], "unexpected control state")
            return dict(state="control")

        self._call("control", "-", control)
        final = self.probe.state()
        need(final == before and final["phase"] == FINAL[self.branch], "inventory changed on close")
        return dict(state="control", branch=self.branch, native=final, next=self.desk.n,
                    calls=self.probe.route.calls)


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("branch", choices=BRANCHES)
    cli.add_argument("run")
    cli.add_argument("lang", choices=("ru", "en"))
    cli.add_argument("boot")
    cli.add_argument("pid", type=int)
    cli.add_argument("started")
    cli.add_argument("n", type=int)
    cli.add_argument("--copies", type=Path, required=True)
    cli.add_argument("--sha", required=True)
    cli.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    cli.add_argument("--catalog-sha")
    a = cli.parse_args()
    stand = Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha)
    cam = stand.camera(a.copies, a.sha, a.boot, a.pid, a.started, a.n)
    sys.path.insert(0, str(WORK.parent/"testcases/tools"))
    from komp_forms import Forms
    visit = AgniVisit(cam, Forms(a.pid), stand, a.branch)
    result = visit.start()
    while result["state"] == "review":
        print(json.dumps(result, ensure_ascii=False), flush=True)
        decision = input("Operator decision for " + result["action"] + " (blank stops): ")
        result = visit.confirm(decision)
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
