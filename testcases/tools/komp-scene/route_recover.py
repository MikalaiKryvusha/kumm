"""route_recover.py RUN "WHAT HAPPENED"   put the installation back after a protected run that did not end by its own exit.

The cleanup of the host asks for a review when the game has not closed with code 0. This is that review: the same checks and the same
steps as its cleanup, only the clean marker is not asked for, and it is never written. The words go into recovered.txt beside the logs.
Before it: the game is closed by the id of this very run, the guard has ended by itself and says «restored PID 64». The lease stays.
Afterwards verify settings, all installed files and both receipts as start19.ps1 does, then release the lease.
[TESTED: 2026-12-30 · d20ru61a, a menu request refused behind an opened map · testcases/reports/2026-12-30_coord061.md]
"""
import os
from pathlib import Path
import runpy
import sys
import time

WORK = Path(os.environ.get("KUMM_ROOT") or Path.cwd()).resolve()/".work"


def main(name, words):
    if len(words.split()) < 5:
        raise SystemExit("say what happened, in a sentence")
    os.chdir(WORK.parent)  # the host reads its own files by paths of the main folder
    script = WORK/"coord47/routes47/candidates"/name/"manual19.py"
    made = runpy.run_path(str(script), run_name="recover")
    m = made["m"]
    m.__dict__.update({k: made[k] for k in ("menu_module", "seed", "pins", "choose") if k in made}, __file__=str(script), __name__="recover")
    exec(compile(made["guarded_source"](), "host", "exec"), m.__dict__)
    side, run = m.HERE/name, m.HERE/"runs"/name
    saved = m.r.documents()/"My Games/Oblivion Remastered/Saved"
    m.__dict__.update(name=name, run=run, ctl=m.HERE/"control"/name, side=side, saved=saved)
    os.environ.update(OBLIVION_GAME_DIR=str(m.GAME), KOMP_CALM="1", KOMP_LOCK_WHO="kumm-pack15", KOMP_TRIAL_SHA=m.CAT, KOMP_RECIPE=m.CAT[:12])
    m.current()
    m.r.idle(None)
    m.check(not m.LOCK.exists(), "guard still active")
    m.originals()
    m.check(not (side/"complete").exists(), "this run ended by itself, use its cleanup")
    end = m.i.marker(run/"exit.txt")
    # A game that ended before its world has no identity of a channel, d47ruloads69e. originals() has compared the saves with their digests already.
    whole = not (run/"channel-identity.json").exists() or m.i.restored(run, saved) == 64
    m.check(whole and m.i.marker(run/"verified.txt") == "verified 64", "saves are not back")
    if m.COPY.exists():
        m.check(m.sha(m.COPY) == m.sha(m.LAUNCH), "changed launcher")
        m.COPY.unlink()
    if m.sha(m.MAIN) == m.NEW:
        m.swap(side/"old.lua", m.NEW, m.OLD)
    m.check(m.sha(m.MAIN) == m.OLD and m.sha(m.ACT) == m.ACTION, "receiver")
    print("preference differences", [row[0] for row in m.prefs.differ(side/"prefs")])
    m.check(m.prefs.back(side/"prefs") == 0, "preferences")
    m.current()
    with (side/"recovered.txt").open("x", encoding="utf8") as out:
        out.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {end} · {words}\n")
    print("recovered", name, end)


if __name__ == "__main__":
    main(sys.argv[1], " ".join(sys.argv[2:]))
