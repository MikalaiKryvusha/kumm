"""Verify the paired Arkay doors with the retained key. No lock manipulation or interior staging."""

import argparse
import json
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import game_route as game
import route_agni as ag
from route_agni_start import TEXT, travel
from route_agni_visit import world_reader
from route_stand import DATA, HEART, WORK, Stand, need, pre, digest

OUT, BACK, ROOM, KEY = 0x423B, 0x4271, 0x423F, 0x4773
DOOR = 0x1DE1F


def check_pair(records):
    g = ag.agni326
    for local, other in ((OUT,BACK), (BACK,OUT)):
        row = records[local]
        need(row.tag == b"REFR" and not row.flags & 0x820 and
             g.num(g.one(row,b"NAME")) == DOOR and
             g.num(g.one(row,b"XTEL")) == 0x0D000000 + other, "wrong or disabled door link")
    lock = g.one(records[OUT], b"XLOC")
    need(lock == bytes.fromhex("640000007347000d00504900") and records[KEY].tag == b"KEYM"
         and not g.fields(records[BACK], b"XLOC"), "unexpected lock or key")


def door_script(stand):
    # Reuse the exact single-sample reader, changing only the view-model getter.
    old, new = "vm:GetTargetedItemName()", "vm:GetTargetedDoorDestinationName()"
    need(game._TARGET.count(old) == 2, "review HUD getter")
    target = game._TARGET.replace(old, new)
    return (world_reader(stand) + "local function inspect_target(arg)\n" + target +
            "\nend\n" + (ag.HERE/"chapel_state.lua").read_text("utf8"))


def prompt(fields, ref, owner, identity, side, lang):
    need(fields[0] == "sample", "missing focused door")
    row = game._sample(fields[1:])
    need(row["player"] == identity and row["target"] and row["target"] == row["focus"]
         and row["focus"]["ref"] == f"{ref:08X}" and row["focus"]["mounted"] == f"{DOOR:08X}"
         and row["focus"]["owner"] == owner and row["hit"] and row["hit"]["owner"] == owner
         and row["hit"]["name"] == row["focus"]["name"], "different door or obstruction")
    need(row["stealing"] == "false" and row["label"].strip(), "unknown or red prompt")
    label = TEXT[lang]["chapel"]
    need((row["label"] == label) == (side != "leave"), "destination mismatch")
    caption = ("Дверь: " if lang == "ru" else "Door: ") + row["label"]
    action = "Открыть" if lang == "ru" else "Open"
    # Door text has a prefix absent from the model. Bind the exact visible form separately.
    need(row["hud"].count(caption) == 1, "wrong visible destination")
    normalized = dict(row, hud=[row["label"] if s == caption else s for s in row["hud"]])
    state, reason = game._classify(normalized, f"{ref:08X}", f"{DOOR:08X}", row["label"], "E", action)
    need(state == ("locked" if side == "enter" else "ready"), "lock or HUD mismatch: " + reason + repr(row["hud"]))
    return dict(row, state=state)


