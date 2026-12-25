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
        if body == F.WALK:
            x, y = map(float, arg.split(";")[-1].split(","))
            self.place = x / F.UNREAL, -y / F.UNREAL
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


if __name__ == "__main__":
    main()
