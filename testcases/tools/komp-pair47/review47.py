"""One read-only report for closed paired sessions. No access to live profiles."""
from pathlib import Path
import argparse
from contextlib import redirect_stdout
import io
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
import timing47
import watch47
from replay import NS,EPOCH,OLD,Archive,need,decode,digest


def exchanges(raw,boot):
    need(raw.endswith(b"\n"),"torn challenge log")
    events = [decode(s) for s in raw.splitlines()]
    need(events and len(events)%2==0,"missing ACK")
    pairs = {}
    last = 0
    for sent,answer in zip(events[::2],events[1::2]):
        uid = sent["id"]
        need(re.fullmatch(boot+"[0-9a-f]{16}",uid) and uid not in pairs and answer["id"]==uid
             and sent["session"]==boot==answer["session"] and sent["action"]==answer["action"]
             and sent["stage"]=="dispatch" and answer["stage"]=="reply" and
             answer["status"]=="OK" and answer["late"] is False and answer["denials"]==0 and
             last<=sent["at"]<=answer["at"],"unconfirmed or crossed exchange")
        pairs[uid] = (sent["action"],sent["at"],answer["at"])
        last = answer["at"]
    need(next(reversed(pairs.values()))[0]=="quit","no terminal quit ACK")
    return pairs


def stamp(a,key):
    path = a.work/key
    need(path.resolve(strict=True)==path,"indirect marker")
    return path.stat().st_mtime_ns


def memory(a,folder,p,start,death):
    rows = [decode(line) for line in a.raw(folder+"/memory.jsonl").splitlines()]
    samples = rows[2:-1]
    need(samples and rows[0]==a.obj(folder+"/armed.json") and rows[1]==a.obj(folder+"/found.json")
         and rows[-1]==dict(event="END",stand=p["stand"],pid=p["pid"],filetime=p["filetime"],
                            count=len(samples)), "incomplete memory records")
    previous = (p["filetime"]-EPOCH)*100
    for row in samples:
        sysmem = row["system"]
        need(row["created_filetime"]==p["filetime"] and row["pid"]==p["pid"] and
             row["unit"]=="bytes" and previous<row["unix_ns"]<death*NS and
             0<=sysmem["ram_available"]<=sysmem["ram_total"] and
             sysmem["commit_headroom"]==sysmem["commit_limit"]-sysmem["commit_used"],
             "foreign process or inconsistent memory sample")
        previous = row["unix_ns"]
    low = min(samples,key=lambda row:row["system"]["ram_available"])
    return dict(n=len(samples),ram_gib=round(low["system"]["ram_available"]/2**30,3),
                min_at_s=round((low["unix_ns"]-start)/NS,3),
                commit_gib=round(min(row["system"]["commit_headroom"] for row in samples)/2**30,3))


def recovery_only(a,name):
    """Two recorded exits and a restored profile do not make an aborted run successful."""
    need(name=="d1539e" or re.fullmatch(r"d[1-9][0-9]+pair47[a-z0-9]{1,14}",name),"unknown run")
    root = "coord33/runs/"+name
    pair = a.obj(root+"/pair.json")
    admitted = a.obj("coord33/control/"+name+"/admitted.json")
    need(pair["run"]==name==admitted["run"] and pair["aborted"] is True and
         admitted["pair"]==digest(a.raw(root+"/pair.json")) and admitted["result"]=="RECOVERY_ONLY"
         and admitted["system_idle"] is True and admitted["code"]==125 and
         a.raw(root+"/exit.txt").decode("utf-16").strip()=="exit 125" and
         a.raw(root+"/verified.txt").decode("utf-16").strip()=="verified 64",
         "unknown recovery")
    need(set(pair["expected"])==set(pair["actual"])==set(admitted["child_codes"])=={"A","B"}
         and pair["expected"]["A"]["pid"]!=pair["expected"]["B"]["pid"],"missing or shared process")
    for role, p in pair["expected"].items():
        event = pair["actual"][role]
        need(event==a.obj(root+"/"+role+"/exited.json") and event["process"]==p and event["run"]==name
             and p["stand"]==role and event["pid"]==p["pid"] and event["signaled"] is True and
             event["created_filetime"]==p["filetime"] and event["code"]==admitted["child_codes"][role]
             and event["observed_ns"]<=admitted["pair_ns"],"unconfirmed process exit")
    return f'{name} RECOVERY_ONLY: child codes {admitted["child_codes"]}, restored 64, attempt 125'