class Chapel:
    def __init__(self, cam, forms, stand):
        self.probe = ag.AgniRoute(cam, forms, stand)
        self.stand = stand
        item = stand.items[DATA + HEART]
        raw = (stand.pack/item["source"]).read_bytes()
        need(digest(raw) == item["sha256"], "changed Heart")
        check_pair(ag.agni326.records(raw))
        self.body = door_script(stand)
        self.baseline = None
        self.used = False

    def state(self, inside):
        p = self.probe
        p.desk.ready()
        need(p.who == p.desk.identity, "foreign receiver")
        f = p.forms
        loc = ag.read35.location(f)
        player = loc["player"]
        ag.read35.pointer(f,7,0x23)
        # A persistent exterior door need not have the same parent CELL as the player.
        # Require the actual Tamriel player grid and independently verify the door's world.
        ag.agni326.observe(f,loc,p.order,"reload")
        inventory = tuple(sorted(f.holds(player)))
        need(len(inventory) < 200, "incomplete inventory")
        if self.baseline is None:
            self.baseline = player, inventory
        need(self.baseline == (player,inventory), "changed player or reward")
        reference = p.prefix | (BACK if inside else OUT)
        placed = ag.read35.pointer(f,reference,0x31)
        need(f.u64(placed+0x50) == ag.read35.pointer(f,DOOR) and not f.u32(placed+12) & 0x820, "door base")
        parent = f.u64(placed+0x80)
        need(parent and f.form(f.u32(parent+16)) == parent, "wrong parent")
        if inside:
            need(loc["interior"] and loc["cell"] == p.prefix | ROOM and parent == f.form(loc["cell"]),
                 "not inside the chapel")
        else:
            need(not loc["interior"] and loc["world"] == 0x3C and not f.read(parent+0x79,1)[0] & 1
                 and f.u64(parent+0xC8) == ag.read35.pointer(f,0x3C), "not an exterior Tamriel door")
        need(ag.read35.location(f) == loc, "changed cell")
        return dict(ref=reference, cell=loc["cell"], key=p.prefix|KEY, carried=1, stage=100, ptr=placed)

    def call(self, verb, ref, mark="-"):
        def parse(fields):
            need(fields and fields[0] != "refused", "door refused: " + repr(fields))
            return dict(state=fields[0], fields=fields)
        route = self.probe.route
        return route._exchange("chapel", self.body, f"chapel47 {verb} {ref:08X} {mark}",
                               time.monotonic()+route.timeout, parse)["fields"]

    def run(self, decide):
        need(not self.used, "spent sequence")
        self.used = True
        d = self.probe.desk
        for path in d.run.glob("op*.intent"):
            row = pre.decode(path.read_bytes())
            if row["op"] == "lua":
                need(" chapel47 cross " not in row["arg"][1], "prior traversal")
        result = []
        for side in ("enter", "leave", "reenter"):
            inside = side == "leave"
            before = self.state(inside)
            ref = before["ref"]
            tag, world, owner = self.call("aim", ref)
            need(tag == "aim" and re.fullmatch(r"world\|\d+\.\d+\.\d+", world), "door aim")
            identity = tuple(map(int, world[6:].split(".")))
            fields = self.call("review", ref)
            seen = prompt(fields, ref, int(owner), identity, side, self.stand.lang)
            mark = "\t".join(fields).encode().hex()
            number = d.n
            review = dict(side=side, native=dict(before), visible=seen, next=number)
            proof = digest(json.dumps([self.probe.who,review,self.probe.route.calls[-1]["ticket"]],
                                      ensure_ascii=False,sort_keys=True).encode())
            need(decide(dict(review, decision=proof)) == proof and d.n == number, "door not approved")
            need(self.state(inside) == before, "changed before crossing")

            def send():
                need(self.call("cross", ref, mark) == ["submitted", f"{ref:08X}", world], "uncertain door")

            timing = travel(d, send)
            after = self.state(not inside)
            control = self.call("floor", after["ref"])
            need(len(control) == 2 and control[0] == "floor" and
                 re.fullmatch(r"world\|\d+\.\d+\.\d+",control[1]) and self.state(not inside) == after,
                 "unsettled destination")
            result.append(dict(side=side, before=before, prompt=seen["hud"], after=after, hold=timing))
        return dict(state="round_trip", steps=result, next=d.n)


def operator(review):
    print(json.dumps(review, ensure_ascii=False), flush=True)
    return input("Approve this door only (blank stops): ")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("run")
    cli.add_argument("lang", choices=("ru","en"))
    cli.add_argument("boot")
    cli.add_argument("pid", type=int)
    cli.add_argument("started")
    cli.add_argument("n", type=int)
    cli.add_argument("--copies", type=Path, required=True)
    cli.add_argument("--sha", required=True)
    cli.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    cli.add_argument("--catalog-sha")
    a = cli.parse_args()
    s = Stand(a.run,a.lang,a.voice,catalog_sha=a.catalog_sha)
    cam = s.camera(a.copies,a.sha,a.boot,a.pid,a.started,a.n)
    sys.path.insert(0,str(WORK.parent/"testcases/tools"))
    from komp_forms import Forms
    print(json.dumps(Chapel(cam, Forms(a.pid), s).run(operator), ensure_ascii=False))
