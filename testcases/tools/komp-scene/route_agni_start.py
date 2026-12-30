"""Operator-only disposable fru1 staging. Stop on contact without opening Reman."""

import argparse
import json
from pathlib import Path
import re
import shutil
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_agni as ag
from route_stand import GAME, WORK, Stand, need, pre, desk

TEXT = pre.decode((ag.HERE/"agni_setup_text.json").read_bytes())
APPROACH = (ag.HERE/"agni_approach.lua").read_text("utf8")
LOG = GAME/"OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log"
LOADED = b"[KrinikStatus] after load:"
BOOT = b"[KompScene] boot "


def travel(d, send, *, path=LOG, clock=time.monotonic, sleep=time.sleep):
    """Observe a fresh load completion. Hold both intervals, overlapping only real elapsed time."""
    d.ready()
    identity = d.identity.copy()
    boot = identity["session"].encode()
    with path.open("rb") as stream:
        raw = stream.read()
        need(BOOT in raw and raw.rpartition(BOOT)[2].splitlines()[0].strip() == boot, "wrong UE4SS boot")
        offset = len(raw)
        file_id = path.stat().st_ino
        send()
        start = clock()
        loaded = None
        while True:
            stat = path.stat()
            need(stat.st_ino == file_id and offset <= stat.st_size <= offset + 8_000_000, "log changed")
            stream.seek(offset)
            data = stream.read()
            need(BOOT not in data and data.count(LOADED) <= 1, "restarted or multiple loads")
            now = clock()
            if loaded is None:
                if now - start >= 120:
                    raise TimeoutError("no load event, do not repeat")
                if re.search(rb"\[KrinikStatus\] after load: [0-9]+\r?\n", data):
                    loaded = now
            if loaded is not None:
                remaining = max(start + 45, loaded + 30) - now
                if remaining <= 0:
                    break
                sleep(min(1, remaining))
            else:
                sleep(0.1)
    d.ready()
    need(identity == d.identity, "changed game")
    return dict(travel_s=now-start, still_s=now-loaded)


def setup_state(probe, stage):
    """Read both enable bits, the native player, quest and key on the starting cell."""
    f, h = probe.forms, probe.prefix
    ptr = ag.read35.pointer
    need(stage in (0,10,30), "unsupported setup stage")
    probe.desk.ready()
    loc = ag.read35.location(f)
    need(loc["interior"] and loc["cell"] != ag.CAVE, "not at the original start")
    quest = ptr(f,h|0x4772,0x3B)
    key = h|0x4773
    ptr(f,key)
    hero = loc["player"]
    need(f.u64(hero+0x50) == ptr(f,7,0x23), "wrong player")
    diary = ptr(f,h|0x477A,0x31)
    body = ptr(f,h|0x4775,0x32)
    need(f.u64(diary+0x50) == ptr(f,h|0x4779) and f.u64(body+0x50) == ptr(f,h|0x4774,0x23),
         "different target base")

    def snapshot():
        need(f.read(quest+0xB8,1)[0] == stage and not f.read(quest+0x78,1)[0] & 2, "wrong stage")
        for actor, enabled in ((diary, stage >= 10), (body, stage == 30)):
            flags = f.u32(actor+12)
            need(not flags & 0x20 and bool(flags & 0x800) != enabled, "unexpected enable state")
        for rows in (f.container(f.form(7)), f.holds(hero)):
            counts = [n for item,n in rows if item == key]
            need(len(rows) < 200 and counts in ([], [0]), "key on player or ambiguous rows")
        need(ag.read35.location(f) == loc, "moved during setup")
    snapshot()
    snapshot()
    return loc


