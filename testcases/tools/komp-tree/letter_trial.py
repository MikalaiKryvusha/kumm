"""The letter of the module itself in the open game of a run: letter_trial.py MAIN.lua OUT.lua   for lua_once.py

Takes the words and the function of the letter out of main.lua as they stand and hooks the same native function from the remote. The module of the build keeps its
own hook, so a build with an older letter shows the new one over it.
"""
import sys
from pathlib import Path

s = Path(sys.argv[1]).read_text("utf8")
part = s[s.index("local WISHES = {"):s.index("-- Turns, as the engine writes them:")]
Path(sys.argv[2]).write_text("local said = {}\nlocal log = function(t) _G.KompLetter = t end\n" + part +
                             'local ok, fault = pcall(RegisterHook, "/Script/Altar.VLegacyBookMenu:SplitTextIntoTextLines", function() end, function(menu)\n'
                             "  local read, why = pcall(letter, menu)\n  log(read and \"written\" or tostring(why))\nend)\nreturn ok and \"hooked\" or tostring(fault)\n", "utf8", newline="\n")
