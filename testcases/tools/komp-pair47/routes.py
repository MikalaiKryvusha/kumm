"""Two independent per-reply routes. Return requests to the operator, never send them."""
from copy import deepcopy
import re
import secrets

from replay import EPOCH, NS, SLOT_SHA, WORLD, need

QUERY = "GetQuestRunning 00034EA2"
BUST = "00008032"
ORIGINAL = "000092A3"
TIMEOUT = 15 * NS


def site(role, heart):
    if role == "A":
        return ("B0", "ICWaterfrontMyvrynaAranoHouse", "00035298", ORIGINAL, "000092A2")
    need(role == "B" and 0 < heart < 254, "unknown lane or plugin")
    prefix = f"{heart:02X}"
    return ("B3", "IWMaroseHouse", prefix+"003086", prefix+"0030BC", prefix+"00B4F9")


def binding(build, zips, heart):
    """Build-level inputs are common. Process proofs arrive from two separate workers."""
    need(len(zips) == len(set(zips)) == 2, "independent settings copies")
    return dict(catalog=build["catalog"], receipt=build["receipt"], voice="SynthVoiceRu",
                language="ru", profile="full", heart=build["heart"], index=heart,
                originals=build["originals"], slot=SLOT_SHA, settings=zips)


def admit(expected, guard, workers):
    need(guard["binding"] == expected and guard["owner"] == "kumm-pack15" and
         guard["lease_active"] is True and guard["recovery_pending"] is False
         and re.fullmatch("[0-9a-f]{64}", guard["seal"]) and guard["free_before_gib"] >= 122
         and guard["free_now_gib"] >= 120 and set(workers) == {"A","B"}, "common guard")
    need(re.fullmatch("d[0-9]+pair47[a-z0-9]+", guard["run"]), "wrong run")
    ids = set()
    for role, w in workers.items():
        p = w["process"]
        need(w["binding"] == expected and w["run"] == guard["run"] and w["seal"] == guard["seal"],
             role+" build or seal")
        need(p["stand"] == role and re.fullmatch(role.lower()+"[0-9a-f]{15}", p["boot"]) and
             re.fullmatch("Komp[0-9a-fA-F]{12}", p["desktop"]) and type(p["pid"]) is int and
             p["pid"] > 0 and type(p["filetime"]) is int and p["filetime"] > EPOCH and
             p["started"] == (p["filetime"]/10**7-11644473600).hex(), role+" process")
        need(w["approval"] == w["dialog_id"] and re.fullmatch("[0-9a-f]{32}", w["approval"])
             and w["load_confirmed"] is True and w["world"] == WORLD and w["slot"] == SLOT_SHA
             and w["verified_ns"]-w["observed_ns"] >= 30*NS and
             w["observed_ns"] >= (p["filetime"]-EPOCH)*100, role+" load approval or world hold")
        ids.update((p["pid"], p["filetime"], p["boot"], p["desktop"].casefold(), w["approval"]))
    need(len(ids) == 10, "crossed process, desktop or approval")


def availability(cam):
    from replay import HERE
    response = cam.lua((HERE/"available47.lua").read_text("utf8"), "")
    if response == "CONSOLE47 unavailable":
        return None
    size = re.fullmatch(r"CONSOLE47 size=(\d+)", response)
    need(size and int(size[1]) <= 4096, "invalid availability reply")
    return int(size[1])


def capture(text, ticket):
    header, _, tail = text.partition("\n")
    match = re.fullmatch(r"CONSOLE47 "+ticket+r" ([1-9]\d*) ([1-9]\d*) (\d+)", header)
    need(match, "no private console proof")
    player, console, n = map(int, match.groups())
    lines = tail.split("\n") if n else []
    need(0 <= n <= 4096 and len(lines) == min(n,8) and (n or not tail), "torn console")
    return (player, console), n, lines