def closed(a,name):
    view = watch47.Watch(a,name,closed=True)
    run,side,ctrl = view.run,view.side,view.ctrl
    need(a.raw(run+"/verified.txt").decode("utf-16").strip()=="verified 64","recovery not verified")
    pair = a.obj(run+"/pair.json")
    guard = a.obj(ctrl+"/admitted.json")
    need(guard["pair"]==digest(a.raw(run+"/pair.json")) and pair["run"]==name==guard["run"]
         and guard["system_idle"] is True and guard["result"]=="BOTH_EXITED" and
         guard["child_codes"]=={"A":0,"B":0} and pair["aborted"] is False, "no completed pair")
    log = a.raw(side+"/guard.log")
    need(all(log.count(b"guard39 "+k)==1 for k in (b"seal",b"admit",b"inspect",b"recovery",b"restored"))
         and log.rstrip().endswith(b"ORIGINAL_INI"),"incomplete guard log")
    with redirect_stdout(io.StringIO()):
        timings = timing47.report(a,name)
    decisions = watch47.history(a,name)
    start = (a.work/side/"guard.log").stat().st_birthtime_ns
    result = a.obj(side+"/result.json")
    if name=="d20pair47a":
        a.raw(side+"/result.json","79fc23ec1a651ce76c16ee77bae2f1dcbe38a1c2630aeb6d844ead87104ade4e")
        a.raw(side+"/guard.log","93192ec82f65b40509857474f113a71b812064fd1579259045358cc427bc7d57")
        a.raw(ctrl+"/admitted.json","132ec9b4ad9fea7e977f347acb7457bff20429b1600d381c58986ffe954a8669")
        a.raw("coord47/dual_d20pair47a/expected.json",
              "0755e58211ad0fbd297117004bbf593dc11e37d9db6acbb2ecb46c355a8e4630")
        outer = "coord47/dual.log"
        # This optional log is outside the unique run folder and can rotate.
        if (a.work/outer).is_file() and digest(a.raw(outer))=="c4a5b191e4480ed526bef01229f91bfcaabd4fd9358f79315d98011ca08244a1":
            first = (a.work/outer).stat().st_birthtime_ns
            last = stamp(a,outer)
            need(first<start<stamp(a,side+"/guard.log")<last,"wrong outer log times")
            timings.update(wrapper=round((last-first)/NS,3),to_guard=round((start-first)/NS,3),
                           final_checks=round((last-stamp(a,side+"/guard.log"))/NS,3))
    if name!=OLD:
        binding = a.obj(side.rsplit("/",1)[0]+"/expected.json")["binding"]
        seal = a.obj(ctrl+"/sealed.json")
        need(binding["catalog"]==a.obj(run+"/cold.ready")["claim"]["catalog"] and
             binding["originals"]==seal["manifest"]==digest(a.raw(run+"/hashes.json"))
             and seal["count"]==64,"unverified original manifest")
    lanes = {}
    for role in "AB":
        p = pair["expected"][role]
        key = view.session(role)
        need(p==key["process"],"process changed between load and exit")
        root = key["remote"]
        folder = run+"/"+role
        entry = a.obj(root+"/entry.json")
        need(entry["action"]==key["key"] and entry["process"]==p and entry["slot_sha256"]==replay.SLOT_SHA
             and entry["world"]==replay.WORLD and entry["verified_ns"]-entry["observed_ns"]>=30*NS,
             "wrong entry")
        ack = exchanges(a.raw(root+"/"+p["boot"]+".jsonl"),p["boot"])
        quit_at = next(reversed(ack.values()))[2]
        exit_code = pair["actual"][role]["code"]
        death = (pair["actual"][role]["exit_filetime"]-EPOCH)/1e7
        need(quit_at<=death and exit_code==0,"exit before confirmation or nonzero")
        if name==OLD:
            series = a.obj(root+"/parallel.json")
            ids = [row["uid"] for row in series["operations"]]
            outcome = dict(kind="hero, inventory and menu",confirmed=series["count"])
        else:
            outcome = result[role]["result"]
            need(outcome["kind"]=="passive" and outcome["activation_allowed"] is False,
                 "expected passive job")
            ids = [outcome["uid"]]
        need(all(ack[uid][0]=="tempmenu" for uid in ids) and list(ack)[-2]==ids[-1],
             "unknown request or intervening action")
        work_at = ack[ids[0]][1]
        previous = a.obj(root+"/worker.load.json")
        if name!=OLD:
            begin = a.obj(root+"/worker.jobs_started.json")
            end = a.obj(root+"/worker.jobs.json")
            need(begin["unix_ns"]-1_000_000 <= work_at*NS <= ack[ids[-1]][2]*NS <= end["unix_ns"]+1_000_000,
                 "out-of-window job receipt")
        need(previous["process"]==p and previous["run"]==name and previous["event"]=="load"
             and previous["verified_ns"]==entry["verified_ns"],"wrong load receipt")
        approved = stamp(a,folder+"/approved.txt")
        need(approved<=entry["observed_ns"]<=entry["verified_ns"]<=work_at*NS,"bad load timeline")
        lanes[role] = dict(pid=p["pid"],boot=p["boot"],exit=exit_code,
            memory=memory(a,folder,p,start,death),
            approval_to_fade_s=round((entry["observed_ns"]-approved)/NS,3),
            hold_s=round((entry["verified_ns"]-entry["observed_ns"])/NS,3),
            loaded_s=round((previous["unix_ns"]-start)/NS,3),
            first_job_dispatch_s=round(work_at-start/NS,3),
            max_reply_ms=round(max(ack[k][2]-ack[k][1] for k in ids)*1000,3),
            quit_ack_s=round(quit_at-start/NS,3),quit_to_exit_s=round(death-quit_at,3),
            os_exit_s=round(death-start/NS,3),result=outcome)
    return dict(name=name,elapsed=timings,decisions=decisions,clients=lanes,
                manual_gap_s=round(sum(gap for _,_,gap in decisions),3))


