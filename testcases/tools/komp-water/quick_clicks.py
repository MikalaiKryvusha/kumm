"""W5: seven clicks with short pauses, the last ones while the switch is still at work. Ends on «on»."""
import sys, time
sys.path[:0] = ["testcases/tools", "testcases/tools/komp-water"]
import menu
g = menu.Menu(menu.RUNS / sys.argv[1]); g.focus()
g.find(menu.KEY, True); time.sleep(.5); g.hover(1300, menu.MIDDLE); time.sleep(.3)
for i, pause in enumerate((1.8, 1.8, .7, .5, .3, .2, 0)):
    side = "right" if i % 2 == 0 else "left"
    g.hover(menu.ARROW[side], menu.MIDDLE); time.sleep(.12)
    menu.user.mouse_event(2, 0, 0, 0, 0); time.sleep(.05); menu.user.mouse_event(4, 0, 0, 0, 0)
    g.say("click", side); time.sleep(pause)
time.sleep(5)
g.say(g.find(menu.KEY)); g.vars("w5_on")
