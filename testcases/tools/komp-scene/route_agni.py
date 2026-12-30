"""Read the Missing Alchemist route through an existing bound Camera. No game actions."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from game_route import GameRoute
from route_stand import DATA, HEART, WORK, digest, need, pre

RELEASE = WORK/"coord45/npc45/release"
OBSERVER = WORK/"coord35/quest35"
for file, sha in ((RELEASE/"agni326.py", "7a7fb5b348e10286b4696a72196d147ef70a1e731bd9b94e50a5d45e40cefa39"),
                  (RELEASE/"route.py", "61f0abdc1c504f66ccced747411bb922f383793c3042cfc4171ff57142979d2a"),
                  (OBSERVER/"read35.py", "bf28fcd282f1addab74123a383af57f504bb8723192673f47432d5bb0628a765")):
    need(digest(file.read_bytes()) == sha, "review changed observer " + file.name)
sys.path[:0] = [str(RELEASE), str(OBSERVER)]
import agni326
import read35

BODY = (HERE/"agni_state.lua").read_text("utf8")
WORDS = {"ru": ("Реман Капрений", "Осмотреть", "Ключ от часовни Аркея", "Агни Крепкая Рука", "Поговорить"),
         "en": ("Reman Caprenius", "Search", "Chapel of Arkay Key", "Agni Strong-Arm", "Talk")}
CAVE = 0x17608
MESHES = {"body": 0x3B302, "speaker": 0x234B7}
MAP = "c1e115309e89dffba16cef880ffd01bd8ed066bb5c553f72a525923659d1ab98"


def _rows(payload, width):
    count = int(payload[0])
    need(0 < count < 200, "missing or unbounded model rows")
    end = 1 + width * count
    rows = [payload[i:i+width] for i in range(1, end, width)]
    need(end < len(payload) and payload[end] == str(len(payload)-end-1), "incomplete widget rows")
    ids = {int(row[0]) for row in rows}
    need(len(ids) == count and min(ids) >= 0, "duplicate model index")
    return rows, Counter(payload[end+1:])


class AgniRoute:
    """One protected run. Read native state twice around each single Lua response."""

    def __init__(self, cam, forms, stand, *, timeout=10):
        self.route = GameRoute(cam, timeout=timeout)
        self.forms = forms
        self.desk = cam.desk
        need(self.desk.run == stand.archive, "foreign desk")
        self.who = self.desk.identity.copy()
        catalog = pre.pinned(stand.pack/"catalog.json", stand.recipe)
        self.order = pre.variants(catalog)["full", stand.lang, stand.voice]["plugins"]
        need(self.order.index(HEART) == stand.slot and stand.items[DATA+"SyncMap/LI_EmpireHeart.ini"]["sha256"] == MAP,
             "unreviewed Heart mapping")
        self.prefix = stand.slot << 24
        self.reman, self.search, self.key, self.agni, self.talk = WORDS[stand.lang]
        lines = agni326.dialogue()
        self.question = lines[stand.lang, 0x55E2]["responses"]
        self.waiting = lines[stand.lang, 0x55E0]["choice"]
        self.endings = {lines[stand.lang, t]["choice"] for t, _ in agni326.CHOICE.values()}

    def state(self):
        """Detect the phase from the current actor, CELL, stage and actual key counts."""
        self.desk.ready()
        need(self.who == self.desk.identity, "changed run")
        f, h = self.forms, self.prefix
        loc = read35.location(f)
        quest = read35.pointer(f, h | 0x4772, 0x3B)
        stage = f.read(quest + 0xB8, 1)[0]
        read35.pointer(f, 7, 0x23)
        player_keys = [n for k, n in f.holds(loc["player"]) if k == h | 0x4773]
        need(len(player_keys) <= 1 and all(type(n) is int and n in (0, 1) for n in player_keys),
             "ambiguous player key count")
        carried = sum(player_keys)
        if loc["interior"] and loc["cell"] == CAVE:
            phase = {(30, 0): "direct", (40, 0): "before", (50, 0): "untaken",
                     (50, 1): "taken"}.get((stage, carried))
        elif loc["interior"] and loc["cell"] == h | 0x2011:
            phase = {(10, 0): "accepted", (30, 0): "enabled", (50, 0): "nokey",
                     (50, 1): "choice", (100, 1): "end"}.get((stage, carried))
        else:
            phase = "enabled" if (stage, carried) == (30, 0) else None
        need(phase, "unexpected stage, location or key")
        if phase == "enabled":
            actor = read35.pointer(f, h | 0x4775, 0x32)
            need(f.u64(actor + 0x50) == read35.pointer(f, h | 0x4774, 0x23)
                 and not f.u32(actor+12) & 0x820, "body not enabled")
        else:
            read35.pointer(f, h | (0x4774 if loc["cell"] == CAVE else 0x11E4), 0x23)
        row = agni326.observe(f, loc, self.order, phase)
        need(not row.get("ref_flags", 0) & 0x820 and read35.location(f) == loc, "inactive or changed actor")
        return dict(row, cell=f'{loc["cell"]:08X}', player=loc["player"])

    def _sample(self, method, phases, parse):
        before = self.state()
        need(before["phase"] in phases, "unexpected phase for " + method)
        mode = method
        if mode == "focus":
            mode = "body" if before["cell"] == f"{CAVE:08X}" else "speaker"
        mounted = MESHES["body" if before["cell"] == f"{CAVE:08X}" else "speaker"]
        selector = f'{mode} {before["reference"]} {mounted:08X}'

        def accept(fields):
            if fields[0] in ("absent", "blocked", "changed", "ambiguous"):
                need(len(fields) == 2, "invalid actor response")
                result = dict(state=fields[0], reason=fields[1])
            else:
                need(fields[:3] == selector.split() and int(fields[3]) > 0, "wrong actor receipt")
                result = parse(mode, before, int(fields[3]), fields[4:])
                result.update(actor=int(fields[3]), mounted=fields[2])
            need(self.state() == before, "native state changed during request")
            return dict(result, native=before, activation_allowed=False)

        return self.route._exchange("agni", BODY, selector, time.monotonic()+self.route.timeout, accept)

    def focus(self, *, action=None):
        """The actor mesh can be closer than the building hit by the visibility ray."""
        def inspect(mode, before, owner, data):
            title, verb, contact, distance, blocker = data
            expected, default = (self.reman, self.search) if mode == "body" else (self.agni, self.talk)
            depth, obstacle = float(contact), float(distance)
            need(0 < depth < 600 and 0 < obstacle <= 600 and int(blocker) >= 0, "invalid contact")
            need(int(blocker) == owner or depth < obstacle, "nearer obstruction")
            matched = (title, verb) == (expected, default) and action in (None, default)
            return dict(state="ready" if matched else "changed", title=title, action=verb,
                        depth=depth, obstacle=obstacle, blocker=int(blocker))
        return self._sample("focus", {"direct","before","untaken","taken","nokey","choice","accepted"}, inspect)

    def inventory(self):
        """Require one actual body-side key, correct list mapping and a visible owner and item."""
        def inspect(mode, before, owner, data):
            rows, words = _rows(data, 3)
            keys = [(int(i), int(count)) for i, count, label in rows if label == self.key]
            need(all(int(count) > 0 for _, count, _ in rows), "invalid quantity")
            need(len(keys) == 1 and keys[0][1] == before["remaining"] == 1, "wrong body key row")
            need(words[self.reman] == words[self.key] == 1, "missing visible owner or key")
            return dict(state="key_visible", index=keys[0][0], count=1)
        return self._sample("inventory", {"untaken"}, inspect)

    def dialogue(self):
        """Only the exact Reman follow-up can prove that the two endings are unavailable."""
        def inspect(mode, before, owner, data):
            speaker, question = data[:2]
            rows, words = _rows(data[2:], 2)
            options = {label for _, label in rows}
            need(speaker == self.agni and question == self.question and words[speaker] == 1,
                 "unrelated speaker or subtitle")
            need(len(options) == len(rows) and all(words[s] == 1 for s in options), "unconfirmed responses")
            if before["phase"] == "nokey":
                need(options == {self.waiting} and not any(words[s] for s in self.endings),
                     "ending offered without a key or wrong topic")
                return dict(state="no_endings", choices=rows)
            need(self.endings <= options <= self.endings | {self.waiting}, "unexpected ending list")
            return dict(state="endings_visible", choices=rows)
        return self._sample("dialogue", {"nokey","choice"}, inspect)


def main():
    from route_stand import Stand
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("method", choices=("state", "focus", "inventory", "dialogue"))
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
    cli.add_argument("--action", help="independently verified HUD verb for focus")
    a = cli.parse_args()
    need(a.action is None or a.method == "focus", "action only for focus")
    stand = Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha)
    cam = stand.camera(a.copies, a.sha, a.boot, a.pid, a.started, a.n)
    sys.path.insert(0, str(WORK.parent/"testcases/tools"))
    from komp_forms import Forms
    probe = AgniRoute(cam, Forms(a.pid), stand)
    result = probe.focus(action=a.action) if a.method == "focus" else getattr(probe, a.method)()
    cam.desk.ready()
    print(json.dumps(dict(result=result, next=cam.desk.n, calls=probe.route.calls), ensure_ascii=False))


if __name__ == "__main__":
    main()
