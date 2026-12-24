"""Plan 87, K14–K16. Two guarded launches on the hidden desktop, one test-owned preference.
[TESTED: 2026-12-25 · testcases/reports/2026-12-25_camera_continuity.md]
From KUMM: python -B -X utf8 testcases/tools/komp-camera/continuity.py go <unique name>
"""
import json
import math
from pathlib import Path
import re
import runpy
import sys
import time

from run import Camera, FACTOR, FIRST_LENGTH, KEPT, KUMM, NAME, RUNS, SCRIPTS, STORED, TOOLS, WORK, scene, session, swapped, turn, with_module

import komp_hidden

MAP = runpy.run_path(str(TOOLS / "komp-mods045/run.py"))
WHO = "kumm-mods045"
FEATURE = KUMM / ".work/ft_camera_wheel/github/mods/KrinikOblivionTweaks/Scripts"
EXPECTED = FIRST_LENGTH * FACTOR ** 3


def stored_number():
    if not STORED.is_file() or STORED.is_symlink() or STORED.stat().st_nlink != 1:
        raise RuntimeError("no plain camera preference")
    text = STORED.read_text("ascii")
    if not re.fullmatch(r"[0-9]{1,4}", text) or not 100 <= int(text) <= 1000:
        raise RuntimeError("unexpected camera preference")
    return int(text)


def map_zoom(before, after):
    if any(row.get("tab") != "3" or row.get("page") != "1" for row in (before, after)):
        return False
    return (abs(float(before["zoom"]) - float(before["least"])) <= .001
            and float(after["zoom"]) > float(before["zoom"]) + .001)


def witness():
    """Only a measured file from this run may be archived by the caller."""
    number = stored_number()
    stat = STORED.stat()
    return [stat.st_dev, stat.st_ino, stat.st_mtime_ns, number]


def archive_preference(destination, names):
    if not STORED.exists():
        return
    if session.running():
        raise RuntimeError("game still active, keep the preference")
    actual = witness()
    for name in reversed(names):
        recorded = RUNS / name / "preference.json"
        if recorded.is_file() and json.loads(recorded.read_bytes()) == actual:
            if destination.exists() or destination.is_symlink():
                raise FileExistsError(destination)
            STORED.rename(destination)
            return
    raise RuntimeError("unknown preference, kept in place")


def after_travel(log, offset, started):
    """Observe the new load locally. No remote commands during travel or settling."""
    found = None
    with log.open("rb") as stream:
        stream.seek(offset)
        tail = b""
        while time.monotonic() - started < 180:
            data = tail + stream.read()
            if b"[KrinikStatus] after load:" in data:
                found = time.monotonic()
                session.say("K16 fresh load at", round(found - started, 1), "s")
            tail = data[-25:] if found is None else b""
            if found is not None and time.monotonic() >= max(started + 45, found + 32):
                return
            time.sleep(.5)
    raise RuntimeError("no settled arrival event")


def stop_own_game(folder):
    marker = folder / "game.txt"
    if not marker.is_file():
        return
    expected = int(marker.read_text("ascii").strip())
    if session.running() and scene.channel.current()[0] != expected:
        raise RuntimeError("the active game is not this run")
    session.stop(folder)


