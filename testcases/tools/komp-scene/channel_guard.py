"""Guard the local KompScene command channel. No game input during readiness checks."""
import ctypes as ct
from ctypes import wintypes as wt
from datetime import datetime
import json
import os
from pathlib import Path
import re
import time
import uuid


class RemoteError(SystemExit):
    """Stop callers including old one-shot scripts. Never turn this into an automatic retry."""


class NotReady(RemoteError):
    pass


# A load of an exterior and a garbage pass hold the window for seconds, bug 334. The host asks once more right after a travel whose command
# the game has confirmed already, and two runs ended there with the game alive, d35rupace57b and d35rushots57c. So a silent window is
# asked again for this many seconds. Nothing is sent to the game meanwhile.
PATIENCE = 30


def window(exe, patience=None):
    """Find a visible top-level window belonging to this exact installation and boot. Waits while it is silent."""
    until = time.monotonic() + (PATIENCE if patience is None else patience)
    user = ct.WinDLL("user32", use_last_error=True)
    kernel = ct.WinDLL("kernel32", use_last_error=True)
    callback = ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    user.EnumWindows.argtypes = [callback, wt.LPARAM]
    user.GetWindowThreadProcessId.argtypes = [wt.HWND, ct.POINTER(wt.DWORD)]
    user.IsWindowVisible.argtypes = [wt.HWND]
    user.SendMessageTimeoutW.argtypes = [wt.HWND,wt.UINT,wt.WPARAM,wt.LPARAM,wt.UINT,wt.UINT,ct.c_void_p]
    user.GetWindowTextLengthW.argtypes = [wt.HWND]
    user.IsWindow.argtypes = [wt.HWND]
    kernel.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
    kernel.OpenProcess.restype = wt.HANDLE
    kernel.CloseHandle.argtypes = [wt.HANDLE]
    kernel.QueryFullProcessImageNameW.argtypes = [wt.HANDLE, wt.DWORD, wt.LPWSTR, ct.POINTER(wt.DWORD)]
    kernel.GetProcessTimes.argtypes = [wt.HANDLE] + [ct.POINTER(ct.c_ulonglong)] * 4
    found = {}
    target = os.path.normcase(os.path.abspath(exe))

    @callback
    def visit(hwnd, _):
        if not user.IsWindowVisible(hwnd) or not user.GetWindowTextLengthW(hwnd):
            return True
        pid = wt.DWORD()
        user.GetWindowThreadProcessId(hwnd, ct.byref(pid))
        handle = kernel.OpenProcess(0x1000, False, pid.value)
        if not handle:
            return True
        try:
            path = ct.create_unicode_buffer(1024)
            count = wt.DWORD(len(path))
            if (kernel.QueryFullProcessImageNameW(handle, 0, path, ct.byref(count))
                    and os.path.normcase(path.value) == target):
                times = [ct.c_ulonglong() for _ in range(4)]
                if kernel.GetProcessTimes(handle, *(ct.byref(t) for t in times)):
                    started = times[0].value / 10000000 - 11644473600
                    # WM_NULL has no input effect. IsHungAppWindow stayed true on a
                    # responsive UnrealWindow even while it answered in under 3 ms.
                    replied = user.SendMessageTimeoutW(hwnd,0,0,0,0x21,750,None)
                    while not replied and time.monotonic() < until and user.IsWindow(hwnd):
                        time.sleep(0.25)
                        replied = user.SendMessageTimeoutW(hwnd,0,0,0,0x21,750,None)
                    found[pid.value, started] = not replied or found.get((pid.value, started), False)
        finally:
            kernel.CloseHandle(handle)
        return True

    if not user.EnumWindows(visit, 0) or len(found) != 1:
        raise NotReady("GAME_WINDOW: expected one visible game from this installation")
    (pid, started), hung = next(iter(found.items()))
    if hung:
        raise NotReady(f"WINDOW_UNRESPONSIVE: pid={pid}, no command sent")
    return pid, started


