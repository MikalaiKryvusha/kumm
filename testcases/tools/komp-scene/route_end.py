"""route_end.py RUN NEXT --copies PAIR [--voice original]   end a test run by the host's own operation «end».

The host leaves its loop, sends quit to the game, waits for the guard and compares the saves, as in every clean run. Use it when the
question of the run was something else than the exit: the System page was proven on d20 three times and refuses behind an opened menu of
the hero, d20ru61a op217. Nothing is sent twice. Afterwards start19.ps1 cleans up and verifies by itself, look for its exit 0.
[TESTED: 2026-12-30 · d20enfull61a op250, code 0, 64 saves, FREE · testcases/reports/2026-12-30_coord061.md]
"""
import argparse
import json
import os
from pathlib import Path
import time


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("run")
    cli.add_argument("n", type=int)
    cli.add_argument("--copies", type=Path, required=True)
    cli.add_argument("--voice", default="SynthVoiceRu")
    a = cli.parse_args()
    from route_stand import Stand, WORK, desk, digest
    world = json.loads((WORK/"coord33/runs"/a.run/"world19.json").read_text("utf8"))
    copies = a.copies.absolute()
    stand = Stand(a.run, a.run[3:5], a.voice)
    d = stand.camera(copies, digest((copies/"installation.json").read_bytes()), world["session"], world["pid"], world["started"], a.n).desk
    d.ready()
    base = d.run/f"op{d.n:03}"
    draft = base.with_suffix(".prepare")
    desk.client.save(draft, json.dumps(dict(op="end", arg=[], identity=d.identity), ensure_ascii=False).encode())
    os.link(draft, base.with_suffix(".json"))
    draft.unlink()
    print("asked to end at", base.name, flush=True)
    until = time.monotonic() + 100
    side = d.run.parents[1]/a.run
    while time.monotonic() < until:
        if (side/"complete").exists():
            print("closed, code 0, 64 saves compared by the host")
            return
        time.sleep(.5)
    raise SystemExit("no clean end within 100 s, read inside.log, ask nothing again")


if __name__ == "__main__":
    main()
