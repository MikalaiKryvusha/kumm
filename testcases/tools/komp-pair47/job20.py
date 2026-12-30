"""Run one assigned job on each already guarded worker. No startup or restoration here."""
from pathlib import Path
import ctypes
import hashlib
import json
import shutil
import secrets
import time


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


class PassiveProof:
    """One-use authorization, checked again by Channel.ticket under its pending lock."""

    def __init__(self, worker):
        import recovery37
        self.worker = worker
        self.ch = worker.ch
        self.identity = worker.identity.copy()
        self.bound = self.ch.current()
        recovery37._idle(self.ch,self.bound)
        need(self.bound==(self.identity["pid"],float.fromhex(self.identity["started"]),
                          self.identity["boot"]) and self.ch.process()==self.identity,"wrong channel")
        self.log = self.ch.state(self.bound[2],"jsonl")
        self.before = self.log.read_bytes()
        self.used = False

    def finish(self):
        import recovery37
        from snapshot37 import q
        recovery37._idle(self.ch,self.bound)
        self.history = self.log.read_bytes()
        uid = q.receipt(self.before,self.history,self.bound[2])
        sent,ack = map(q.load,self.history.splitlines()[-2:])
        need(uid.startswith(self.bound[2]) and ack.get("denials")==0 and
             ack["at"]-sent["at"] < self.ch.timeout,"denied, foreign or late passive ACK")
        self.uid = uid
        self.validate()

    def validate(self):
        self.worker.guard()
        need(self.worker.ch is self.ch and self.ch.bound==self.bound==self.ch.current()
             and self.ch.process()==self.identity==self.worker.identity and
             self.ch.state(self.bound[2],"jsonl")==self.log and self.log.read_bytes()==self.history
             and self.ch.state(self.bound[2],"checked").read_text("ascii")=="OK selftest "+self.bound[2],
             "changed receiver, client, selftest or intervening action")

    def unchanged(self):
        need(not self.used,"passive proof already used")
        self.used = True
        self.validate()


class Camera:
    """One per worker process. Keep the Desk convention of stripping the OK prefix."""

    def __init__(self, live, guard, process, timeout=10):
        self.live, self.guard, self.process = live, guard, process
        self.timeout, self.blocked = timeout, False

    def lua(self, body, arg=""):
        need(not self.blocked and self.live.pid == self.process["pid"], "wrong or blocked client")
        self.blocked = True
        self.guard()
        source = ("local function photo(arg)\n"+body+"\nend\n"
                  "local ok,res=pcall(photo,arg) if not ok then return 'ERROR '..tostring(res) end return res")
        start = time.monotonic()
        result = self.live.lua(source,arg)
        self.guard()
        need(time.monotonic()-start < self.timeout and isinstance(result,str) and result.startswith("OK ")
             and not result[3:].startswith(("HOLD","ERROR")), "uncertain Lua operation")
        self.blocked = False
        return result[3:]


def passive(cam, forms, process, guard):
    """Confirm the player on this channel and read TG03 without entering the console."""
    import logic37
    import quest47
    from bound20 import BUILD
    guard()
    player = forms.form(0x14)
    need(player and forms.u32(player+16) == 0x14, "player unavailable")
    ticket = process["boot"] + secrets.token_hex(8)
    selector = " ".join((process["stand"],process["boot"],ticket,"hero"))
    result = cam.lua(logic37.LUA,selector)
    logic37.parse("OK "+result,process,ticket,"hero")
    try:
        quest = quest47.state(forms,guard,exe_sha=BUILD["game_sha"])
    except quest47.ReadMismatch as fault:
        # A local rejection after a parsed, ticket-bound hero reply. No new game call here.
        need(forms.form(0x14)==player,"changed player on refused sample")
        guard()
        return dict(kind="passive",pid=process["pid"],ticket=ticket,hero="00000014",
                    refusal=str(fault),activation_allowed=False)
    need(forms.form(0x14) == player, "player changed")
    guard()
    return dict(kind="passive", pid=process["pid"], ticket=ticket, hero="00000014",
                quest=quest,activation_allowed=False)


