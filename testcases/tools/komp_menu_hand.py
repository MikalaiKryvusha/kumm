"""The separate menu «Графика» by a real hand, case M18 of TC_komp_menu166.md: mouse, wheel, keys, a virtual gamepad. [TESTED: 24 December 2026 · testcases/reports/2026-12-24_komp046_menu_hand.md]

  komp_menu_hand.py <run folder> [case ...]    mouse arrows keys typed reset wheel focus_ escape, all of them without a name. The game stands in front, 3840 x 2160,
                                               nobody sits at the computer: the pointer and the keys are taken for about two minutes
  komp_menu_hand.py <run folder> pad           the gamepad alone, behind komp_hidden.py --join too: Windows gives a gamepad to every program

The package and the scripts of the branch are in (`komp_menu166.py in`), the hero stands outside by day and cannot be hurt. The points are read from the stills of run
m166a. In this window no key of the keyboard presses a button: E turns to the next tab, Enter and Space do nothing, run g2, so the button is a matter of the
mouse and of the A of a gamepad. The points: the button of the page, the row of the grass in the menu, its handle at 0.8, its arrows, its number, the row of the shadows above it.
"""
import ctypes as ct
import ctypes.wintypes as wt
import subprocess
import sys
import time

from komp_live import user
from komp_menu166 import FIND, Menu, V
from komp_pad import Pad

BUTTON, HANDLE, RIGHT_ARROW, LEFT_ARROW, NUMBER, NAME, SHADOWS, FREE = (1472, 672), (736, 1556), (946, 1556), (604, 1556), (1042, 1556), (290, 1556), (290, 1454), (2700, 1200)
RIGHT, LEFT, UP, DOWN, ESCAPE, ENTER, RESET = 0x27, 0x25, 0x26, 0x28, 0x1B, 0x0D, 0x52
WINDOW = "import tkinter as t; w=t.Tk(); w.title('KOMP focus'); w.geometry('200x80+20+20'); w.attributes('-topmost',1); w.after(6000,w.destroy); w.after(200,w.focus_force); w.mainloop()"
LIT = FIND + r""" local out={} for i,w in ipairs(rows) do local ok,light=pcall(function() return w.FocusBackground end)
 if ok and valid(light) and light:GetVisibility()~=1 and w:GetVisibility()~=1 then out[#out+1]=i end end return "lit "..table.concat(out," ").." scroll "..("%.0f"):format(list:GetScrollOffset()) """


class Key(ct.Structure):
    _fields_ = [("vk", wt.WORD), ("scan", wt.WORD), ("flags", wt.DWORD), ("time", wt.DWORD), ("extra", ct.c_size_t)]


class Input(ct.Structure):
    _fields_ = [("type", wt.DWORD), ("ki", Key), ("pad", ct.c_ubyte * 8)]


