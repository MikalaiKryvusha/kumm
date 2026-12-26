"""The same updates by the buttons of the window: komp_updates_window.py <folder for the pictures> [<old launcher.exe>]

The small packs and the site of komp_updates_install.py, the launcher on a private Windows desktop, nothing appears on Nikolai's screen.
W1  0.4.4 is installed, 0.4.5 lies in pieces: the button «Обновить сборку», the question, then 0.4.5 is installed and «Играть» is there.
W2  the release that holds the voices is gone: the sentence about it and «Играть», no button for the pack.
W3  a published old launcher sees the new pack and the new launcher: it offers the launcher and no pack, «Играть» stays.
Russian and English each. The launcher draws its pictures itself, <folder>/<case>/NNN_<screen>_<language>.png, end.webp is the window at the end of the case: look at it, the
sentence of W2 is compared with the log only. A third argument names the one case to run. Exit 1 when a case fails.
"""
import ctypes as c
from ctypes import wintypes as wt
import os
from pathlib import Path
import re
import shutil
import sys
import threading
import time
import uuid

from PIL import Image

import komp159_instance as win
from komp042_window import click, controls
import komp_updates_install as stand

out = Path(sys.argv[1]).resolve()
older = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
DPI = "96"
PLAY = {"ru": "Играть", "en": "Play"}
UPDATE = {"ru": "обновить сборку", "en": "update mod pack"}
SAID = {"ru": "В выпуске 0.4.4 не хватает файлов для сборки 0.4.5. Попробуйте позже.",
        "en": "Release 0.4.4 lacks files for mod pack 0.4.5. Please try again later."}


def entry(version):
    """The launcher in the feed, under the address the window demands. Nobody presses its button here."""
    name = f"KrinikOblivionLauncher_{version}.exe"
    site = f"https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/launcher-v{version}/{name}"
    return dict(tag_name="launcher-v" + version, body="", assets=[dict(name=name, size=21_000_000, digest="sha256:" + "a" * 64, state="uploaded",
                                                                       browser_download_url=site)])


def number(exe):
    return re.search(r"_(\d+\.\d+\.\d+)$", exe.stem)[1]


def seen(pid, main):
    """Everything with a caption in the windows of this launcher, enabled controls only."""
    result = dict(controls(main))

    @win.callback
    def collect(other, _):
        owner, popup = wt.DWORD(), wt.HWND(other)
        win.user.GetWindowThreadProcessId(popup, c.byref(owner))
        if owner.value == pid and other != main.value and win.user.IsWindowVisible(popup):
            result.update(controls(popup))
        return True
    win.user.EnumDesktopWindows(win.desktop, collect, 0)
    return result


def still(window, file):
    """The window as it is painted at this moment. The launcher's own pictures come only when the screen changes, a new line in it is not one."""
    gdi, box = c.WinDLL("gdi32"), wt.RECT()
    for f in (win.user.GetWindowDC, gdi.CreateCompatibleDC, gdi.CreateCompatibleBitmap, gdi.SelectObject):
        f.restype = wt.HANDLE

    def paint():
        win.user.SetThreadDesktop(win.desktop)
        win.user.SetThreadDpiAwarenessContext(c.c_void_p(-4))
        win.user.GetWindowRect(window, c.byref(box))
        w, h = box.right - box.left, box.bottom - box.top
        source = wt.HANDLE(win.user.GetWindowDC(window))
        copy = wt.HANDLE(gdi.CreateCompatibleDC(source))
        picture = wt.HANDLE(gdi.CreateCompatibleBitmap(source, w, h))
        gdi.SelectObject(copy, picture)
        win.user.PrintWindow(window, copy, 0)
        head = (c.c_uint32 * 10)(40, w, 2 ** 32 - h, 1 | 32 << 16)
        bits = c.create_string_buffer(w * h * 4)
        gdi.GetDIBits(copy, picture, 0, h, bits, head, 0)
        Image.frombuffer("RGB", (w, h), bits.raw, "raw", "BGRX").save(file, lossless=True)
        gdi.DeleteObject(picture)
        gdi.DeleteDC(copy)
        win.user.ReleaseDC(window, source)
    thread = threading.Thread(target=paint)
    thread.start()
    thread.join(20)


LIMIT = 60   # seconds for one walk, komp060_start.py waits for more