def invoke(worker, folder, spec, binding):
    from komp_live import Live
    from komp_forms import Forms
    import logic37
    p = worker.identity.copy()
    logic37.identify(p)

    def guard():
        check_stop(worker.root, Path(__file__).resolve().parent/worker.run)
        worker.guard()
        need(worker.identity == p and worker.ch.process() == p, "changed worker")
        need(shutil.disk_usage(folder).free >= 120<<30, "disk reserve")

    guard()
    raw = Path(spec["path"]).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == spec["sha"], "changed job")
    if spec["name"] == "passive":
        need(Path(spec["path"]) == Path(__file__).resolve(), "wrong passive source")
        job = passive
    else:
        scope = {"__name__":"assigned_job","__file__":spec["path"]}
        exec(compile(raw,spec["path"],"exec"),scope)
        job = scope[spec["name"]]
    live = Live(folder)
    cam = Camera(live,guard,p.copy())
    forms = Forms(p["pid"])
    try:
        guard()
        proof = PassiveProof(worker) if job is passive else None
        result = job(cam,forms,p.copy(),guard)
        guard()
        need(not cam.blocked and isinstance(result,dict) and result, "unconfirmed job")
        if proof is not None:
            proof.finish()
            result["uid"] = proof.uid
            worker.passive_proof = proof
        json.dumps(result,allow_nan=False)
        return dict(job=spec, binding=binding, result=result)
    finally:
        forms.kernel.CloseHandle.argtypes = [ctypes.c_void_p]
        forms.kernel.CloseHandle(forms.process)


def check_stop(root, side):
    need(not (side/"abort").exists(),"operator or peer stopped")
    for name in ("go.quit.json","worker.hold.json","worker.timeout.json","worker.closing.json",
                 "worker.quit.json","restart"):
        need(not (root/name).exists(),"stop "+name)


def stop(side):
    try:
        with (side/"abort").open("xb") as f:
            f.write(b"job interrupted")
    except FileExistsError:
        pass


def dispatch(module, lanes, specs, binding, check_guard, timeout=420, *, side=None):
    try:
        return _dispatch(module,lanes,specs,binding,check_guard,timeout,side)
    except BaseException:
        if side is not None:
            stop(side)
        raise


def _dispatch(module, lanes, specs, binding, check_guard, timeout, side):
    """Prepare both durable intents before either signal. Never repeat an uncertain submission."""
    check_guard()
    left, right = lanes["A"], lanes["B"]
    module.d.distinct(left.process,right.process)
    baseline = left.result("single")
    need(module.summary(baseline) == left.read("control.single.json") and
         baseline["end_ns"] < (right.process["filetime"]-116444736000000000)*100, "baseline first")
    deadline = time.monotonic()+timeout
    for role, lane in lanes.items():
        lane.alive()
        need(role == lane.stand and not any((lane.root/f).exists() for f in
             ("go.jobs.json","worker.jobs_started.json","worker.jobs.json","control.jobs.intent")),
             "previous job or role")
        module.w.publish(lane.root,"control.jobs.intent",
                         dict(process=lane.process,run=lane.run,job=specs[role],binding=binding))
    for role,lane in lanes.items():
        lane.alive()
        if side is not None:
            check_stop(lane.root,side)
        module.w.publish(lane.root,"go.jobs.json",dict(run=lane.run,stand=role,
            process=lane.process,boot=lane.process["boot"],action="jobs",start_ns=None))
    results = {}
    while time.monotonic()<deadline:
        for role,lane in lanes.items():
            lane.alive()
            if side is not None:
                check_stop(lane.root,side)
            if role in results or not (lane.root/"worker.jobs.json").is_file():
                continue
            begin, end = lane.flag("jobs_started"),lane.flag("jobs")
            need(begin["unix_ns"] <= end["unix_ns"] and end["binding"] == binding and
                 end["job"] == specs[role] and isinstance(end["result"],dict) and end["result"],
                 "foreign job receipt")
            results[role] = end
        if len(results) == 2:
            check_guard()
            need(time.monotonic()<deadline, "expired receipt")
            return results
        time.sleep(.025)
    raise TimeoutError("job deadline, do not resend")