class Channel:
    def __init__(self, scripts, records, timeout=15):
        self.scripts = Path(scripts)
        self.records = Path(records)
        self.log = self.scripts.parents[2] / "UE4SS.log"
        self.exe = self.log.parent.parent / "OblivionRemastered-Win64-Shipping.exe"
        self.timeout = timeout
        self.bound = None

    def current(self):
        pid, started = window(self.exe)
        try:
            with self.log.open("rb") as f:
                # The loader truncates this log on startup. Its first timestamp must
                # belong to this process, even if an old file was just touched.
                stamp = f.readline()[:20].decode("ascii")
                opened = datetime.strptime(stamp, "[%Y-%m-%d %H:%M:%S").timestamp()
                if opened + 1 <= started:
                    raise NotReady("STALE_LOG: waiting for this game's UE4SS startup")
                session = None
                menu = False
                # The mod can restart within one game process. Use its last boot.
                body = f.read()
                marker = b"[KompScene] boot "
                if marker in body:
                    token = body.rpartition(marker)[2].partition(b"\n")[0].strip()
                    if re.fullmatch(rb"[0-9a-f]{16}",token):
                        session = token.decode("ascii")
                menu = b"[KrinikOblivionManager] Main-menu logo, version and feedback ready" in body
        except (OSError,ValueError) as e:
            raise NotReady(f"STARTUP_LOG: {e}") from e
        if not session:
            raise NotReady("REMOTE_BOOT: no current KompScene handshake")
        if not menu:
            raise NotReady("MENU_NOT_READY: no current main-menu confirmation")
        if self.bound is not None and self.bound != (pid,started,session):
            raise RemoteError("SESSION_CHANGED: discard the old test sequence")
        return pid,started,session

    def wait(self, seconds):
        deadline = time.monotonic() + seconds
        while True:
            try:
                return self.current()
            except NotReady:
                if time.monotonic() >= deadline:
                    raise
                time.sleep(min(0.5,max(0,deadline-time.monotonic())))

    def state(self, session, suffix):
        return self.records / (session + "." + suffix)

    def event(self, session, stage, **details):
        entry = dict(at=time.time(), session=session, stage=stage, **details)
        with self.state(session, "jsonl").open("a", encoding="utf8") as f:
            print(json.dumps(entry), file=f)

    def lock_path(self,pid,started):
        # Reloading Lua cannot undo an action. Block unresolved work until
        # this game process ends, even when the client or Lua mod restarts.
        return self.state(f"{pid}-{int(started*1000000)}","pending")

    def diagnose(self):
        pid,started,session = self.current()
        pending = self.lock_path(pid,started)
        if pending.exists():
            raise RemoteError(f"CHANNEL_BLOCKED pid={pid} session={session}: {pending.read_text('ascii')}")
        return f"READY pid={pid} session={session} selftest={self.state(session,'checked').is_file()}"

    def send(self, action, selector="", *, deadline=None):
        if not re.fullmatch("[a-zA-Z]+",action) or any(c in selector for c in "\r\n\0"):
            raise ValueError("Invalid one-line scene request")
        # Bug 276: this mark belongs to the whole kind and goes into the save. A run whose saves are thrown away sets the variable.
        if (action == "kcscmd" and re.match(r"(?i)[ ]*setessential[ ].*[ ]1[ ]*$", selector) and not os.environ.get("KOMP_MARK_KIND")):
            raise ActionError("REFUSED: SetEssential marks the whole kind and stays in the save. Give the one target more health. No command sent.")
        pid,started,session = self.current()
        self.bound = pid,started,session
        self.records.mkdir(parents=True,exist_ok=True)
        pending = self.lock_path(pid,started)
        try:
            stream = pending.open("x", encoding="ascii")
        except FileExistsError:
            raise RemoteError(f"CHANNEL_BLOCKED: unresolved request in {pending}. No command sent.") from None
        with stream:
            stream.write(f"pid={pid} action={action} started={time.time()} See {session}.jsonl")
        checked = self.state(session,"checked")
        try:
            if action == "selftest" or not checked.is_file():
                answer = self.exchange(session,"selftest","",deadline)
                if answer != "OK selftest "+session:
                    raise RemoteError("SELFTEST_FAILED: unexpected confirmation")
                checked.write_text(answer,encoding="ascii")
                if action == "selftest":
                    pending.unlink()
                    return answer
            if window(self.exe) != (pid,started):
                raise RemoteError("SESSION_CHANGED: aborted before dispatch")
            result = self.exchange(session,action,selector,deadline)
        except ActionError:
            # A matching explicit rejection proves completion of this request.
            pending.unlink()
            raise
        # Any other failure, including process death of the client, keeps the
        # exclusive file. A later client cannot blindly queue quit or retry.
        pending.unlink()
        return result

    def exchange(self, session, action, selector, deadline):
        uid = uuid.uuid4().hex
        outgoing = self.scripts / (uid+".sending")
        inbox = self.scripts / ("request-"+session+".txt")
        reply = self.scripts / (uid+".reply")
        start = time.monotonic()
        stop = start + self.timeout if deadline is None else min(deadline,start+self.timeout)
        if stop <= start:
            raise ActionError("DEADLINE: no command sent")
        self.event(session,"dispatch",id=uid,action=action)
        # Round down. The receiver checks the deadline again on the game thread.
        expires = int(time.time()+stop-start)
        outgoing.write_bytes(f"{uid} {expires} {action} {selector}\n".encode("utf8"))
        try:
            if inbox.exists():
                raise RemoteError("BUSY: previous request is still in the inbox")
            os.rename(outgoing,inbox)
            denials = 0
            while True:
                # The local reader can wake after the deadline. Inspect the
                # same atomically published file once more, never redispatch.
                final = time.monotonic() >= stop
                try:
                    response = reply.read_text("utf8") if reply.is_file() else None
                except PermissionError:
                    denials += 1
                    response = None
                if response is not None:
                    if not response.startswith(uid+" "):
                        raise RemoteError("PROTOCOL: mismatched reply")
                    result = response[len(uid)+1:]
                    if not result.startswith(("OK ","ERROR ","REJECTED ")):
                        raise RemoteError("PROTOCOL: invalid reply")
                    reply.unlink()
                    self.event(session,"reply",id=uid,action=action,status=result.split(" ",1)[0],
                               denials=denials,late=final or time.monotonic() >= stop)
                    if result.startswith("REJECTED "):
                        raise ActionError(result)
                    if result.startswith("ERROR "):
                        raise RemoteError(f"{result}. Action started, outcome unknown. Session blocked.")
                    return result
                if final:
                    break
                time.sleep(min(0.08,max(0,stop-time.monotonic())))
            # If still unclaimed, withdraw it. An in-flight action may have
            # executed already. Its result is unknown even if the UI looks right.
            try:
                if inbox.read_bytes().startswith(uid.encode()+b" "):
                    inbox.unlink()
            except OSError:
                pass
            stage = "no receipt"
            try:
                with self.log.open("rb") as log:
                    for line in log:
                        if b"[KompScene] "+uid.encode()+b" " in line:
                            stage = line.decode("utf8","replace").strip().split(uid+" ")[-1]
            except OSError:
                stage = "log unavailable"
            self.event(session,"no_reply",id=uid,action=action,last=stage,denials=denials)
            raise RemoteError(f"NO_REPLY {uid} ({stage}). Outcome unknown. Session blocked.")
        finally:
            outgoing.unlink(missing_ok=True)


class ActionError(RemoteError):
    pass
