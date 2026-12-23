"""Bug 274: does the game fall when a PLAYER cuts a spoken line short with E («Пропустить»)? Case set testcases/TC_komp043.md, S1 to S6.

  skip274.py start <run> [prison]          lock kumm-voices is held by the caller. The usual test save, or the autosave of the prison
  skip274.py people <run> [names] [ways]   every person of PEOPLE, the line is cut in every way of WAYS, then the talk is left
  skip274.py prison <run> [seconds] [shift] the opening scene, every line of the menu is skipped, the first answer is taken with E
  skip274.py count <run>                   the numbers of skips.tsv, without the game
  skip274.py stop <run>                    quit, saves back

The key is the real E of the keyboard, as a player presses it. Before and after each press the subtitle is read through the remote.
Two kinds of people: an ordinary greeting leads to the answers, a «goodbye» greeting ends the talk by itself (flag Goodbye of the line,
goodbye.py). The second kind closes the menu at the very moment the line is cut, that is the place of the crash of
23 December 04:42. A process that is gone ends the case at once and is written down as GONE.
[TESTED: 2026-12-23 · testcases/reports/2026-12-23_komp043_skip274.md]
"""
from collections import Counter
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402
from king import NEAREST, GUARDS_NEAR, TALK  # noqa: E402
from talk import AWAY, CONTINUE  # noqa: E402
import voices  # noqa: E402

ROOT = HERE.parents[2]
RUNS = ROOT / ".work/skip274/runs"
WHO = "kumm-voices"
SAVE = ROOT / ".work/save276/overlay_clean"
PRISON = ROOT / ".work/skip274/prison_save"
E, ESC = 0x45, 0x1B
PEOPLE = {
    # The greeting ends the talk by itself.
    "claudius": ("00071D4B", "goodbye"), "ocato": ("00014699", "goodbye"), "arne": ("00026ADC", "goodbye"), "ortis": ("00026AD9", "goodbye"),
    "hopeful": ("000A713B", "goodbye"), "casta": ("000A9487", "goodbye"),
    # The greeting leads to the answers.
    "adamus": ("0002FB2B", "answers"), "jastira": ("0001783A", "answers"), "thedret": ("0A000F76", "answers"), "beggar": ("0001C458", "answers"),
}
# Seconds after the line has begun, then the gaps between further presses of E.
WAYS = {"early": (.2,), "middle": (2.5,), "double": (1.5, .08), "burst": (1.0, .07, .07, .07, .07, .07), "steady": (.8, .5, .5, .5)}


# The world stands still while the talk menu is open, with answers or without them.
MENU = "return tostring(FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing())"


def continued(live):
    """Click quest windows away: «Continue» stands in the middle when it is alone, else on the right. The place moves with the length of the text."""
    for y in (1429, 1586, 1507, 1350, 1665):
        for x in (1920, 2541):
            if live.ask(CONTINUE) == "false":
                return
            live.click(x, y)
            time.sleep(1.2)
    raise RuntimeError("a window stays open")


class Gone(Exception):
    pass


class Player:
    def __init__(self, name):
        from cases import Combat
        self.live, self.name, self.who, self.way = Combat(RUNS / name), name, "", ""
        self.log = (RUNS / name / "skips.tsv").open("a", encoding="utf-8")

    def note(self, kind, text=""):
        self.log.write("\t".join((time.strftime("%H:%M:%S"), self.who, self.way, kind, text.replace("\t", " | ")[:200])) + "\n")
        self.log.flush()
        self.live.say(self.who, self.way, kind, text[:110])

    def talk(self):
        """(is a line spoken, its text, are there answers). The remote answers only while the game lives."""
        if not session.running():
            self.note("GONE")
            raise Gone
        row = self.live.ask(TALK).split("\t")
        return (row[2] == "true", row[3].strip(), bool(row[4].strip())) if len(row) > 4 else (False, "", False)

    def record(self, label):
        """30 frames a second until stop(). A killed ffmpeg left 36 bytes in run s1, so this one is asked to end with its own key q."""
        from komp_live import user
        self.live.focus()
        path = RUNS / self.name / f"{label}_{time.strftime('%H%M%S')}.mp4"
        return subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-filter_complex",
                                 f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=30", "-r", "30", "-fps_mode", "cfr",
                                 "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "30", "-b:v", "0", str(path)],
                                stdin=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)

    @staticmethod
    def stop(film):
        film.communicate(b"q", timeout=30)
        assert film.returncode == 0, "no recording"

    def tap(self, code=E):
        """One press without the pause that Live.key makes, so a double press stays a double press."""
        from komp_live import user
        assert self.live.focused(), "the game is not in front"
        scan = user.MapVirtualKeyW(code, 0)
        user.keybd_event(code, scan, 0, 0)
        time.sleep(.04)
        user.keybd_event(code, scan, 2, 0)

    def cut(self, way):
        """Waits for a line, cuts it in the given way and reads what became of it."""
        end = time.time() + 12
        while not (state := self.talk())[0]:
            if time.time() > end:
                self.note("SILENT", state[1])
                return False
            time.sleep(.15)
        for pause in WAYS[way]:
            time.sleep(pause)
            self.tap()
        time.sleep(.25)
        after = self.talk()
        self.note("CUT" if not after[0] or after[1] != state[1] else "SPEAKS AGAIN", f"{state[1][:70]} -> {after[1][:70] if after[0] else 'silent'}")
        return True

    def leave(self):
        """Out of the talk as a player: skip what is spoken, Esc at the answers. Three quiet seconds are the end."""
        quiet, end = 0, time.time() + 40
        while time.time() < end:
            speaks, text, answers = self.talk()
            if speaks:
                self.tap()
                self.note("CUT", text[:70] + " -> on the way out")
                quiet = 0
            elif answers or self.live.ask(MENU) == "true":
                self.tap(ESC)
                self.note("ESC", "answers" if answers else "no topics")
                quiet = 0
                time.sleep(.6)
            else:
                quiet += 1
                if quiet > 2:
                    return True
            time.sleep(.4)
        self.note("STAYS OPEN")
        raise SystemExit("the talk stays open")