class Hand(Menu):
    def value(self):
        return float(self.state("(the number)").get("value"))

    def hold(self, down):
        user.mouse_event(2 if down else 4, 0, 0, 0, 0)

    def glide(self, a, b, seconds=.8):
        for i in range(1, 41):
            self.hover(a[0] + (b[0] - a[0]) * i / 40, a[1] + (b[1] - a[1]) * i / 40)
            time.sleep(seconds / 40)

    def page(self):
        """A pointer that rests on a row when the page opens chooses that row, and the game scrolls the list to it, run g1. So it stands beside the list."""
        self.hover(*FREE)
        time.sleep(.3)
        super().page()

    def ready_(self):
        """The menu, opened by a click on the button of the page, the grass at 0.8, the pointer beside the list."""
        self.page()
        self.click(*BUTTON)
        time.sleep(1.8)
        got = self.state("M18 the button by the mouse", open=True, lit="grass.DensityScale")
        self.hover(*FREE)
        return got.get("scale") == "0.74"

    def mouse(self):
        self.hover(*HANDLE)
        time.sleep(.4)
        self.hold(True)
        try:
            time.sleep(1.1)
            self.state("M18 the handle is held, its row is alone", open=True, alone=True)
            self.glide(HANDLE, (HANDLE[0] + 90, HANDLE[1]))
            time.sleep(1)
            got = self.state("M18 the handle is pulled", open=True, alone=True)
            self.note("M18 the number and the world follow the mouse", float(got["value"]) > 1 and abs(float(got["value"]) - float(got["engine"])) < .011, got["value"], got["engine"])
            self.still("hand_held", 1920)
            self.glide((HANDLE[0] + 90, HANDLE[1]), (HANDLE[0] + 60, HANDLE[1] + 420))
            time.sleep(.6)
            self.state("M18 the pointer has left the row, the button is down", open=True, alone=True)
        finally:
            self.hold(False)
        time.sleep(1.1)
        self.state("M18 let go beside the row", open=True, title="1.00", keys="1.00", bar="0")
        self.still("hand_back", 1920)

    def arrows(self):
        for name, spot in (("right", RIGHT_ARROW), ("left", LEFT_ARROW)):
            before = self.value()
            self.click(*spot)
            time.sleep(.4)
            got = self.state(f"M18 a click on the {name} arrow", open=True, alone=True)
            self.note("M18 one step", abs(abs(float(got["value"]) - before) - .05) < .011, before, got["value"])
            time.sleep(1.2)
            self.click(*spot)
            time.sleep(1.6)
            self.state("M18 2.2 s after a second click still alone", open=True, alone=True)
            time.sleep(1.8)
            self.state("M18 and back", open=True, title="1.00")

    def keys(self):
        self.hover(*NAME)
        time.sleep(.6)
        before = self.value()
        self.key(RIGHT)
        time.sleep(.8)
        got = self.state("M18 the arrow key", open=True, alone=True)
        self.note("M18 one step by the key", abs(float(got["value"]) - before - .05) < .011, before, got["value"])
        time.sleep(3.4)
        self.state("M18 and back", open=True, title="1.00")
        self.key(RIGHT, 1.2)
        time.sleep(1.2)
        self.state("M18 the key held down", open=True, alone=True)
        time.sleep(3)
        self.hover(*FREE)
        time.sleep(.4)
        self.key(UP)
        time.sleep(.6)
        print("M18 up:", self.lua(LIT))
        self.key(LEFT)
        time.sleep(1)
        self.still("hand_shadows", 1920)
        self.state("M18 a step of the shadows, that row alone stays", open=True, seen="1", grass="0.00", title="0.00")
        time.sleep(3.4)
        self.key(RIGHT)
        time.sleep(4.4)
        self.key(DOWN)
        time.sleep(.6)
        self.state("M18 down again", open=True, title="1.00", lit="grass.DensityScale")

    def letters(self, text):
        """Characters and not keys: the machine may stand on a Russian layout, where the key of the point is another letter."""
        for c in text:
            for up in (0, 2):
                e = Input(1, Key(0, ord(c), 4 | up, 0, 0))
                assert user.SendInput(1, ct.byref(e), ct.sizeof(e)) == 1
                time.sleep(.04)

    def typed(self):
        """Bug 295: with a point and with the comma the Russian game writes itself."""
        for text, wanted in (("1.4", "1.40"), ("0,6", "0.60")):
            self.click(*NUMBER)
            time.sleep(.4)
            self.letters(text)
            time.sleep(.3)
            self.key(ENTER)
            time.sleep(1.2)
            self.state(f"M18 typed {text}", open=True, alone=True, value=wanted, engine=wanted)
            time.sleep(3.2)
            self.key(RIGHT)
            time.sleep(1)
            self.state("M18 an arrow after it goes to the row", open=True, value=f"{float(wanted) + .05:.2f}")
            time.sleep(3.4)

    def reset(self):
        self.hover(*NAME)
        time.sleep(.5)
        self.key(RIGHT)
        time.sleep(4)
        self.key(RESET)
        time.sleep(1.2)
        self.state("M18 the key R", open=True, value="0.80", engine="0.80")
        time.sleep(3)

    def escape(self):
        self.hover(*NAME)
        time.sleep(.6)
        self.key(RIGHT)
        time.sleep(.7)
        self.key(ESCAPE)
        time.sleep(.8)
        self.state("M18 Escape while the row is alone, the menu is back", open=True, title="1.00")
        self.key(RESET)
        time.sleep(4.2)
        self.key(ESCAPE)
        time.sleep(1.6)
        self.state("M18 Escape leads to the page", page=True)
        self.still("hand_page", 1920)
        self.key(ESCAPE)
        time.sleep(2.5)
        asked = self.lua(FIND + ' return tostring(valid(menu.CurrentSettingsValidationPopup)) ')
        self.note("M18 the next Escape: the page asks about the changes, as always", "true" in asked, asked)
        self.still("hand_asks", 1920)

    def wheel(self):
        self.hover(*NAME)
        time.sleep(.3)
        a = self.lua(LIT)
        for _ in range(6):
            user.mouse_event(0x800, 0, 0, -120 & 0xFFFFFFFF, 0)
            time.sleep(.08)
        time.sleep(.6)
        b = self.lua(LIT)
        self.note("M18 the wheel moves the list", a.split("scroll ")[1] != b.split("scroll ")[1], a, b)
        self.still("hand_wheel", 1920)
        for _ in range(12):
            user.mouse_event(0x800, 0, 0, 120, 0)
            time.sleep(.05)

    def focus_(self):
        """Another window comes to the front while the button is down."""
        self.hover(*HANDLE)
        time.sleep(.4)
        self.hold(True)
        other = None
        try:
            time.sleep(1)
            other = subprocess.Popen([sys.executable, "-c", WINDOW])
            time.sleep(2.5)
            self.note("M18 another window is in front", not self.focused())
            self.state("M18 the menu is back when the game has lost the focus", open=True, title="1.00")
        finally:
            self.hold(False)
            if other:
                other.wait(20)
        self.focus()
        time.sleep(1.2)
        self.state("M18 in front again", open=True, title="1.00")

    def pad(self):
        self.page()
        before = self.snap("")
        with Pad() as pad:
            time.sleep(1)
            pad.tap("DOWN")
            pad.tap("UP", 2)
            print("M18 pad on the page:", self.lua(LIT))
            self.still("pad_page", 1920)
            pad.tap("A")
            time.sleep(2.2)
            got = self.state("M18 the button by A of the gamepad", open=True)
            self.still("pad_menu", 1920)
            if got.get("scale") == "0.74":
                was = float(got["value"])
                pad.tap("RIGHT")
                time.sleep(.8)
                got = self.state("M18 a step by the gamepad", open=True, alone=True)
                self.note("M18 one step by the gamepad", abs(float(got["value"]) - was - .05) < .011, was, got["value"])
                self.still("pad_step", 1920)
                time.sleep(3.4)
                self.state("M18 and back", open=True, title="1.00")
                pad.tap("LEFT")
                time.sleep(4.2)
                for name in ("LB", "RB"):
                    pad.tap(name)
                    time.sleep(.8)
                    self.state(f"M18 {name} changes nothing", open=True, title="1.00")
                pad.tap("B")
                time.sleep(1.8)
                self.state("M18 B leads to the page", page=True)
        time.sleep(1.5)
        self.snap("M18 the page is the one of before", before)
        self.note("M18 the world", *self.leave())


def main(folder, *cases):
    h = Hand(folder)
    if cases == ("pad",):
        h.pad()
        print("hand failed:", h.bad)
        return
    h.focus()
    try:
        assert h.ready_(), "the button did not open the menu"
        for case in cases or ("mouse", "arrows", "keys", "typed", "reset", "wheel", "focus_", "escape"):
            print("==", case, flush=True)
            getattr(h, case)()
    finally:
        h.hold(False)
        if "no page" not in h.lua(V.STATE):
            h.lua(V.VALUE, "0.8")
            time.sleep(4)
        h.note("the window is closed and the world runs", *h.leave())
    print("hand failed:", h.bad)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
