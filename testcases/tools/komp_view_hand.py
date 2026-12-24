"""The transparent settings of graphics by a real hand: mouse, wheel and keys on the screen, cases V1 to V7, V9, V14 to V16 of TC_komp_transparent166.md. [NOT-TESTED]

  komp_view_hand.py <run folder> [case ...]    v1 v3 v5 v6 v7 v9 v15 v16, all of them without a name

The game stands in front, 3840 x 2160, the module of the branch is in it (`komp_view166.py put`), the hero stands outside by day and cannot be hurt. Nobody sits at
the computer: the pointer and the keys are taken for about a minute. A gamepad is not tried here.
The points were read from the still v0_rest of run r10c: the row of the grass after ScrollWidgetIntoView, its handle at 0.8, its right arrow, the row of the
shadows above it. The first case checks them by the number that changes under the pointer.
"""
import subprocess
import sys
import time

from komp_live import user
from komp_view166 import LIGHT, OPEN, PAGE, QUIT, STATE, VALUE, WORLD, View

HANDLE, ARROW, SHADOWS, BELOW = (1264, 1166), (1612, 1166), (1480, 1026), (1264, 1700)
RIGHT, LEFT, ESCAPE, APPLY, RESET = 0x27, 0x25, 0x1B, 0x46, 0x52
WINDOW = "import tkinter as t; w=t.Tk(); w.title('KOMP focus'); w.geometry('200x80+20+20'); w.attributes('-topmost',1); w.after(6000,w.destroy); w.after(200,w.focus_force); w.mainloop()"