def start(name, place=""):
    import os
    if place == "prison":
        os.environ.pop("KOMP_CALM", None)  # the guards and the Emperor have to walk
        source = ROOT / ".work/komp043/prison_0802/after/SaveGames"
        PRISON.mkdir(parents=True, exist_ok=True)
        for file in [*source.glob("autosave 1*.sav"), source / "saves_meta.sav"]:
            shutil.copy2(file, PRISON / file.name)
        session.start(RUNS / name, WHO, PRISON)
    else:
        os.environ["KOMP_CALM"] = "1"
        session.start(RUNS / name, WHO, SAVE)


def people(name, names="", ways=""):
    p = Player(name)
    live = p.live
    continued(live)
    live.ready()
    if not live.state.get("ai_on"):
        # komp_enter.py had switched both kinds of AI off. A person without AI does not leave a talk as the people of a player do.
        live.console("tai")
        live.console("tgm")
        live.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        live.keep(ai_on=True)
    wanted = names.split(",") if names else list(PEOPLE)
    for p.who in wanted:
        base, kind = PEOPLE[p.who]
        continued(live)
        live.place(base, 110)
        live.ask(voices.FREEZE, live.state["target"])
        for side in ("front", "behind", "front"):
            live.step(110, side)
            if float(live.look().split("distance=")[1].split()[0]) < 180:
                break
        live.first_person()
        plan = ways.split(",") if ways else list(WAYS)
        film = p.record(p.who)
        try:
            for p.way in plan:
                live.focus()
                live.track("head", "Actions/IA_Game_Actions_Activate", 20, 23, 28)
                # The aim runs frame by frame for half a second, the talk begins in it.
                time.sleep(.8)
                spoke = p.cut(p.way)
                if spoke and kind == "goodbye" and p.talk() == (False, "", False):
                    p.note("TALK OVER")
                p.leave()
                time.sleep(.6)
        finally:
            p.stop(film)
        live.still(f"end_{p.who}", 1100)
        live.ask(AWAY, live.state["target"])
        time.sleep(.5)
    count(name)


def prison(name, seconds=330, shift=0):
    p = Player(name)
    p.who, live, seconds = "prison", p.live, int(seconds)
    live.focus()
    film = p.record("scene")
    began = time.time()
    time.sleep(1)
    live.key(0x57, .5)  # half a second of W wakes Valen Dreth
    back, ways, number, looked = False, list(WAYS), int(shift), 0  # the shift gives the last line another way of cutting
    while time.time() - began < seconds - 6:
        speaks, text, answers = p.talk()
        if speaks and text:
            p.way = ways[number % len(ways)]
            number += 1
            p.cut(p.way)
        elif answers:
            p.way = "answer"
            p.note("ANSWER")
            p.tap()
            time.sleep(.6)
        elif not back and time.time() - looked > 2:
            looked = time.time()
            if int(live.ask(NEAREST)) < GUARDS_NEAR:
                back = True
                p.note("GUARDS")
                for _ in range(3):  # back to the window, by the player's own way
                    live.key(0x53, .9)
                    time.sleep(.3)
        time.sleep(.15)
    p.stop(film)
    live.still("scene_end", 1100)
    count(name)


def count(name):
    rows = [line.split("\t") for line in (RUNS / name / "skips.tsv").read_text("utf-8").splitlines()]
    print(Counter((r[1], r[3]) for r in rows))
    total = Counter(r[3] for r in rows)
    print("CUT", total["CUT"], "GONE", total["GONE"], "SILENT", total["SILENT"], "SPEAKS AGAIN", total["SPEAKS AGAIN"], flush=True)


if __name__ == "__main__":
    single = dict(start=start, people=people, prison=prison, count=count, stop=lambda name: session.stop(RUNS / name))
    if len(sys.argv) < 3 or sys.argv[1] not in single:
        raise SystemExit(__doc__)
    single[sys.argv[1]](*sys.argv[2:])
