"""The moving picture of the notes of launcher 0.6.0: «Играть» after a start that hangs, the question, «Завершить».

    KOMP_LAUNCHER_TREE=<public tree> python -B -X utf8 komp060_film.py <folder>          writes question_ru.webp and question_en.webp

The window of the built launcher at 200 percent on a private Windows desktop, case H1 of komp060_window.py with a camera. The window is painted into memory
by PrintWindow at every look, equal looks become one longer frame. By hand, before the release. [NOT-TESTED]
"""
import ctypes as c
from ctypes import wintypes as wt
from pathlib import Path
import sys
import threading
import time

from PIL import Image, ImageChops

FOLDER = Path(sys.argv[1]).resolve()
sys.argv = [sys.argv[0], str(FOLDER / "work"), "H1", "192"]
import komp060_window as scene  # noqa: E402

w, base, win, stand = scene.w, scene.base, scene.win, scene.stand
SIZE = (1200, 675)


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
        wide, high = box.right - box.left, box.bottom - box.top
        source = wt.HANDLE(win.user.GetWindowDC(self.window))
        copy, picture = wt.HANDLE(gdi.CreateCompatibleDC(source)), wt.HANDLE(gdi.CreateCompatibleBitmap(source, wide, high))
        gdi.SelectObject(copy, picture)
        head, bits = (c.c_uint32 * 10)(40, wide, 2 ** 32 - high, 1 | 32 << 16), c.create_string_buffer(wide * high * 4)
        while self.rolling:
            if not win.user.PrintWindow(self.window, copy, 0):
                break
            gdi.GetDIBits(copy, picture, 0, high, bits, head, 0)
            image = Image.frombuffer("RGB", (wide, high), bits.raw, "raw", "BGRX").resize(SIZE, Image.LANCZOS)
            self.frames.append((time.monotonic(), image))
            time.sleep(.03)
        gdi.DeleteObject(picture)
        gdi.DeleteDC(copy)

    def write(self, file):
        self.rolling = False
        self.join(5)
        kept, lengths = [], []
        for (at, image), following in zip(self.frames, self.frames[1:] + [(self.frames[-1][0] + 1.2, None)]):
            length = round((following[0] - at) * 1000)
            if kept and not ImageChops.difference(kept[-1], image).getbbox():
                lengths[-1] += length
            else:
                kept.append(image)
                lengths.append(length)
        kept[0].save(file, save_all=True, append_images=kept[1:], duration=lengths, loop=0, quality=88, method=6)
        return f"{len(kept)} frames, {sum(lengths) / 1000:.1f} s, {file.stat().st_size // 1024} KB"


def film(lang):
    play = w.plain(w.PLAY[lang])

    def hover(handle):
        win.user.PostMessageW(handle, 0x200, 0, 0x80008)

    def steps(player, start, log):
        first = yield from w.until(lambda s: play in s.own)
        camera = Camera(first.main)
        camera.start()
        time.sleep(1.2)
        hover(first.own[play])
        time.sleep(.5)
        first.press(play)
        question = yield from w.until(scene.asked)
        time.sleep(3.6)
        button = next(h for k, h in question.own.items() if k in scene.END)
        hover(button)
        time.sleep(.6)
        said = camera.write(FOLDER / f"question_{lang}.webp")
        question.press(scene.END)
        scene.ended(start)
        assert scene.played(player), "the game was not started after the answer"
        return said
    return scene.scenario("H1", lang, steps, before=scene.program)


if __name__ == "__main__":
    FOLDER.mkdir(parents=True, exist_ok=True)
    w.OUT = FOLDER / "work"
    with stand.opened():
        scene.fakes.compile_fakes(stand.build["find_csc"](), stand.root)
        for language in ("ru", "en"):
            print(language, film(language), flush=True)
