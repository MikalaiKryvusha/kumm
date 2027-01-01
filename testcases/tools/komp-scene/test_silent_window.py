"""A game that is busy loading is no dead game: channel_guard.window waits for a silent window and gives up after its patience.

The stand is a small window of Python itself that stops answering for some seconds, window() gets this interpreter as its game.
Broken version: PATIENCE 0, the guard of before 1 January 2027, calls the busy window unresponsive at once, runs d35rupace57b and d35rushots57c.
"""
from pathlib import Path
import runpy
import subprocess
import sys
import time
import unittest

GUARD = runpy.run_path(str(Path(__file__).with_name("channel_guard.py")))
BUSY = "import sys,time,tkinter as t;w=t.Tk();w.title('busy');w.update();print('up',flush=True);time.sleep(float(sys.argv[1]));print('back',flush=True);w.mainloop()"


class SilentWindow(unittest.TestCase):
    def setUp(self):
        self.game = None

    def tearDown(self):
        if self.game:
            self.game.kill()
            self.game.wait()
            self.game.stdout.close()

    def busy(self, seconds):
        self.game = subprocess.Popen([sys.executable, "-c", BUSY, str(seconds)], stdout=subprocess.PIPE, text=True)
        self.assertEqual(self.game.stdout.readline().strip(), "up")

    def test_a_load_of_four_seconds_is_waited_for(self):
        self.busy(4)
        began = time.monotonic()
        pid, _ = GUARD["window"](sys.executable, 15)
        self.assertEqual(pid, self.game.pid)
        self.assertGreater(time.monotonic() - began, 2)

    def test_without_patience_it_is_called_dead(self):
        self.busy(6)
        with self.assertRaises(GUARD["NotReady"]) as said:
            GUARD["window"](sys.executable, 0)
        self.assertIn("WINDOW_UNRESPONSIVE", str(said.exception))

    def test_a_window_that_never_answers_ends_the_wait(self):
        self.busy(60)
        began = time.monotonic()
        with self.assertRaises(GUARD["NotReady"]):
            GUARD["window"](sys.executable, 3)
        self.assertLess(time.monotonic() - began, 8)


if __name__ == "__main__":
    unittest.main()
