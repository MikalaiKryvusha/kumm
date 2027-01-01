"""The module itself in the open game of a run, for lua_once.py: mod_trial.py MAIN.lua OUT.lua [place=N] ["OLD=>NEW" ...]

The code of the module stays as it is, only its three events go: the script calls arrive() once and answers with the words of its log. The tree
stands in KompTree as the trial scripts know it, the one before goes first, the word «clear» only takes it away. OLD=>NEW tries a changed line,
place=N takes the place out of the lot.
"""
import sys
from pathlib import Path

s = Path(sys.argv[1]).read_text("utf8")
for change in sys.argv[3:]:
    if change.startswith("place="):
        change = "season() and lot(year, #SPOTS) or 0=>" + change[6:]
    old, new = change.split("=>")
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
# The loop over the events, its first word changed with the clock guard of 1 January 2027. The comment line in front of it may stay.
at = s.rindex("for ", 0, s.index(' in ipairs({"/Script/Engine.PlayerController:ClientRestart"'))
head = ("for _, k in ipairs({'KompTree', 'KompGifts'}) do if _G[k] and _G[k]:IsValid() then _G[k]:K2_DestroyActor() end _G[k] = nil end\n"
        "if arg == 'clear' then return 'cleared' end\nlocal words = {}\nlocal print = function(t) words[#words + 1] = t end\n")
tail = "safe()\nKompTree = standing and standing.tree\nreturn table.concat(words, ' '):gsub('\\n', '') .. ' over ' .. tostring(standing and standing.done)\n"
Path(sys.argv[2]).write_text(head + s[:at] + tail, "utf8", newline="\n")
