import sys, time
sys.path.insert(0, "testcases/tools")
exec(compile(open("testcases/tools/komp-options/gcases.py", encoding="utf-8").read().rsplit("globals()", 1)[0].replace("sys.argv[1]", "'o3'"), "g", "exec"))
from komp_live import user
def move(x, y): user.mouse_event(0x8001, round(x * 2.4 * 65535 / 3840), round(y * 2.4 * 65535 / 2160), 0, 0)
def val(): return round(float(g.lua(READ, "grass.DensityScale")[3:].split("=")[1]), 3)
enter("tmp_page"); go("grass"); time.sleep(.4)
seen = [val()]
move(526, 486); time.sleep(.3); user.mouse_event(2, 0, 0, 0, 0); time.sleep(.1)
for x in range(526, 616, 6):
    move(x, 486); time.sleep(.12); seen.append(val())
user.mouse_event(4, 0, 0, 0, 0); time.sleep(.5)
print("drag", seen, "released", val()); shown("grass"); g.still("G2_drag")
