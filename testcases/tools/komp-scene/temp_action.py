"""Run a temporary read or call in the live game: temp_action.py <lua file> [argument].

The Lua file holds the body of actions.tempmenu(arg). The installed actions.lua is restored byte for byte afterwards.
"""
from pathlib import Path
import hashlib
import sys

sys.path.insert(0, "testcases/tools/komp-scene")
import scene  # noqa: E402

target = scene.SCRIPTS/"actions.lua"
original = target.read_bytes()
assert hashlib.sha256(original).hexdigest().startswith("5a74959b92d8")
text = original.decode("utf-8")
at = text.rindex("return actions")
extra = "actions.tempmenu = function(arg)\n" + Path(sys.argv[1]).read_text("utf-8") + "\nend\n"
target.write_bytes((text[:at] + extra + text[at:]).encode("utf-8"))
try:
    print(scene.send("tempmenu", sys.argv[2] if len(sys.argv) > 2 else ""))
finally:
    target.write_bytes(original)
    assert target.read_bytes() == original
