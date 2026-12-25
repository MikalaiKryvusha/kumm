"""komp_film047.py without the game: every scene is walked once as a film and once as a trial against the double of komp_travel047_fake.py. It proves that the stand runs through and nothing about a picture.

  python -B -X utf8 testcases/tools/komp_film047_fake.py
"""
import contextlib
import io
from pathlib import Path
import tempfile
import time

import komp_film047 as F
import komp_travel047_fake as fake
from cases import VIEW


class Game(fake.Game):
    reach = 1

    def __init__(self, folder):
        super().__init__("ru")
        self.run, self.pov, self.arrows, self.stills = Path(folder), 1, 0, 0

    def console(self, line):
        if line.split()[0] in ("fw", "tcai", "tai", "player.setav") or "ShowFPS" in line or "timescale" in line:
            return
        super().console(line)

    def still(self, label, width=0):
        self.stills += 1

    def put(self, base, distance=0):
        return "ff000800"

    def ready_up(self):
        self.pov = 0

    def press(self, action, frames=0):
        if "TogglePOV" in action:
            self.pov = (self.pov + 1) % 3
        elif "Activate" in action and self.arrows:
            self.arrows -= 1
        else:
            super().press(action, frames)

    def ask(self, body, arg=""):
        if body == F.CVARS:
            return " ".join(f"{n}={self.rays.get(n, 1)}" for n in arg.split())
        if body == F.WALK:
            x, y = map(float, arg.split(";")[-1].split(","))
            # a wall lets him come a part of the way, at the sign the old case called that a passage
            self.place = tuple(p + (q - p) * self.reach for p, q in zip(self.place, (x / F.UNREAL, -y / F.UNREAL)))
            return "walks"
        if body == F.SHOOT:
            self.arrows += 1
        if body == F.ARROWS:
            return str(self.arrows)
        if body == VIEW:
            return f"pov {self.pov} away 0"
        if "bIsCrouched" in body:
            return "false"
        if "GetControlRotation().Yaw" in body and body.startswith("return"):
            return "10"
        if body.lstrip().startswith("for _,o in"):
            x, y = F.travel.unreal(self.place)
            return f"{x + 400} {-y}"
        if body in (F.SHOOT, F.PICK, F.GAZE, F.FILTERS, F.MOVE, F.menu_film.RESIZE) or "SetIgnoreLookInput" in body:
            return "ok"
        return super().ask(body, arg)


class Tape:
    def __init__(self, pid, path):
        Path(path).write_bytes(bytes(2_000_000))

    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass


def main():
    clock = [0.0]
    time.sleep = lambda s: clock.__setitem__(0, clock[0] + s)
    time.monotonic = time.time = lambda: clock.__setitem__(0, clock[0] + .01) or clock[0]
    F.session.running = lambda: True
    F.menu_film.Tape = Tape
    F.subprocess.run = lambda command, **_: Path(command[-1]).write_bytes(b"sheet")
    import komp_brew201 as today
    for name in ("stock", "open", "leave"):
        setattr(today.Brew, name, lambda self: "button|")
    today.Brew.fill = lambda self, pair: None
    import komp_hidden_still as hidden
    hidden.window, hidden.user = (lambda pid: 1), type("User", (), {"PostMessageW": staticmethod(lambda *a: 1)})
    seen_create = today.CREATE
    for trial in (False, True):
        for scene, (_, hour, *_) in F.SCENES.items():
            with tempfile.TemporaryDirectory() as folder:
                game = Game(folder)
                ask = game.ask
                game.ask = lambda body, arg="", ask=ask: "asked" if body == seen_create else ask(body, arg)
                film = F.Film.__new__(F.Film)
                film.g, film.open_action, film.bad, film.see, film.language, film.words, film.forms, film.hour_at, film.trial = game, "OPEN", [], [], "ru", game.words, game, None, trial
                film.scene = type("Scene", (), {"send": lambda *a: "OK"})()
                said = io.StringIO()
                with contextlib.redirect_stdout(said):
                    film.begin()
                    film.case(scene, lambda: getattr(film, scene)(hour))
                films = sorted(p.name for p in Path(folder).glob("*.mp4"))
                assert not film.bad and (game.stills >= 3 if trial else films), (scene, trial, film.bad, said.getvalue()[-900:])
                print("PASS", "trial" if trial else "film ", scene, f"{game.stills} stills" if trial else " ".join(films))


    for scene, reach, wants in (("gate", .3, 1), ("posts", .1, len(F.POSTS))):
        with tempfile.TemporaryDirectory() as folder:
            film = F.Film.__new__(F.Film)
            film.g, film.bad, film.see, film.trial = Game(folder), [], [], True
            film.g.reach = reach
            with contextlib.redirect_stdout(io.StringIO()):
                film.begin()
                film.case(scene, lambda: getattr(film, scene)(10))
            assert len(film.bad) == wants, (scene, film.bad)
            print("PASS a wall turns", scene, "red,", wants, "times")
    posts = ((0, 0), (100, 0))
    for way, want in ((((50, -200), (50, 200)), "through"), (((50, -200), (50, -30)), "stopped"), (((50, -200), (50, 20)), "stopped"), (((50, -200), (180, -50), (180, 50), (50, 200)), "around"),
                      (((50, 200), (-60, 30), (-60, -30), (50, -200)), "around"), (((90, -100), (90, 100)), "through")):
        assert F.crossed(way, posts) == want, (way, F.crossed(way, posts))
    print("PASS through, around and stopped are told apart, six ways")

    # house rule 4: one of the two is 0, nothing may be filmed, and a trial goes on. inside() itself is asked, with the game replaced
    F.session.start = F.session.stop = lambda *_: None
    F.travel.edition, F.turn.SAVES = lambda: "ru", {("full", "ru"): ""}
    for mode, rays, films, code in (("film", {}, 1, 0), ("film", {F.RAYS[0]: 0}, 0, 1), ("film", {F.RAYS[1]: 0}, 0, 1), ("look", {F.RAYS[0]: 0}, 1, 0)):
        taken = []

        class Film(F.Film):
            def __init__(self, _):
                self.g, self.bad, self.see = Game(tempfile.gettempdir()), [], []
                self.g.rays = rays

            def begin(self): pass
            def road(self, _): taken.append("road")
        kept, F.Film = F.Film, Film
        said = io.StringIO()
        try:
            with contextlib.redirect_stdout(said):
                F.inside(mode, "road", "none")
        except SystemExit as end:
            assert (len(taken), end.code) == (films, code), (mode, rays, taken, end.code, said.getvalue())
        F.Film = kept
        assert code == 0 or "house rule 4" in said.getvalue(), said.getvalue()
        print("PASS", mode, rays or "both rays on", "->", "filmed" if taken else "refused", "exit", code)


if __name__ == "__main__":
    main()