class Continuity(Camera):
    def follow(self, wanted, label):
        if self.see()[0] == 0:
            self.wheel(-1, 1.2)
        return self.near(label, wanted)

    def preferences(self, expected, label):
        stamp = witness()
        actual = stamp[-1]
        if self.verdict(label, abs(expected - actual) <= 1, (expected, actual)):
            (self.run / "preference.json").write_text(json.dumps(stamp), "ascii")

    def first(self):
        self.ready()
        if not self.follow(FIRST_LENGTH, "K14 control before first step"):
            return
        self.wheel(-4, 3.2)
        distance = FIRST_LENGTH * FACTOR ** 4
        self.near("K14 world wheel delivered", distance)
        self.preferences(distance, "K14 before map")
        before_bytes = STORED.read_bytes()
        menu = MAP["Run"](self.run)
        try:
            view = menu.open("Map")
            assert view.get("tab") == "3" and view.get("page") == "1", view
            menu.g.ask(MAP["WHOLE"])
            time.sleep(1.5)
            before = menu.state()
            self.still("map_before", 1600)
            self.post(0x0200, 0, self.middle_of_window())
            time.sleep(.5)
            self.wheel(3, 1.5)
            after = menu.state()
            self.still("map_after", 1600)
            self.say("K14 map", before, after)
            if not map_zoom(before, after):
                self.block("K14 map zoom did not change on window wheel input")
            else:
                self.verdict("K14 map received the wheel", True, (before["zoom"], after["zoom"]))
        finally:
            menu.close()
        self.ready()
        time.sleep(1.2)
        self.near("K14 close map, unchanged arm", distance)
        self.verdict("K14 map kept the preference", STORED.read_bytes() == before_bytes)
        self.wheel(1, 3.2)
        self.near("K14 first notch after closing", EXPECTED)
        self.preferences(EXPECTED, "K15 preference before exit")

    def second(self):
        self.ready()
        saved = stored_number()
        self.preferences(EXPECTED, "K15 test distance before any wheel input")
        log = self.log()
        self.verdict("K15 module read the saved value", any(re.search(rf"build \d+, distance {saved}\b", x) for x in log), log[:1])
        self.follow(saved, "K15 third person after a complete restart")
        self.still("restart", 1600)
        self.wheel(-1, 3)
        new = saved * FACTOR
        self.near("K15 one notch from the saved distance", new)
        self.preferences(new, "K15 next choice persisted")
        menu = MAP["Run"](self.run)
        start = list(map(float, menu.g.ask(MAP["WHERE"]).split()[:3]))
        self.say("K16 entering Wendelbek from", start)
        log = scene.channel.log
        offset = log.stat().st_size
        started = time.monotonic()
        menu.g.console("coc Wendelbek")
        after_travel(log, offset, started)
        self.ready()
        end = list(map(float, menu.g.ask(MAP["WHERE"]).split()[:3]))
        self.verdict("K16 changed location", math.dist(start, end) > 3000, (start, end))
        self.near("K16 distance after travel before input", new)
        self.preferences(new, "K16 stored distance before input")
        self.still("wendelbek", 1600)
        self.wheel(1, 3)
        self.near("K16 one step in the dungeon", saved)
        self.preferences(saved, "K16 preference after travel")


def inside(name, step):
    folder = RUNS / name
    language = json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    turn.mine()
    if folder.exists() or session.running():
        raise RuntimeError("refusing an existing run or game")
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Continuity(folder)
        getattr(game, step)()
        game.verdict("no camera runtime errors", not any(" error " in x for x in game.log()))
    finally:
        stop_own_game(folder)
    session.say("RESULT", game.result())
    return 1 if game.failed else 3 if game.blocked else 0


def go(prefix):
    if not re.fullmatch("[a-z][a-z0-9]{1,12}", prefix):
        raise SystemExit("use a new lowercase name")
    names = [prefix + suffix for suffix in ("a", "b")]
    destination = WORK / (prefix + "_distance.txt")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    if any((RUNS / n).exists() or (WORK / (n + ".out")).exists() for n in names):
        raise SystemExit("name already used")
    with session.with_lock(WHO, "Camera, map and cold restart", 12):
        if session.running() or STORED.exists() or STORED.is_symlink() or KEPT.exists():
            raise SystemExit("busy or existing camera setting, no change")
        state = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
        if state["profile"] != "full":
            raise SystemExit("requires Full")
        main = SCRIPTS / "main.lua"
        if main.stat().st_nlink != 1:
            raise SystemExit("shared script")
        body = with_module(main.read_bytes(), (FEATURE / (NAME + ".lua")).read_bytes())
        result = 0
        with swapped({main: body}, KEPT):
            try:
                for n, step in zip(names, ["first", "second"]):
                    log = WORK / (n + ".out")
                    session.say("start", n, step)
                    code = komp_hidden.run(log, [sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), "inside", n, step],
                                           env={"KOMP_CALM": "1"})
                    lines = log.read_text("utf8", errors="replace")
                    print("\n".join(line for line in lines.splitlines() if re.search("K1[456]|RESULT|Error|FAIL|verified", line)), flush=True)
                    if code not in (0, 3) or "exit 0 verified " not in lines or "RESULT " not in lines:
                        raise SystemExit("failed " + n + " " + lines[-450:])
                    result = max(result, code)
                    if step == "first" and abs(stored_number() - EXPECTED) > 1:
                        raise SystemExit("the first run did not leave the expected setting")
            finally:
                archive_preference(destination, names)
        return result


if __name__ == "__main__":
    task, *args = sys.argv[1:]
    sys.exit({"go": go, "inside": inside}[task](*args))
