"""Report guarded elapsed time separately from the concurrent work windows."""
from pathlib import Path
import argparse
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from replay import Archive, HERE, NS, EPOCH, decode, need, digest


def measure(pair, spans, markers, *, require_overlap=True):
    need(pair["planned"] == 2 and pair["aborted"] is False
         and set(pair["expected"]) == set(pair["actual"]) == set(spans) == {"A","B"},
         "two complete workers required")
    times = {}
    seen = set()
    for role, expected in pair["expected"].items():
        span, actual = spans[role], pair["actual"][role]
        need(span["process"] == expected == actual["process"] and expected["stand"] == role and
             expected["pid"] == actual["pid"] and expected["filetime"] == actual["created_filetime"]
             and actual["run"] == pair["run"] and actual["code"] == 0 and actual["signaled"] is True,
             "wrong process or exit")
        seen.update((expected["pid"], expected["boot"], expected["desktop"].casefold()))
        birth, death = [(actual[k]-EPOCH)*100 for k in ("created_filetime","exit_filetime")]
        start, end = span["start_ns"], span["end_ns"]
        need(markers["begin"] <= markers[role] <= birth < start < end <= death <=
             actual["observed_ns"] <= markers["pair"] <= markers["verified"], "invalid phase chronology")
        times[role] = end-start
    need(len(seen)==6 and markers["guard"] <= markers["begin"] < markers["A"] < markers["B"]
         and markers["verified"] <= markers["restored"] <= markers["retired"],"crossed workers or clock")
    starts = [s["start_ns"] for s in spans.values()]
    ends = [s["end_ns"] for s in spans.values()]
    overlap = min(ends)-max(starts)
    need(overlap>0 or not require_overlap,"jobs did not overlap")
    elapsed = dict(guard_to_restore=markers["restored"]-markers["guard"],
                   first_play_to_restore=markers["restored"]-markers["A"],
                   protected_before_jobs=min(starts)-markers["guard"],
                   jobs_only=max(ends)-min(starts),overlap=max(0,overlap),
                   between_jobs=max(0,-overlap),
                   after_jobs_to_restore=markers["restored"]-max(ends),
                   guard_to_retirement=markers["retired"]-markers["guard"],**times)
    return {k:round(v/NS,6) for k,v in elapsed.items()}


def report(a, name):
    desk, control = "coord33/runs/"+name, "coord33/control/"+name
    if name==replay.OLD:
        stage = "coord39"
        b = decode((HERE/"d19.json").read_bytes())
        _,personal = replay.profile(a,b)
        results = replay.paired(a,b,personal,replay.sources(a))
        spans = {w["process"]["stand"]:w for w in results["windows"] if w["mode"]=="parallel"}
    else:
        import launch20
        b = launch20.profile47.inputs(name,"pair")
        stage = "coord47/dual_"+name
        expected = a.obj(stage+"/expected.json")
        need(expected["binding"]["receipt"]==b["receipt"],
             "wrong closed receipt")
        launch20.closed(a,name,a.work/stage,expected)
        spans = {}
        for role, end in a.obj(stage+"/"+name+"/result.json").items():
            boot = end["process"]["boot"]
            first = a.obj(f"komp_remote/{role}/{boot}/worker.jobs_started.json")
            need(first["event"]=="jobs_started" and first["process"]==end["process"] and
                 first["run"]==name and first["stand"]==role and end["event"]=="jobs", "foreign job")
            spans[role] = dict(start_ns=first["unix_ns"],end_ns=end["unix_ns"],process=end["process"])
    side = stage+"/"+name
    log = a.raw(side+"/guard.log")
    need(log.count(b"guard39 restored")==1 and log.rstrip().endswith(b"ORIGINAL_INI"),
         "no final guard line")
    if name==replay.OLD:
        need(digest(log)=="01cc285a4e72fd9bc283791d8356ea3548fab95aa59363fbb048c9ee1d6a24fd",
             "changed log")
    # Only use the original NTFS timestamps. Never infer them from the copied payload mtime.
    def stamp(key, birth=False):
        a.raw(key)
        st = (a.work/key).stat()
        return st.st_birthtime_ns if birth else st.st_mtime_ns
    stamps = dict(guard=stamp(side+"/guard.log",True),begin=a.obj(control+"/before.json")["at"],
                  pair=a.obj(control+"/admitted.json")["pair_ns"],
                  verified=stamp(desk+"/verified.txt"),restored=stamp(side+"/guard.log"),
                  retired=stamp(side+"/patch.removed"))
    for role in "AB":
        stamps[role] = stamp(desk+"/"+role+"/play.intent")
    return measure(a.obj(desk+"/pair.json"),spans,stamps,require_overlap=name==replay.OLD)


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("run",nargs="?",default=replay.OLD)
    args = cli.parse_args()
    try:
        values = report(Archive(Path(".work")),args.run)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit("HOLD "+str(exc))
    print(args.run,"seconds")
    for key,value in values.items():
        print(f"{key:26} {value:11.6f}")
