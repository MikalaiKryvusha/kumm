"""Use the published launcher on an isolated copy prepared by komp040_transfer.py --window."""
import ctypes as c
from ctypes import wintypes as wt
import json
import shutil
import time
import uuid

import komp159_instance as win


def controls(parent):
    found = {}
    @win.callback
    def visit(h, unused):
        hwnd = wt.HWND(h)
        if win.user.IsWindowVisible(hwnd) and win.user.IsWindowEnabled(hwnd):
            text = c.create_unicode_buffer(512)
            win.user.SendMessageTimeoutW(hwnd, 13, len(text), text, 2, 300, None)
            if text.value:
                found[text.value] = hwnd
        return True
    win.user.EnumChildWindows(parent, visit, 0)
    return found


def click(hwnd):
    win.user.PostMessageW(hwnd, 0x201, 1, 0x80008)
    win.user.PostMessageW(hwnd, 0x202, 0, 0x80008)


def walk(root, launcher, env, lang, output, wanted):
    assert (root/'fixture-only').is_file() and root.parent == output
    assert env['KRINIK_LAUNCHER_FEED'].startswith('http://127.0.0.1:')
    game = root/'game'
    state = root/'state'
    state.mkdir(exist_ok=True)
    (state/'language.txt').write_text(lang, 'utf8')
    (state/'game.txt').write_text(str(game), 'utf8')
    app = root/launcher.name
    shutil.copyfile(launcher, app)
    log = root/'KrinikOblivionLauncher.log'
    def lines():
        return log.read_text('utf-8-sig',errors='replace') if log.exists() else ''
    def version():
        try:
            return json.loads((game/'.komp/installation.json').read_text('utf-8-sig'))['version']
        except (ValueError,OSError):
            return None
    assert version()=='0.4.1'
    win.root = root
    win.name = 'KompPack'+uuid.uuid4().hex
    win.desktop = wt.HANDLE(win.user.CreateDesktopW(win.name,None,None,0,0x1ff,None))
    if not win.desktop:
        raise c.WinError(c.get_last_error())
    try:
        # Dry mode records the external notes link, but stops before a real update.
        for dry in (True,False):
            frames = output/('notes' if dry else 'update')
            frames.mkdir(exist_ok=True)
            win.env = dict(env,KRINIK_LAUNCHER_FRAMES=str(frames)+';96',
                           KRINIK_LAUNCHER_SEARCH_ROOTS=str(game),KRINIK_LAUNCHER_STEAM=str(state),
                           KRINIK_LAUNCHER_FEED=env['KRINIK_LAUNCHER_FEED']+'/releases')
            if not dry:
                win.env.pop('KRINIK_LAUNCHER_DRY')
            pid = win.start(app)
            main = None
            last = None
            pressed = False
            try:
                end = time.monotonic()+80
                while time.monotonic()<end:
                    time.sleep(.15)
                    if pid not in win.live():
                        raise RuntimeError('Launcher closed')
                    handle = win.windows().get(pid)
                    if not handle:continue
                    if not main:main=handle
                    buttons = controls(main)
                    # The frame capture hook moves the modal without activating it. Inspect
                    # every visible top-level window of this child on its private desktop.
                    @win.callback
                    def collect(other,unused):
                        owner=wt.DWORD()
                        popup=wt.HWND(other)
                        win.user.GetWindowThreadProcessId(popup,c.byref(owner))
                        if owner.value==pid and other!=main.value and win.user.IsWindowVisible(popup):
                            buttons.update(controls(popup))
                        return True
                    win.user.EnumDesktopWindows(win.desktop,collect,0)
                    if list(buttons)!=last:
                        last=list(buttons)
                        print(lang, 'dry' if dry else 'live', last,flush=True)
                    if not pressed:
                        key = next((k for k in buttons if k.lower().strip(' ?…') in
                                    (('что нового','what’s new',"what\'s new") if dry else ('обновить сборку','update mod pack'))),None)
                        if key:
                            if dry:
                                # ReleaseNotesButton is a WinForms Button; activate it with Space.
                                win.user.PostMessageW(buttons[key],0x100,32,1)
                                win.user.PostMessageW(buttons[key],0x101,32,0xc0000001)
                            else:
                                click(buttons[key])
                            pressed=True
                    elif dry:
                        if f'/releases/tag/v{wanted}#' in lines():
                            print('notes',next(l for l in lines().splitlines() if f'/releases/tag/v{wanted}#' in l))
                            break
                    elif version()==wanted and ('Играть' if lang=='ru' else 'Play') in buttons:
                        time.sleep(.7)
                        break
                    else:
                        yes = next((k for k in buttons if k.lower().replace('&','') in ('да','yes','подтвердить','confirm')),None)
                        if yes and any(wanted in k and '0.4.1' in k for k in buttons):
                            win.user.PostMessageW(buttons[yes],0xf5,0,0)
                else:
                    raise TimeoutError('No expected transition')
            finally:
                print(lines()[-900:],flush=True)
                if main:win.user.PostMessageW(main,16,0,0)
                if win.kernel.WaitForSingleObject(win.processes[pid],6000)==258:
                    win.kernel.TerminateProcess(win.processes[pid],1)
                    win.kernel.WaitForSingleObject(win.processes[pid],5000)
                win.kernel.CloseHandle(win.processes.pop(pid))
    finally:
        win.user.CloseDesktop(win.desktop)