def face(cam, probe, native, *, reposition=False):
    """Stand near the known actor of this cell, aim, and require the clear contact and the exact caption."""
    wanted = native["reference"]
    positioned = None
    if reposition:
        result = cam.lua(APPROACH, "place " + wanted)
        need(re.fullmatch(r"(near|placed) "+wanted+" [1-9][0-9]*", result), "unsafe approach: "+result)
        positioned = result.split()[-1]
        if result.startswith("placed "):
            time.sleep(30)
        need(probe.state() == native, "changed during approach")
    aim = cam.lua(APPROACH, "aim " + wanted)
    need(re.fullmatch(r"aim "+wanted+" [1-9][0-9]*", aim), "no safe aim: "+aim)
    need(positioned is None or positioned == aim.split()[-1], "replaced actor")
    focus = probe.focus()
    need(focus["native"] == native and focus["state"] == "ready" and
         str(focus["actor"]) == aim.split()[-1], "unconfirmed contact: " + repr(focus))
    return focus


def meet(cam, probe, line="coc TheBrokenBarrel"):
    """From the body to Agni: one travel with both holds, the same hero and key count, then the contact.

    No conversation starts here. The remote moves the hero, so this never proves the walk of a player.
    """
    before = probe.state()
    need(before["phase"] in ("untaken", "taken"), "not at the body after stage 50")
    need(cam.lua(desk.client.STATE) == "ready", "not settled")

    def send():
        need(cam.desk.call("send", ["kcscmd", line]) == "submitted", "command not confirmed")

    timing = travel(cam.desk, send)
    need(cam.lua(desk.client.STATE) == "ready", "unsettled destination")
    native = probe.state()
    need(native["phase"] == {0: "nokey", 1: "choice"}[before["carried"]] and
         (native["player"], native["carried"]) == (before["player"], before["carried"]), "wrong inn, hero or key")
    return dict(guard=timing, focus=face(cam, probe, native, reposition=True), next=cam.desk.n)


class Preparation:
    def __init__(self, cam, forms, stand):
        self.probe = ag.AgniRoute(cam, forms, stand)
        self.cam, self.desk = cam, cam.desk
        self.stand = stand
        self.words = TEXT[stand.lang]
        actual = [stand.items[ag.agni326.BASE+ext]["sha256"] for ext in (".utoc",".ucas")]
        need(actual == self.words["artifacts"], "review changed localized tables")
        self.used = False

    def send(self, line):
        need(self.desk.call("send", ["kcscmd", line]) == "submitted", "command not confirmed")

    def run(self, *, reposition=False):
        need(not self.used and self.desk.n == 1, "require clean fru1")
        self.used = True
        p = self.probe
        need(self.cam.lua(desk.client.STATE) == "ready", "not settled")
        loc = setup_state(p, 0)
        history = []
        for stage in (10,30):
            self.send(f"SetStage {p.prefix|0x4772:08X} {stage}")
            need(setup_state(p, stage) == loc, "unexpected movement")
            ui = p.route.continue_quest(title=self.words["title"], body=self.words[str(stage)],
                                        language=self.stand.lang, allow_update=stage == 30)
            need(ui["state"] in ("closed","absent"), "unexpected popup or lost response")
            need(setup_state(p, stage) == loc, "changed during popup")
            history.append((stage, ui["state"]))
        timing = travel(self.desk, lambda: self.send("coc DzonotCave02"))
        need(self.cam.lua(desk.client.STATE) == "ready", "unsettled destination")
        native = p.state()
        need(native["phase"] in ("direct","before") and native["player"] == loc["player"],
             "wrong cave, body or key")
        focus = face(self.cam, p, native, reposition=reposition)
        return dict(stages=history, guard=timing, focus=focus, next=self.desk.n)


def cli():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("run")
    parser.add_argument("lang", choices=("ru", "en"))
    parser.add_argument("boot")
    parser.add_argument("pid", type=int)
    parser.add_argument("started")
    parser.add_argument("--copies", type=Path, required=True)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    parser.add_argument("--catalog-sha")
    parser.add_argument("--stage-test", required=True, action="store_true")
    parser.add_argument("--position-near-body", action="store_true")
    a = parser.parse_args()
    need(shutil.disk_usage(WORK).free > 120 << 30, "disk reserve")
    s = Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha)
    cam = s.camera(a.copies, a.sha, a.boot, a.pid, a.started, 1)
    sys.path.insert(0, str(WORK.parent/"testcases/tools"))
    from komp_forms import Forms
    result = Preparation(cam, Forms(a.pid), s).run(reposition=a.position_near_body)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    cli()