def walk(name, launcher, lang, feed, act):
    """Start the launcher over a game folder with 0.4.4 and let `act` look at the captions until it returns a sentence."""
    player = stand.Player(name + lang)
    profile = ("full", lang, "SynthVoiceRu" if lang == "ru" else "original")
    code, said, _ = player.go("0.4.4", profile, "cold")
    assert code == 0, said[-600:]
    state, frames = player.here / "state", out / f"{name}_{lang}"
    state.mkdir(exist_ok=True)
    shutil.rmtree(frames, ignore_errors=True)
    frames.mkdir(parents=True)
    (state / "language.txt").write_text(lang, "utf8")
    (state / "game.txt").write_text(str(player.game), "utf8")
    app = player.here / launcher.name
    shutil.copyfile(launcher, app)
    stand.feeds[player.run] = feed(player.run)
    stand.logs[player.run] = []
    win.root, win.name = player.here, "KompUpd" + uuid.uuid4().hex
    win.desktop = wt.HANDLE(win.user.CreateDesktopW(win.name, None, None, 0, 0x1ff, None))
    if not win.desktop:
        raise c.WinError(c.get_last_error())
    win.env = dict(os.environ, KRINIK_LAUNCHER_STATE_DIR=str(state), KRINIK_LAUNCHER_FEED=f"{stand.url}/{player.run}/releases", TMP=str(player.here),
                   TEMP=str(player.here), KRINIK_LAUNCHER_FRAMES=str(frames) + ";" + DPI, KRINIK_LAUNCHER_SEARCH_ROOTS=str(player.game), KRINIK_LAUNCHER_STEAM=str(state))
    win.env.pop("KRINIK_LAUNCHER_DRY", None)
    pid, main, end = win.start(app), None, time.monotonic() + LIMIT
    try:
        while time.monotonic() < end:
            time.sleep(.15)
            assert pid in win.live(), "the launcher closed"
            main = main or win.windows().get(pid)
            if main:
                answer = act(player, seen(pid, main), stand.logs[player.run], (player.here / "KrinikOblivionLauncher.log"))
                if answer:
                    time.sleep(1)
                    still(main, frames / "end.webp")
                    return answer
        raise TimeoutError(f"captions at the end: {list(seen(pid, main)) if main else 'no window'}")
    finally:
        if main:
            win.user.PostMessageW(main, 16, 0, 0)
        if win.kernel.WaitForSingleObject(win.processes[pid], 6000) == 258:
            win.kernel.TerminateProcess(win.processes[pid], 1)
        win.kernel.CloseHandle(win.processes.pop(pid))
        win.user.CloseDesktop(win.desktop)


def update(lang):
    pressed = []

    def act(player, captions, _, log):
        button = next((k for k in captions if k.lower().strip(" ?…") == UPDATE[lang]), None)
        if button and not pressed:
            click(captions[button])
            pressed.append(button)
        yes = next((k for k in captions if k.lower().replace("&", "") in ("да", "yes", "подтвердить", "confirm")), None)
        if yes and any("0.4.5" in k and "0.4.4" in k for k in captions):
            win.user.PostMessageW(captions[yes], 0xf5, 0, 0)
        state = player.state()
        if pressed and state and state["version"] == "0.4.5" and PLAY[lang] in captions:
            player.is_on("0.4.5", ("full", lang, state["voice"]))
            return f"pressed «{pressed[0]}», 0.4.5 is installed, «{PLAY[lang]}» is there"
        return None
    return walk("W1", stand.app, lang, lambda run: [entry(number(stand.app))] + stand.feed_of(run, stand.VERSIONS[:5]), act)


def gone(lang):
    def act(player, captions, asked, log):
        text = log.read_text("utf-8-sig", errors="replace") if log.exists() else ""
        if "Inventory unavailable" not in text or PLAY[lang] not in captions:
            return None
        assert SAID[lang] in text, text[-600:]
        assert not any(k.lower().strip(" ?…") == UPDATE[lang] for k in captions), list(captions)
        assert {k for k, _ in asked} <= {"0.4.5/cumulative.json"} and player.state()["version"] == "0.4.4", asked
        return f"«{SAID[lang]}», «{PLAY[lang]}» stays, no button for the pack"
    return walk("W2", stand.app, lang, lambda run: [entry(number(stand.app))] + [r for r in stand.feed_of(run, stand.VERSIONS[:5]) if r["tag_name"] != "v0.4.4"], act)


def old(lang):
    since = []

    def act(player, captions, asked, log):
        if PLAY[lang] not in captions:
            return None
        since.append(time.monotonic())
        if since[-1] - since[0] < 4:            # the feed has long answered by then
            return None
        assert not any(k.lower().strip(" ?…") == UPDATE[lang] for k in captions), list(captions)
        offer = [k for k in captions if ("лаунчер" in k.lower() or "launcher" in k.lower()) and ("обнов" in k.lower() or "update" in k.lower())]
        assert offer and not asked and player.state()["version"] == "0.4.4", (list(captions), asked)
        return f"offers «{offer[0]}», «{PLAY[lang]}» stays, no button for the pack"
    return walk("W3", older, lang, lambda run: [entry(number(stand.app))] + stand.feed_of(run, stand.VERSIONS[:5]), act)


if __name__ == "__main__":
    if stand.game_runs():
        raise SystemExit("The game runs, the launcher refuses to install beside it. Try again later.")
    failed = 0
    with stand.opened():
        for case, action in {"W1 update by the button": update, "W2 the source is gone": gone, "W3 an old launcher": old if older else None}.items():
            for lang in ("ru", "en") if action and case.startswith(sys.argv[3] if len(sys.argv) > 3 else "") else ():
                try:
                    print("PASS", case, lang, "·", action(lang), flush=True)
                except Exception as error:  # noqa: BLE001 - every failure is printed with its case
                    failed += 1
                    print("FAIL", case, lang, "·", type(error).__name__, str(error)[:900], flush=True)
    print("pictures in", out)
    sys.exit(bool(failed))
