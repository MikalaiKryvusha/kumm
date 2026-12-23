"""Epic 180, phase 1: everything in Full that runs code, with what sets it going. komp_mod_audit.py <pack folder> [<out.json>]

Reads the catalogue of a finished pack, the edition full/ru. Prints two lists, foreign ones first:
  Lua      every folder of UE4SS: files, lines, and the calls that make work without an event: loops, delays, searches of the scene, ticks, key bindings
  library  every library beside the loaders: size, the functions of Windows and of its loader it takes that tell of its rhythm

A count is a question for the reader, never a verdict: one LoopAsync that ends after the menu has opened is harmless, one hook in every frame is not.
The pack is read only. Ran on candidate c6 of 0.4.5, the queue it gave stands in plan 180. [NOT-TESTED against a second way of counting]
"""
from collections import Counter
import json
from pathlib import Path
import re
import sys

PACK = Path(sys.argv[1])
CAT = json.loads((PACK / "catalog.json").read_text("utf8"))
FULL = next(p for p in CAT["profiles"] if p["id"] == "full" and p["language"] == "ru")
FILES = [CAT["artifacts"][k] for k in FULL["artifacts"]]
LUA = ("LoopAsync", "LoopInGameThreadWithDelay", "LoopInGameThread", "ExecuteWithDelay", "ExecuteInGameThreadWithDelay", "ExecuteAsync", "ExecuteInGameThread", "FindAllOf", "FindFirstOf",
       "StaticFindObject", "NotifyOnNewObject", "RegisterHook", "RegisterKeyBind", "RegisterLoadMapPostHook", "RegisterBeginPlayPostHook", "ReceiveTick", "os.clock")
MARKS = (b"SetTimer", b"CreateThread", b"_beginthread", b"GetAsyncKeyState", b"SetWindowsHook", b"Sleep", b"XInputGetState", b"D3D11", b"D3D12", b"QueryPerformanceCounter",
         b"WriteProfileString", b"WritePrivateProfileString", b"FlushFileBuffers", b"ReadDirectoryChanges")


def ours(name):
    return "rinik" in name


def body(item):
    return (PACK / item["source"]).read_bytes()


def code(text):
    """The lines that do something, without comments."""
    text = re.sub(r"--\[(=*)\[.*?\]\1\]", "", text, flags=re.S)
    return [line for line in (re.sub(r"--.*$", "", x).strip() for x in text.splitlines()) if line]


out = dict(lua={}, library={})
for item in FILES:
    path = item["path"]
    if "/ue4ss/Mods/" in path and path.endswith(".lua"):
        name = path.split("/ue4ss/Mods/")[1].split("/")[0]
        lines = code(body(item).decode("utf8", "replace"))
        row = out["lua"].setdefault(name, dict(files=0, lines=0, calls=Counter()))
        row["files"] += 1
        row["lines"] += len(lines)
        row["calls"].update({c: n for c in LUA if (n := sum(len(re.findall(rf"(?<![\w.]){re.escape(c)}\s*\(", x)) for x in lines))})
    elif path.lower().endswith(".dll") and any(p in path for p in ("/OBSE/", "/MSPR/", "/ue4ss/Mods/")):
        raw = body(item)
        out["library"][path.split("/Win64/")[-1]] = dict(size=len(raw), marks=[m.decode() for m in MARKS if m in raw])
for kind in out:
    print(f"\n{kind}")
    for name, row in sorted(out[kind].items(), key=lambda x: (ours(x[0]), x[0].lower())):
        if kind == "lua":
            print(f"{'  ours ' if ours(name) else 'FOREIGN'} {name:34} {row['files']:2} files {row['lines']:5} lines ", dict(row["calls"]))
        else:
            print(f"{'  ours ' if ours(name) else 'FOREIGN'} {name:58} {row['size'] / 1024:7.0f} KB ", " ".join(row["marks"]))
if len(sys.argv) > 2:
    Path(sys.argv[2]).write_text(json.dumps(out, indent=1), "utf8")
