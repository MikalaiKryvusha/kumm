"""Exercise the actual Lua mailbox and Python sender without a running game."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch


HERE = Path(__file__).resolve().parent
LUA_SOURCE = Path(os.environ.get("KOMP_TEST_LUA_DIR", HERE))
GUARD = runpy.run_path(str(HERE/"channel_guard.py"))
Channel = GUARD["Channel"]
RemoteError = GUARD["RemoteError"]
WINDOW = Channel.current.__globals__
MENU = "[KrinikOblivionManager] Main-menu logo, version and feedback ready"
ENGINE = """
local poll, task, lose
local now=os.time
-- No worker-thread timer is available in this engine. Model a lost reply at
-- publication, independently of how the remote scheduled the handler.
function LoopInGameThreadWithDelay(ms,cb) assert(ms==350 and not poll); poll=cb end
function ExecuteInGameThreadAfterFrames(n,cb) assert(n==1 and not task); task=cb end
local publish=os.rename
function os.rename(from,to)
    if lose and to:match("%.reply$") then return os.remove(from) end
    return publish(from,to)
end
-- The optional editor overlay registers its spell observer during initialization.
function NotifyOnNewObject(class,callback)
    assert(type(class)=="string" and type(callback)=="function")
end
local state="missing"
local function valid() return true end
local player={IsValid=valid}
local pc={Player=player,IsValid=valid,IsLocalPlayerController=valid}
function FindAllOf(name)
    assert(name=="PlayerController")
    if state=="noplayer" then return {} end
    return {pc}
end
function FindFirstOf(name)
    if name=="VAltarUISubsystem" then
        if state~="noui" then return {IsValid=valid, IsMenuVisible=valid} end
    elseif name=="WBP_MQK_C" and state~="missing" then
        return {IsValid=function() return state~="invalid" end, IsVisible=function()
            if state=="broken" then error("widget disappeared") end
            return state=="visible"
        end}
    end
end
function StaticFindObject(name)
    if state=="nosystem" then return nil end
    local system={IsValid=valid}
    function system:ExecuteConsoleCommand(context,line,owner,quiet)
        assert(context==player and owner==pc and quiet==true)
        print("COMMAND "..line)
        if line=="fail" then error("after command") end
    end
    return system
end
dofile(arg[1])
print("ready")
io.flush()
for op in io.lines() do
    if op=="poll" then poll()
    else
        assert(task)
        if op=="expire" then os.time=function()return now()+30 end end
        state=op
        if op=="travel44" or op=="travel45" then
            local stamp=now()
            os.time=function()return stamp end
            KompLastTravel=stamp-tonumber(op:sub(7))
        end
        lose=op=="lose"
        local job=task
        task=nil
        job()
        os.time=now
    end
    print("ready")
    io.flush()
