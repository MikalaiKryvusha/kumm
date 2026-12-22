import sys, time
sys.path.insert(0, "testcases/tools")
from komp_live import scene
for line in sys.argv[1:]:
    print(line, "->", scene.send("kcscmd", line)); time.sleep(.4)
