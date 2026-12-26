"""One start after the other, plan 187 of OblivionRemastered: komp_queue050.py <lock name> <log> <stand>:<start> [<stand>:<start> ...]

  komp_queue050.py kumm-coord .work/common047/queue1.log common:keykept common:keyold travel:first travel:kept look:wells

Stands: common, travel and look, that is komp_common047.py, komp_travel047.py, komp_look047.py. A red case does not stop the queue, the next start is a game of its own. A start that has not
come to its end, code 2 and more, or a game that is still open does: what runs behind it is worth nothing, EXP-0843. The caller holds the machine lock.
Every line of the starts goes into the log at once. Film quality is reported separately from gameplay exit codes.
"""
from pathlib import Path
import os
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
STANDS = {"common": ("komp_common047.py", "{start}", "{who}"), "travel": ("komp_travel047.py", "{start}", "{who}"), "look": ("komp_look047.py", "go", "{who}", "{start}")}


def main(who, log, *starts):
    sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
    import komp_session as session
    wanted = [x.split(":", 1) for x in starts]
    strange = [x for x in wanted if len(x) != 2 or x[0] not in STANDS]
    if strange or not wanted:
        raise SystemExit(__doc__)
    env = {**os.environ, "TEMP": str(KUMM / ".work/tmp"), "TMP": str(KUMM / ".work/tmp"), "PYTHONIOENCODING": "utf8"}
    red, failed_captures = [], []
    with open(log, "a", encoding="utf8", buffering=1) as out:
        def say(*words):
            print(time.strftime("%H:%M:%S"), *words, file=out)
            print(time.strftime("%H:%M:%S"), *words, flush=True)
        for number, (stand, start) in enumerate(wanted, 1):
            if session.running():
                say("QUEUE STOPPED: a game is open before", start)
                return 2
            say(f"QUEUE begins {stand}:{start}, {number} of {len(wanted)}")
            name, *words = STANDS[stand]
            run = subprocess.Popen([sys.executable, "-B", "-X", "utf8", str(HERE / name), *(w.format(start=start, who=who) for w in words)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env,
                                   text=True, encoding="utf8", errors="replace")
            for line in run.stdout:
                out.write(line)
                if re.match(r"^(?:\d{2}:\d{2}:\d{2} )?FAIL FILM(?: |$)", line):
                    failed_captures.append(f"{stand}:{start} {line.partition('FAIL FILM')[2].strip()}".rstrip())
            code = run.wait()
            say(f"QUEUE ends {stand}:{start}, code {code}")
            if code == 1:
                red.append(start)
            elif code:
                say("QUEUE STOPPED: that start has not come to its end")
                return 2
        gameplay = f"red: {', '.join(red)}" if red else "gameplay passed"
        if failed_captures:
            say("QUEUE DONE", gameplay, "· capture failed:", " | ".join(failed_captures))
        else:
            say("QUEUE DONE", gameplay if red else "all green")
    return 1 if red else 0


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
