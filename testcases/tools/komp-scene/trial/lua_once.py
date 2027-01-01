"""lua_once.py RUN N FILE.lua [ARG]   one read by the open client of a protected run, as play.py asks its own. Prints the answer and the next free operation."""
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path("D:/work/ai_sandbox/KUMM")
os.environ["KUMM_ROOT"] = str(ROOT)
sys.path[:0] = [str(ROOT/"testcases/tools/komp-scene"), str(ROOT/"testcases/tools")]
from play import quick
from route_stand import Stand, WORK, digest

run, n, script = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
world = json.loads((WORK/"coord33/runs"/run/"world19.json").read_text("utf8"))
copies = WORK/os.environ.get("SEAT", "coord063")/("pair_" + run)
stand = Stand(run, run[3:5], os.environ.get("TRIAL_VOICE", "SynthVoiceRu"))
cam = quick(stand.camera(copies, digest((copies/"installation.json").read_bytes()), world["session"], world["pid"], world["started"], n))
# An answer with ERROR closes the client of a run for good, d33rupacing56a and d35rupace57a were lost that way. So a fault of the script comes back
# as the text FAULT and the run lives on. An answer without a word blocked the queue of d35rukit57d at op118, it is EMPTY now. [TESTED: 2027-01-01 · FAULT came back five times in d35enkit57g · testcases/reports/2027-01-01_coord57.md]
body = ("local fine, said = pcall(function()\n" + script.read_text("utf8") + "\nend)\nsaid = tostring(said)\n"
        "if said == \"\" then said = \"EMPTY\" end\nreturn fine and said or \"FAULT \" .. said")
print(time.strftime("%H:%M:%S"), cam.lua(body, sys.argv[4] if len(sys.argv) > 4 else ""))
print("next", cam.desk.n)
