"""Real Desk, Camera and Lua wrapper, fake game on an isolated local filesystem."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent))
from replay import HERE, digest, need
from routes import availability, capture

SOURCE = Path(".work/coord36/pack36/capture43_route44.py")
need(digest(SOURCE.read_bytes()) == "fcb0539c4c685145c29ad21cf09fb7284748c0597a71d615c9c49cdb5ad39765",
     "Desk source changed")
spec = importlib.util.spec_from_file_location("capture43_route44", SOURCE)
client = importlib.util.module_from_spec(spec)
spec.loader.exec_module(client)


class DeskTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(folder.cleanup)
        self.desk = client.Desk(Path(folder.name),1,lambda:{"session":"offline"},timeout=2)
        self.cam = client.Camera(self.desk,None)
        self.console = "nil"
        link = os.link

        def deliver(src,dst):
            need(dst.parent == Path(folder.name),"outside private test")
            link(src,dst)
            data = dst.read_bytes()
            request = json.loads(data)
            need(request["op"] == "lua", "no game commands")
            body, arg = request["arg"]
            # The real Camera validates syntax. Run that very same wrapped script in Lua.
            setup = "local con="+self.console+"\n"+"""
function controller() return {Player={ViewportClient={ViewportConsole=con}}, GetAddress=function()return 99 end} end
function valid(o) return o~=nil end
"""
            source = (setup+"local arg="+json.dumps(arg)+"\nlocal function invoke()\n"+body+
                      "\nend\nio.write('OK '..invoke())")
            value = subprocess.check_output(["lua","-"],input=source.encode(),text=False,
                        creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0)).decode().replace("\r\n","\n")
            dst.with_suffix(".intent").write_bytes(data)
            dst.with_suffix(".out").write_text(json.dumps(value),encoding="utf8")

        mocked = patch.object(client.os,"link",deliver)
        mocked.start()
        self.addCleanup(mocked.stop)

    def test_unavailable_stops_quest_but_desk_can_read_again(self):
        self.assertIsNone(availability(self.cam))
        body = (HERE/"console47.lua").read_text("utf8")
        ticket = "a"*32
        with self.assertRaisesRegex(ValueError,"no private console proof"):
            capture(self.cam.lua(body,ticket),ticket)
        self.assertFalse(self.desk.blocked)
        self.console = '{GetAddress=function()return 55 end,ScrollbackText={"test"}}'
        self.assertEqual(availability(self.cam),1)
        self.assertEqual(capture(self.cam.lua(body,ticket),ticket),((99,55),1,["test"]))
        self.assertEqual(self.desk.n,5)

    def test_actual_refusal_still_blocks(self):
        with self.assertRaisesRegex(ValueError,"refused operation"):
            self.cam.lua('return "HOLD console unavailable"')
        self.assertTrue(self.desk.blocked)
        with self.assertRaisesRegex(ValueError,"desk stopped"):
            availability(self.cam)


if __name__ == "__main__":
    unittest.main(verbosity=2)
