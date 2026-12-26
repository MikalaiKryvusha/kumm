"""The pictures of the notes of launcher 0.6.0: «Играть», the plate of the start, the window closes. And the sheet «Игра не запустилась».

    KOMP_LAUNCHER_TREE=<public tree> python -B -X utf8 komp060_film.py <folder> [films | stills]      start_ru.webp, start_en.webp, failed_ru.webp, failed_en.webp

The window of the built launcher at 200 percent on a private Windows desktop, cases S1 and S4 of komp060_start.py with a camera, the snow of the season
included. The window is painted into memory by PrintWindow at every look, equal looks become one longer frame. By hand, before the release, with the lock
of the machine: the stand-in has the name of the game. [TESTED: 2026-12-26 · both films and both stills looked at, testcases/reports/2026-12-26_launcher060_start_window.md]
"""
import ctypes as c
from ctypes import wintypes as wt
from pathlib import Path
import sys
import threading
import time

from PIL import Image, ImageChops

FOLDER, PARTS = Path(sys.argv[1]).resolve(), sys.argv[2:]
sys.argv = [sys.argv[0], str(FOLDER / "work"), "S1", "144"]
import komp060_start as scene  # noqa: E402

w, base, win, stand = scene.w, scene.base, scene.win, scene.stand
SIZE = (960, 540)


class Camera(threading.Thread):
    """Looks at one window until it is told to stop, on a thread of its own that belongs to the hidden desktop."""

    def __init__(self, window):
        super().__init__(daemon=True)
        self.window, self.rolling, self.frames = window, True, []

    def run(self):
        gdi, box = c.WinDLL("gdi32"), wt.RECT()
        for f in (win.user.GetWindowDC, gdi.CreateCompatibleDC, gdi.CreateCompatibleBitmap, gdi.SelectObject):
            f.restype = wt.HANDLE
        win.user.SetThreadDesktop(win.desktop)
        win.user.SetThreadDpiAwarenessContext(c.c_void_p(-4))
        win.user.GetWindowRect(self.window, c.byref(box))
        wide, high = self.size = box.right - box.left, box.bottom - box.top
        source = wt.HANDLE(win.user.GetWindowDC(self.window))
        copy, picture = wt.HANDLE(gdi.CreateCompatibleDC(source)), wt.HANDLE(gdi.CreateCompatibleBitmap(source, wide, high))
        gdi.SelectObject(copy, picture)
        head, bits = (c.c_uint32 * 10)(40, wide, 2 ** 32 - high, 1 | 32 << 16), c.create_string_buffer(wide * high * 4)
        while self.rolling:
            if not win.user.PrintWindow(self.window, copy, 0):
                break
            gdi.GetDIBits(copy, picture, 0, high, bits, head, 0)
            self.frames.append((time.monotonic(), bits.raw))   # made smaller after the shoot, that would cost every second look
            time.sleep(.02)
        gdi.DeleteObject(picture)
        gdi.DeleteDC(copy)

    def write(self, file):
        self.rolling = False
        self.join(5)
        self.frames = [(at, Image.frombuffer("RGB", self.size, raw, "raw", "BGRX").resize(SIZE, Image.LANCZOS)) for at, raw in self.frames]
        kept, lengths = [], []
        for (at, image), following in zip(self.frames, self.frames[1:] + [(self.frames[-1][0] + .6, None)]):
            length = round((following[0] - at) * 1000)
            if kept and not ImageChops.difference(kept[-1], image).getbbox():
                lengths[-1] += length
            else:
                kept.append(image)
                lengths.append(length)
        kept[0].save(file, save_all=True, append_images=kept[1:], duration=lengths, loop=0, quality=80, method=4)
        return f"{len(kept)} frames, {sum(lengths) / 1000:.1f} s, {file.stat().st_size // 1024} KB"


class Player(stand.Player):
    """The first screen as a player has it today: the receipt names the published pack before the launcher reads it, so no newer one is offered."""

    def go(self, *args, **more):
        done = super().go(*args, **more)
        for name in ("installation.json", "installation.copy.json"):
            file = self.game / ".komp" / name
            text = file.read_text("utf-8-sig")
            assert '"0.4.4"' in text, name
            file.write_text(text.replace('"0.4.4"', '"0.4.6"'), "utf8")
        return done


stand.Player = Player


def film(lang):
    play = w.plain(w.PLAY[lang])
    keep = {}

    def steps(player, log, state):
        first = yield from w.until(lambda s: play in s.own)
        time.sleep(3)   # the snow has to reach the ground
        camera = keep["camera"] = Camera(first.main)
        camera.start()
        time.sleep(1)
        win.user.PostMessageW(first.own[play], 0x200, 0, 0x80008)
        time.sleep(.5)
        first.press(play)
        state["ready"] = True
        yield from w.until(lambda s: False)
    said = scene.scenario("S1", lang, "window", steps, scene.went_on)
    return said + " · " + keep["camera"].write(FOLDER / f"start_{lang}.webp")


def still(lang):
    def steps(player, log, state):
        yield from scene.started(lang, state)
        found = yield from scene.failed(lang)
        time.sleep(1)
        found.shoot("notes")
        Image.open(w.OUT / f"S4_{lang}" / "notes.webp").convert("RGB").resize(SIZE, Image.LANCZOS).save(FOLDER / f"failed_{lang}.webp", quality=92, method=6)
        return "the sheet of the failed start"
    return scene.scenario("S4", lang, "gone", steps, None)


if __name__ == "__main__":
    FOLDER.mkdir(parents=True, exist_ok=True)
    w.OUT = FOLDER / "work"
    with stand.opened():
        csc = stand.build["find_csc"]()
        scene.fakes.compile_fakes(csc, stand.root)
        scene.compile_scene(csc)
        for language in ("ru", "en"):
            if "stills" not in PARTS:
                print(language, film(language), flush=True)
            if "films" not in PARTS:
                print(language, still(language), flush=True)