end
"""
ACTIONS = """
return {
    widgets=function(q) print("ACTION "..q); return "seen "..q end,
    change=function() print("SIDE EFFECT"); error("handler failed") end,
    quit=function() error("quit must never run in a failed session") end
}
"""


class ChannelTest(unittest.TestCase):
    def setUp(self):
        scratch=HERE.parents[2]/".work/tmp"
        scratch.mkdir(parents=True,exist_ok=True)
        tmp=tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.scripts=self.root/"ue4ss/Mods/KompScene/Scripts"
        self.scripts.mkdir(parents=True)
        shutil.copyfile(LUA_SOURCE/"main.lua",self.scripts/"main.lua")
        (self.scripts/"actions.lua").write_text(ACTIONS,"utf8")
        (self.root/"engine.lua").write_text(ENGINE,"utf8")
        self.pool=ThreadPoolExecutor(1)
        self.addCleanup(self.pool.shutdown)
        self.start=time.time()
        self.channel=self.client()
        self.window=patch.dict(WINDOW,window=lambda exe:(123,self.start))
        self.window.start()
        self.addCleanup(self.window.stop)
        self.engine()

    def client(self):
        return Channel(self.scripts,self.root/"records",timeout=3)

    def engine(self):
        self.channel.log.write_text(datetime.now().strftime("[%Y-%m-%d %H:%M:%S.000] Console created\n"),"utf8")
        self.lua=subprocess.Popen(["lua",str(self.root/"engine.lua"),str(self.scripts/"main.lua")],
                                  stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,encoding="utf8")
        self.addCleanup(self.close,self.lua)
        self.session=re.search(r"boot (\w+)",self.step())[1]
        self.inbox=self.scripts/("request-"+self.session+".txt")
        self.append(MENU)

    def close(self,proc):
        if not proc.stdin.closed:
            proc.stdin.close()
            proc.wait(timeout=3)
            proc.stdout.close()

    def append(self,line):
        with self.channel.log.open("a",encoding="utf8") as f:
            print(line,file=f)

    def step(self,op=None):
        if op:
            print(op,file=self.lua.stdin,flush=True)
        rows=[]
        while True:
            line=self.lua.stdout.readline()
            self.assertTrue(line,"Lua process exited")
            if line.strip()=="ready":
                return "".join(rows)
            self.append(line.strip())
            rows.append(line)

    def receive(self,action,op="run"):
        limit=time.monotonic()+3
        while not self.inbox.exists() and time.monotonic()<limit:
            time.sleep(.01)
        self.assertIn(" "+action+" ",self.inbox.read_text("utf8"))
        accepted = self.step("poll")
        self.assertIn("received",accepted)
        output = self.step(op)
        if "started" in output:
            stages = re.findall(r"\[KompScene\] ([0-9a-f]{32}) (\S+)", accepted + output)
            self.assertEqual(len({entry[0] for entry in stages}), 1)
            self.assertEqual([entry[1] for entry in stages[:7]],
                             ["received", "loading", "queueing", "entered", "initializing", "checking", "started"])
        return output

    def use_remote(self):
        shutil.copyfile(LUA_SOURCE/"actions.lua",self.scripts/"actions.lua")
        future=self.pool.submit(self.channel.send,"selftest")
        self.receive("selftest")
        self.assertEqual(future.result(),"OK selftest "+self.session)

    def test_menu_then_background_command(self):
        self.use_remote()
        for state,visible,ui in [("missing","unknown","true"),("invalid","unknown","true"),
                                 ("hidden","false","true"),("visible","true","true"),
                                 ("broken","unknown","true"),("noui","false","unknown")]:
            future=self.pool.submit(self.channel.send,"menustate")
            trace=self.receive("menustate",state)
            self.assertNotIn("COMMAND",trace)
            self.assertEqual(future.result(),f"OK visible={visible} ui={ui}")
        future=self.pool.submit(self.channel.send,"kcscmd","player.getlevel")
        self.assertEqual(self.receive("kcscmd").count("COMMAND player.getlevel"),1)
        self.assertEqual(future.result(),"OK submitted")

    def test_rejection_then_retry(self):
        self.use_remote()
        for action,arg,op in [("missingaction","","run"),("kcscmd","  ","run"),
                              ("kcscmd","player.getlevel","noplayer"),
                              ("kcscmd","player.getlevel","nosystem"),
                              ("slots","","missing"),("ibrush","visible","invalid"),
                              ("kcscmd","one | two","run"),("kcscmd","player.getlevel","travel44")]:
            future=self.pool.submit(self.channel.send,action,arg)
            trace=self.receive(action,op)
            self.assertNotIn("COMMAND",trace)
            self.assertNotIn("started",trace)
            with self.assertRaisesRegex(GUARD["ActionError"],"REJECTED"):
                future.result()
            self.assertIn("READY",self.client().diagnose())
        future=self.pool.submit(self.channel.send,"kcscmd","player.getlevel")
        self.assertEqual(self.receive("kcscmd","travel45").count("COMMAND player.getlevel"),1)
        self.assertEqual(future.result(),"OK submitted")

    def test_mark_of_a_kind(self):
        """Bug 276. Taking the mark off stays allowed, a test whose saves are thrown away can switch the refusal off."""
        self.use_remote()
        for line in ("SetEssential 000151DD 1", "  setessential B7F 1 "):
            with self.assertRaisesRegex(GUARD["ActionError"],"REFUSED"):
                self.channel.send("kcscmd",line)
            self.assertFalse(self.inbox.exists())
        future=self.pool.submit(self.channel.send,"kcscmd","SetEssential 000151DD 0")
        self.assertEqual(self.receive("kcscmd").count("COMMAND SetEssential 000151DD 0"),1)
        self.assertEqual(future.result(),"OK submitted")
        with patch.dict("os.environ",{"KOMP_MARK_KIND":"1"}):
            future=self.pool.submit(self.channel.send,"kcscmd","SetEssential 000151DD 1")
            self.assertEqual(self.receive("kcscmd").count("COMMAND SetEssential 000151DD 1"),1)
            self.assertEqual(future.result(),"OK submitted")

    def test_command_travel_guard(self):
        self.use_remote()
        future=self.pool.submit(self.channel.send,"kcscmd","CoC BrumaExterior")
        self.assertEqual(self.receive("kcscmd").count("COMMAND CoC BrumaExterior"),1)
        self.assertEqual(future.result(),"OK submitted")
        future=self.pool.submit(self.channel.send,"kcscmd","player.getlevel")
        self.assertNotIn("COMMAND",self.receive("kcscmd"))
        with self.assertRaisesRegex(GUARD["ActionError"],"loading after travel"):
            future.result()
        self.assertIn("READY",self.client().diagnose())

    def test_background_failure_stays_blocked(self):
        self.use_remote()
        future=self.pool.submit(self.channel.send,"kcscmd","fail")
        self.assertEqual(self.receive("kcscmd").count("COMMAND fail"),1)
        with self.assertRaisesRegex(RemoteError,"after command"):
            future.result()
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("kcscmd","fail")
        self.assertFalse(self.inbox.exists())

    def test_last_read(self):
        # A local read is denied once. The second poll starts past the deadline.
        import json
        self.channel.records.mkdir(exist_ok=True)
        for payload, expected in (("id OK here", "OK here"), ("other OK here", "mismatched"),
                                  ("id UNKNOWN", "invalid"), ("id ERROR fail", "Action started"),
                                  ("id REJECTED busy", "REJECTED")):
            with self.subTest(payload=payload):
                uid = WINDOW["uuid"].uuid4().hex
                reply = self.scripts / (uid+".reply")
                original = Path.read_text
                def locked(path, *args, **kwargs):
                    if path == reply and not reads:
                        reads.append(path)
                        raise PermissionError("locked")
                    return original(path, *args, **kwargs)
                reads = []
                clock = iter((0, 0, 0, 4))
                def publish(src, dst):
                    Path(src).unlink()
                    reply.write_text(payload.replace("id ",uid+" "),encoding="utf8")
                with patch.object(WINDOW["uuid"],"uuid4",return_value=WINDOW["uuid"].UUID(uid)), \
                     patch.object(WINDOW["os"],"rename",publish), patch.object(Path,"read_text",locked), \
                     patch.dict(WINDOW,time=type("Clock",(),dict(monotonic=lambda:next(clock,4),sleep=lambda _:None,time=time.time))):
                    if payload=="id OK here":
                        self.assertEqual(self.channel.exchange(self.session,"widgets","",None),expected)
                        event=json.loads(self.channel.state(self.session,"jsonl").read_text().splitlines()[-1])
                        self.assertEqual((event["denials"],event["late"]),(1,True))
                    else:
                        with self.assertRaisesRegex(RemoteError,expected):
                            self.channel.exchange(self.session,"widgets","",None)
                reply.unlink(missing_ok=True)

    def test_locked_reply(self):
        # A published reply can still be locked on Windows. Do not reissue.
        original = Path.read_text
        reads = []
        def locked(path, *args, **kwargs):
            if path.suffix == ".reply":
                reads.append(path)
                if len(reads) == 1:
                    raise PermissionError("locked")
            return original(path, *args, **kwargs)
        with patch.object(Path, "read_text", locked):
            future = self.pool.submit(self.channel.send, "selftest")
            self.receive("selftest")
            self.assertEqual(future.result(), "OK selftest "+self.session)
        self.assertEqual(len(reads), 2)
        self.assertEqual(reads[0], reads[1])
        self.assertFalse(self.inbox.exists())

    def test_permanent_reply_lock(self):
        original = Path.read_text
        def locked(path, *args, **kwargs):
            if path.suffix == ".reply":
                raise PermissionError("locked")
            return original(path, *args, **kwargs)
        self.channel.timeout = 1.5
        with patch.object(Path, "read_text", locked):
            future = self.pool.submit(self.channel.send, "selftest")
            self.receive("selftest")
            with self.assertRaisesRegex(RemoteError,"NO_REPLY"):
                future.result(timeout=3)
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")

    def test_selftest_before_action(self):
        future=self.pool.submit(self.channel.send,"widgets","TitleScreen")
        self.receive("selftest")
        self.assertIn("ACTION TitleScreen", self.receive("widgets"))
        self.assertEqual(future.result(),"OK seen TitleScreen")
        self.assertIn("selftest=True",self.client().diagnose())

    def test_no_startup_command(self):
        log=self.channel.log
        valid=log.read_text("utf8")
        for reason,content in [("MENU_NOT_READY",valid.replace(MENU,"")),
                               ("STALE_LOG",valid.replace(valid[:20],"[2001-01-01 01:01:01")),
                               ("REMOTE_BOOT",valid.replace("KompScene","disabled"))]:
            log.write_text(content,"utf8")
            with self.assertRaisesRegex(RemoteError,reason):
                self.channel.send("quit")
            self.assertFalse(self.inbox.exists())

    def test_lost_reply_and_new_boot(self):
        future=self.pool.submit(self.channel.send,"widgets","first")
        self.receive("selftest")
        self.assertIn("ACTION first",self.receive("widgets","lose"))
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")
        with self.assertRaisesRegex(RemoteError,"NO_REPLY.*returned"):
            future.result()
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")
        self.assertFalse(self.inbox.exists())
        self.inbox.write_text("0"*32+" 9999999999 quit \n","ascii")
        self.close(self.lua)
        previous=self.session
        time.sleep(1.05)
        self.engine()
        self.assertNotEqual(previous,self.session)
        self.assertEqual(self.step("poll"),"")
        with self.assertRaisesRegex(RemoteError,"SESSION_CHANGED"):
            self.channel.send("quit")
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().diagnose()
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")
        # A genuinely new game can reuse this PID but not the creation time.
        self.start=time.time()
        self.assertIn("selftest=False",self.client().diagnose())

    def test_reloaded_mod(self):
        self.channel.bound=self.channel.current()
        new="abcdef1234567890"
        self.append("[KompScene] boot "+new)
        self.assertEqual(self.client().current()[2],new)
        with self.assertRaisesRegex(RemoteError,"SESSION_CHANGED"):
            self.channel.send("quit")

    def test_error_after_action_started(self):
        future=self.pool.submit(self.channel.send,"change")
        self.receive("selftest")
        self.assertIn("SIDE EFFECT",self.receive("change"))
        with self.assertRaisesRegex(RemoteError,"handler failed"):
            future.result()
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")

    def test_budget(self):
        start=time.monotonic()
        with self.assertRaisesRegex(RemoteError,"NO_REPLY"):
            self.channel.send("widgets","test",deadline=start+.25)
        self.assertLess(time.monotonic()-start,.75)
        self.assertFalse(self.inbox.exists())

    def test_expired_on_game_thread(self):
        future=self.pool.submit(self.channel.send,"widgets","late")
        self.receive("selftest")
        output=self.receive("widgets","expire")
        self.assertNotIn("ACTION",output)
        with self.assertRaisesRegex(RemoteError,"expired on game thread"):
            future.result()

    def test_unclaimed_timeout(self):
        self.channel.timeout=.2
        with self.assertRaisesRegex(RemoteError,"NO_REPLY.*no receipt"):
            self.channel.send("widgets","never")
        self.assertFalse(self.inbox.exists())
        self.assertEqual(self.step("poll"),"")
        with self.assertRaisesRegex(RemoteError,"CHANNEL_BLOCKED"):
            self.client().send("quit")


if __name__=="__main__":
    unittest.main(verbosity=2)