def running(before, after):
    """Accept only a new command echo and its numeric result on the same console."""
    origin, n, rows = before
    owner, end, lines = after
    need(origin == owner and end == n+2 and lines[:-2] == rows[-6:], "ambiguous console delta")
    need(lines[-2].strip() == QUERY, "foreign quest or missing echo")
    match = re.fullmatch(r"GetQuestRunning\s*>>\s*([01])(?:\.0+)?", lines[-1].strip())
    need(match, "unconfirmed GetQuestRunning")
    return int(match[1])


class Cupboard:
    def __init__(self, process, index, mounted, label):
        self.case, self.destination, self.cell, self.ref, self.base = site(process["stand"], index)
        need(re.fullmatch("[0-9A-F]{8}", mounted) and mounted != "00000000" and
             label.strip() and "|" not in label, "review mounted base and prompt")
        self.mounted, self.label = mounted, label
        self.clock = 0

    def observe(self, data, phase):
        need((data["case"],data["phase"],data["quest"],data["item"],data["recipient"],
              data["target"],data["room"],data["cell"],data["base"]) ==
             (self.case,phase,"00034EA2",BUST,ORIGINAL,self.ref,self.cell,self.cell,self.base)
             and data["columns"] == ["000355ED",BUST] and data["stable"] is True
             and data["clock_ns"] > self.clock, "wrong or stale native observation")
        self.clock = data["clock_ns"]
        delivered = self.case == "B0" and phase == "after"
        expected = {key:[0,0] for key in ("player","B0",self.case)}
        if phase != "empty":
            expected["B0" if delivered else "player"] = [0,1]
        counts = data["counts"]
        need(counts == expected and all(type(n) is int for row in counts.values() for n in row),
             "wrong inventory distribution")
        need(type(data["stage"]) is int and data["stage"] == (60 if delivered else 0)
             and type(data["raw_flags"]) is int and not data["raw_flags"] & 2, "unexpected stage or completion")
        if phase == "before":
            self.flags = data["raw_flags"]
        if phase == "after" and not delivered:
            need(self.flags == data["raw_flags"], "copy changed quest flags")

    def focus(self, row):
        need((row["ref"],row["base"],row["mounted"],row["cell"],row["owner"]) ==
             (self.ref,self.base,self.mounted,self.cell,"000513BF")
             and row["target"] == row["hit"] and type(row["hit"]) is int and row["hit"] > 0
             and row["widgets"] == ["E","Открыть",self.label] and row["label"] == self.label
             and all(row[k] is True for k in ("lawful","clear","controls","operator_approved")),
             "wrong focus, access or unconfirmed interaction")
        return row


def route(screen):
    # Travel remains an operator decision. Require a fresh arrival and the remote's travel guard.
    room = yield "room", [screen.destination,screen.cell]
    need(room["cell"] == screen.cell and room["world_ns"] >= 30*NS and room["travel_ns"] >= 45*NS
         and room["travel_ready"] is True and room["disposable"] is True, "room or travel guard")
    for phase, active in (("empty",0), ("supplied",0), ("before",1), ("after",1)):
        prior = yield "console", []
        ack = yield "send", ["kcscmd", QUERY]
        need(ack == "OK submitted", "query submission")
        current = yield "console", []
        need(running(prior,current) == active, "unexpected GetQuestRunning")
        row = yield "native", [screen.case,phase]
        screen.observe(row,phase)
        need(row["raw_flags"] & 1 == active,"GetQuestRunning contradicts the native flags")
        if phase == "empty":
            ack = yield "send", ["kcscmd","player.additem "+BUST+" 1"]
            need(ack == "OK submitted", "item submission")
        elif phase == "supplied":
            ack = yield "send", ["kcscmd","StartQuest 00034EA2"]
            need(ack == "OK submitted", "quest submission")
        elif phase == "before":
            target = screen.focus((yield "focus", [screen.ref]))
            activation = yield "activate_once", [target]
            need(activation["boundary"] == target and activation["action"] == "Activate"
                 and activation["submitted"] is True, "activation changed")
            effect = yield "effect", [screen.ref]
            need(effect["ref"] == screen.ref and effect["fresh"] is True, "stale effect")
            if screen.case == "B3":
                need(effect["view"] == "container" and effect["visible"] is True
                     and effect["read_only"] is True and effect["handle"] > 0, "ordinary container missing")
                closed = yield "close_visible", [effect["handle"]]
                need(closed == "OK closed", "unconfirmed container exit")
            else:
                need(effect["view"] in ("message","journal") and effect["quest"] == "00034EA2",
                     "original quest response missing")
    controls = yield "controls", []
    need(controls == "OK world free", "controls not restored")