class Hand(View):
    def value(self):
        return float(self.lua(STATE).split(" value=")[1].split()[0])

    def note(self, case, ok, *facts):
        self.bad += not ok
        print("PASS" if ok else "FAIL", case, *facts, flush=True)

    def press(self):
        user.mouse_event(2, 0, 0, 0, 0)

    def release(self):
        user.mouse_event(4, 0, 0, 0, 0)

    def glide(self, a, b, seconds=.8):
        for i in range(1, 41):
            self.hover(a[0] + (b[0] - a[0]) * i / 40, a[1] + (b[1] - a[1]) * i / 40)
            time.sleep(seconds / 40)

    def page(self):
        """The page of graphics, the row of the grass at its place and at 0.8, the pointer beside the list."""
        if "no page" in self.lua(STATE):
            self.lua(OPEN)
            time.sleep(2.5)
            self.lua(PAGE, "3")
            time.sleep(1.5)
        self.hover(2700, 1500)
        self.lua(LIGHT)
        self.lua(VALUE, "0.8")
        time.sleep(4)
        self.look("at rest before a case", "h0", rest=True)

    def v1(self):
        self.hover(*HANDLE)
        time.sleep(.4)
        self.press()
        try:
            time.sleep(.9)
            self.look("V1 the button is down on the handle", "h1", away=True)
            self.glide(HANDLE, (HANDLE[0] + 160, HANDLE[1]))
            time.sleep(1)
            now = self.value()
            self.note("V1 the number follows the mouse", now > .9, now)
            self.still("hand_v1_held", 1920)
        finally:
            self.release()
        time.sleep(.9)
        self.look("V2 let go", "h2", rest=True)
        self.still("hand_v2_back", 1920)

    def v3(self):
        before = self.value()
        self.click(*ARROW)                          # comes back 0.6 s after the click
        self.look("V3 one click on the right arrow", "h3", away=True)
        self.note("V3 one step", self.value() != before, before, self.value())
        time.sleep(3.2)
        self.look("V3 and back after three seconds", "h3b", rest=True)
        self.click(*ARROW)
        time.sleep(1.4)
        self.click(*ARROW)
        time.sleep(1.6)
        self.look("V4 2.2 s after the second click", "h4", away=True)
        time.sleep(1.6)
        self.look("V4 and back", "h4b", rest=True)

    def v5(self):
        """The arrows of the keyboard on the row under the pointer."""
        self.hover(700, HANDLE[1])
        time.sleep(.6)
        before = self.value()
        self.key(RIGHT)
        time.sleep(.4)
        self.look("V5 one step by the key", "h5", away=True)
        self.note("V5 the number", self.value() > before, before, self.value())
        time.sleep(3.2)
        self.look("V5 and back", "h5b", rest=True)

    def v6(self):
        self.hover(700, HANDLE[1])
        time.sleep(.6)
        self.key(RIGHT)
        time.sleep(.3)
        self.key(ESCAPE)
        time.sleep(.5)
        self.look("V6 Escape while the menu is hidden: whole, and the page is still there", "h6", rest=True)

    def v7(self):
        """Another window comes to the front while the button is down."""
        self.hover(*HANDLE)
        time.sleep(.4)
        self.press()
        other = None
        try:
            time.sleep(.9)
            self.look("V7 held", "h7", away=True)
            other = subprocess.Popen([sys.executable, "-c", WINDOW])
            time.sleep(2.5)
            self.note("V7 another window is in front", not self.focused())
            self.look("V7 the menu is back when the game has lost the focus", "h7b", rest=True)
        finally:
            self.release()
            if other:
                other.wait(20)
        self.focus()
        time.sleep(1)
        self.look("V7 in front again", "h7c", rest=True)

    def v9(self):
        """A row with fixed choices. The numbers speak of the row of the grass, so here it is the one that is gone and one other stays."""
        self.hover(*SHADOWS)
        time.sleep(.6)
        self.key(LEFT)
        time.sleep(.5)
        said = self.lua(STATE)
        got = dict(x.split("=", 1) for x in said.split() if "=" in x)
        self.note("V9 a step of the quality of shadows, that row alone stays", got["seen"] == "1" and got["header"] == "0.00" and got["row"] == "0.00", said[3:150])
        self.still("hand_v9", 1920)
        time.sleep(3.6)
        self.look("V9 and back", "h9", rest=True)
        self.key(RIGHT)
        time.sleep(4)

    def v15(self):
        self.hover(700, HANDLE[1])
        time.sleep(.6)
        self.key(RIGHT)
        time.sleep(.2)
        stepped = self.value()
        self.key(APPLY)
        time.sleep(.6)
        self.look("V15 F while the menu is hidden: whole", "h15", rest=True)
        self.note("V14 the number that was applied stays", abs(self.value() - stepped) < .011, stepped, self.value())
        self.key(RIGHT)
        time.sleep(.2)
        self.key(RESET)
        time.sleep(.8)
        self.look("V15 R while the menu is hidden: whole", "h15b", rest=True)
        print("NUMBER after R", self.value(), flush=True)

    def v16(self):
        self.hover(*HANDLE)
        time.sleep(.4)
        self.press()
        try:
            time.sleep(.9)
            for _ in range(5):
                user.mouse_event(0x800, 0, 0, -120 & 0xFFFFFFFF, 0)
                time.sleep(.1)
            time.sleep(.6)
            self.look("V16 the wheel over the hidden list", "h16", away=True)
            self.glide(HANDLE, BELOW)
            time.sleep(.6)
            self.look("V16 the pointer has left the row, the button is down", "h16b", away=True)
            self.still("hand_v16", 1920)
        finally:
            self.release()
        time.sleep(1)
        self.look("V16 let go outside of the row", "h16c", rest=True)


def main(folder, *cases):
    h = Hand(folder)
    h.focus()
    try:
        for case in cases or ("v1", "v3", "v5", "v6", "v7", "v9", "v15", "v16"):
            h.page()
            getattr(h, case)()
    finally:
        h.lua(LIGHT)
        h.lua(VALUE, "0.8")
        time.sleep(4)
        h.lua(QUIT)
        time.sleep(2)
        text = h.lua(WORLD)
        h.note("the page is closed and the world runs", "frozen=false camera=hero water=1" in text, text)
    print("hand failed:", h.bad)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
