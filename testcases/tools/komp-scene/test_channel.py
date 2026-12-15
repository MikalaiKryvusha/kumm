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
GUARD = runpy.run_path(str(HERE/"channel_guard.py"))
Channel = GUARD["Channel"]
RemoteError = GUARD["RemoteError"]
WINDOW = Channel.current.__globals__
MENU = "[KrinikOblivionManager] Main-menu logo, version and feedback ready"
ENGINE = """
local poll, task, lose
local now=os.time
function LoopAsync(_,cb) poll=cb end
function ExecuteInGameThread(cb) assert(not task); task=cb end
function ExecuteAsync(cb) if not lose then cb() end end
function StaticFindObject(_) return {IsValid=function() return true end} end
dofile(arg[1])
print("ready")
io.flush()
for op in io.lines() do
    if op=="poll" then poll()
    else
        assert(task)
        if op=="expire" then os.time=function()return now()+30 end end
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
        shutil.copyfile(HERE/"main.lua",self.scripts/"main.lua")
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
        self.assertIn("received",self.step("poll"))
        return self.step(op)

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