def short(report):
    t = report["elapsed"]
    if "wrapper" in t:
        print(f'Operator log {t["wrapper"]:.3f}s   pre-guard {t["to_guard"]:.3f}s   '
              f'after guard {t["final_checks"]:.3f}s')
    print(f'{report["name"]}   guard → restore {t["guard_to_restore"]:.3f}s   '
          f'Play A → restore {t["first_play_to_restore"]:.3f}s')
    print(f'Before jobs {t["protected_before_jobs"]:.3f}s   jobs {t["jobs_only"]:.3f}s   '
          f'overlap {t["overlap"]:.3f}s   after jobs {t["after_jobs_to_restore"]:.3f}s')
    if not t["overlap"]:
        print(f'NO JOB OVERLAP, gap {t["between_jobs"]:.3f}s')
    for gate,at,gap in report["decisions"]:
        print(f'{gate:6} needed +{at:.3f}s   decision gap {gap:.3f}s')
    print(f'Total decision gaps {report["manual_gap_s"]:.3f}s')
    for key,v in report["clients"].items():
        print(f'{key} pid {v["pid"]}   approved → fade {v["approval_to_fade_s"]:.3f}s   '
              f'hold {v["hold_s"]:.3f}s   loaded +{v["loaded_s"]:.3f}s   '
              f'first send +{v["first_job_dispatch_s"]:.3f}s   max reply {v["max_reply_ms"]:.3f}ms')
        result = v["result"]
        if result["kind"]=="passive":
            state = result["quest"]
            print(f'  Hero {result["hero"]}   TG03 stage {state["stage"]}, flags {state["raw_flags"]}, '
                  f'Eval {int(state["running"])}, completed {int(state["completed"])}')
        else:
            print(f'  {result}')
        m = v["memory"]
        print(f'  {m["n"]} samples   min available RAM {m["ram_gib"]:.3f} GiB at +{m["min_at_s"]:.3f}s'
              f'   min commit headroom {m["commit_gib"]:.3f} GiB')
        print(f'  quit ACK +{v["quit_ack_s"]:.3f}s   OS exit {v["exit"]} +{v["os_exit_s"]:.3f}s   '
              f'quit ACK → exit {v["quit_to_exit_s"]:.3f}s')
    print(f'BOTH_EXITED   restored 64 once   temporary file retired +{t["guard_to_retirement"]:.3f}s')


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("run",nargs="?",default=OLD)
    try:
        name = cli.parse_args().run
        need(name in (OLD,"d1539e") or re.fullmatch(r"d[1-9][0-9]+pair47[a-z0-9]{1,14}",name),
             "invalid label")
        archive = Archive(Path(".work"))
        if archive.obj("coord33/runs/"+name+"/pair.json")["aborted"]:
            sys.exit(recovery_only(archive,name))
        short(closed(archive,name))
    except (ValueError,TypeError,KeyError,OSError) as exc:
        sys.exit("HOLD "+str(exc))
