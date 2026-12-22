import sys, time
sys.path.insert(0, "testcases/tools")
from komp_live import Live
g = Live(".work/komp042/_work/runs/" + sys.argv[1]); g.say = lambda *a: None
g.key(0x1B); time.sleep(1); g.click(834 * 2.4, 518 * 2.4); time.sleep(1.2)
