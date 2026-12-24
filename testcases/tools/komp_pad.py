"""A virtual Xbox 360 gamepad for the game, over the driver ViGEmBus that this machine has. Nikolai asked for it on 22 December 2026, plan 166. [TESTED: 24 December 2026 · testcases/reports/2026-12-24_komp046_menu_hand.md]

  with Pad() as pad: pad.tap("A"); pad.tap("RIGHT", 3); pad.hold("B", .5)

The pad exists between enter and leave, Windows gives it to every program. XInput needs about two seconds to see it. The client library is ViGEmClient.dll of
vgamepad 0.2.0 from PyPI, sha256 of the archive 6ac247e6441e194a0277b46f6f9abc02d7995de5ed8dc495b67eddd214364a88, only this file is taken, .work/vigem.
"""
import ctypes as ct
from pathlib import Path
import time

DLL = Path(__file__).resolve().parents[2] / ".work/vigem/ViGEmClient.dll"
BUTTONS = dict(UP=1, DOWN=2, LEFT=4, RIGHT=8, START=0x10, BACK=0x20, LB=0x100, RB=0x200, A=0x1000, B=0x2000, X=0x4000, Y=0x8000)
FINE = 0x20000000


class Report(ct.Structure):
    _fields_ = [("buttons", ct.c_ushort), ("lt", ct.c_ubyte), ("rt", ct.c_ubyte), ("lx", ct.c_short), ("ly", ct.c_short), ("rx", ct.c_short), ("ry", ct.c_short)]


class Pad:
    def __enter__(self):
        v = self.v = ct.CDLL(str(DLL))
        v.vigem_alloc.restype = v.vigem_target_x360_alloc.restype = ct.c_void_p
        for name, types in (("connect", [ct.c_void_p]), ("disconnect", [ct.c_void_p]), ("free", [ct.c_void_p]), ("target_add", [ct.c_void_p] * 2), ("target_remove", [ct.c_void_p] * 2),
                            ("target_free", [ct.c_void_p]), ("target_x360_update", [ct.c_void_p, ct.c_void_p, Report])):
            f = getattr(v, "vigem_" + name)
            f.argtypes, f.restype = types, ct.c_uint32 if name not in ("free", "target_free", "disconnect") else None
        self.client, self.pad = v.vigem_alloc(), v.vigem_target_x360_alloc()
        assert v.vigem_connect(self.client) == FINE, "the driver ViGEmBus does not answer"
        assert v.vigem_target_add(self.client, self.pad) == FINE, "no gamepad"
        time.sleep(2)
        return self

    def __exit__(self, *_):
        self.send()
        self.v.vigem_target_remove(self.client, self.pad)
        self.v.vigem_target_free(self.pad)
        self.v.vigem_disconnect(self.client)
        self.v.vigem_free(self.client)

    def send(self, buttons=0, **axes):
        assert self.v.vigem_target_x360_update(self.client, self.pad, Report(buttons=buttons, **axes)) == FINE

    def hold(self, name, seconds):
        self.send(BUTTONS[name])
        time.sleep(seconds)
        self.send()

    def tap(self, name, times=1, pause=.25):
        for _ in range(times):
            self.hold(name, .08)
            time.sleep(pause)


if __name__ == "__main__":
    xinput = ct.WinDLL("xinput1_4")

    class State(ct.Structure):
        _fields_ = [("packet", ct.c_uint32), ("report", Report)]

    def seen():
        found = {}
        for i in range(4):
            s = State()
            if xinput.XInputGetState(i, ct.byref(s)) == 0:
                found[i] = s.report.buttons
        return found
    before = seen()
    with Pad() as pad:
        there = seen()
        pad.send(BUTTONS["A"])
        time.sleep(.1)
        pressed = seen()
        pad.send()
    time.sleep(1)
    after = seen()
    new = set(there) - set(before)
    print("before", before, "with the pad", there, "A pressed", pressed, "after", after)
    print("PASS" if len(new) == 1 and pressed[new.pop()] == BUTTONS["A"] and after.keys() == before.keys() else "FAIL", "Windows sees the pad and its button")