class Pair:
    """One outstanding request per process. Any ambiguous input latches a shared stop."""

    def __init__(self, expected, guard, workers):
        admit(expected, guard, workers)
        self.guard, self.workers = deepcopy(guard), deepcopy(workers)
        self.pending, self.done, self.routes = {}, set(), {}
        self.last = max(w["verified_ns"] for w in self.workers.values())
        self.stopped = False
        for role, w in self.workers.items():
            screen = Cupboard(w["process"], expected["index"], w["mounted"], w["label"])
            self.routes[role] = route(screen)

    def advance(self, role, now, reply=None):
        try:
            self.check_deadlines(now)
            need(role in self.routes and role not in self.done, "unexpected role or finished route")
            w = self.workers[role]
            value = None
            if role in self.pending:
                req = self.pending.pop(role)
                need(reply and reply["request"] == req and req["issued_ns"] <= now
                     and reply["guard_current"] is True and reply["process_alive"] is True
                     and reply["status"] == "OK", "unbound, failed or missing reply")
                value = deepcopy(reply["value"])
                need(value is not None, "empty acknowledgment")
                if req["method"] == "console":
                    value = capture(value,req["ticket"])
                if req["method"] == "native":
                    profile = self.guard["binding"]
                    p = w["process"]
                    need(value["identity"] == [self.guard["run"], p["pid"], p["started"], p["boot"],
                         profile["catalog"], "ru", "SynthVoiceRu", profile["receipt"]],
                         "foreign native observation")
            else:
                need(reply is None and now >= w["verified_ns"], "unsolicited reply or early start")
            try:
                method, args = self.routes[role].send(value)
            except StopIteration:
                self.done.add(role)
                return None
            ticket = w["process"]["boot"] + secrets.token_hex(8)
            req = dict(run=self.guard["run"], seal=self.guard["seal"], process=w["process"],
                       ticket=ticket, method=method, args=args, issued_ns=now)
            self.pending[role] = deepcopy(req)
            return deepcopy(req)
        except Exception:
            self.stopped = True
            raise

    def check_deadlines(self, now):
        need(not self.stopped, "pair stopped, review recovery")
        if type(now) is not int or now < self.last:
            self.stopped = True
            raise ValueError("non-monotone observation")
        self.last = now
        if any(now-r["issued_ns"] >= TIMEOUT for r in self.pending.values()):
            self.stopped = True
            raise ValueError("unconfirmed command deadline")

    def exits(self, evidence, *, idle):
        """A missing exit cannot release the common guard, including after a route failure."""
        self.stopped = True
        need(set(evidence) == {"A","B"} and idle is True, "missing peer exit or not idle")
        for role, e in evidence.items():
            p = self.workers[role]["process"]
            need(e["run"] == self.guard["run"] and e["process"] == p and e["pid"] == p["pid"]
                 and e["created_filetime"] == p["filetime"] and e["signaled"] is True
                 and e["code"] == 0 and e["exit_ack"] == "ACK"
                 and (e["exit_filetime"]-EPOCH)*100 > self.last,
                 "exit identity or acknowledgment")
        return "OBSERVED_BOTH_EXITS"
