"""Write a measuring copy of KrinikStatus.lua: komp_status_probe.py <KrinikStatus.lua> <output file>. Never ship the output.

The copy does the same work and adds to UE4SS.log:
  [KrinikProbe] one clock reading costs N us            once, subtract it when a stage is short
  [KrinikProbe] settle 3.42 ms <pawn> <form> hero=... rows=... dead=... repeated=... slots=... memory=... | refresh 3.30x1 ...
The second line comes for every handler call above 1 ms. A stage shows its total time and the number of its calls. Stages
contain each other: refresh contains repair, repair contains reset. A negative memory change means that Lua collected
garbage inside the call. The minute lines of the module get two decimals.
The clock is GameplayStatics.GetAccurateRealTime, os.clock steps by 1 ms on this machine. Works on commit 1f25007 and
on the version after it, so both can be measured in the same place.

[TESTED: 2026-12-22 · runs e5 and e6 of the release session, both copies wrote their lines, testcases/reports/2026-12-22_komp042_round2.md]
Offline: komp_status_cost.lua --no-budget walks its cases on the copy.
"""
import re
import sys
from pathlib import Path

NL, CR = chr(10), chr(13)
RUNTIME = """
-- Added by komp_status_probe.py, not part of the mod.
local probe={}
do
    local library=StaticFindObject("/Script/Engine.Default__GameplayStatics")
    local function precise()
        local whole,part={},{}
        library:GetAccurateRealTime(whole,part)
        return select(2,next(whole))+select(2,next(part))
    end
    local works,value=pcall(precise)
    probe.now=works and type(value)=="number" and precise or os.clock
    local function say(s) print("[KrinikProbe] "..s.."\\n") end
    local current
    local function add(name,seconds)
        if not current then return end
        local v=current.stages[name]
        if not v then v={0,0} current.stages[name]=v current.order[#current.order+1]=name end
        v[1],v[2]=v[1]+seconds,v[2]+1
    end
    function probe.timed(name,fn)
        return function(...)
            local t=probe.now()
            local r=table.pack(pcall(fn,...))
            add(name,probe.now()-t)
            if current and name=="owner" and r[1] and r[2] then current.pawn=r[2] end
            if current and (name=="refresh" or name=="refreshGear") then current.pawn=(...) end
            if not r[1] then error(r[2],0) end
            return table.unpack(r,2,r.n)
        end
    end
    local told
    function probe.open()
        if not told then
            told=true
            local t=probe.now()
            for _=1,100 do probe.now() end
            say(("one clock reading costs %.1f us, clock %s"):format((probe.now()-t)*10000,probe.now==os.clock and "os.clock" or "precise"))
        end
        local outer=current
        current={stages={},order={},memory=collectgarbage("count")}
        return outer
    end
    local function describe(pawn)
        local top,c=pawn.HighestPriorityStatusEffect,pawn.StatusEffectComponent
        local form=live(top) and live(top.StatusEffectForm) and top.StatusEffectForm:GetFName():ToString() or "-"
        local rows,dead,repeated,slots,seen=0,0,0,0,{}
        if live(c) then
            rows=#c.PrimitiveData
            for i=1,rows do
                local row=c.PrimitiveData[i]
                local mesh=row[primitive]
                if live(mesh) then
                    local key=mesh:GetAddress()..":"..row[index]
                    if seen[key] then repeated=repeated+1 end
                    seen[key]=true
                    slots=slots+mesh:GetNumMaterials()
                else dead=dead+1 end
            end
        end
        return ("%s %s hero=%s rows=%d dead=%d repeated=%d slots=%d"):format(pawn:GetFName():ToString(),form,
            tostring(pawn:IsPlayerControlled()),rows,dead,repeated,slots)
    end
    function probe.close(label,ms,outer)
        local mine=current
        current=nil
        if ms>1 then
            local parts={}
            for _,name in ipairs(mine.order) do
                local v=mine.stages[name]
                parts[#parts+1]=("%s %.2fx%d"):format(name,v[1]*1000,v[2])
            end
            local ok,who=pcall(function() return live(mine.pawn) and describe(mine.pawn) or "no pawn" end)
            say(("%s %.2f ms %s memory=%+.0fK | %s"):format(label,ms,ok and who or "unread",
                collectgarbage("count")-mine.memory,table.concat(parts," ")))
        end
        current=outer
    end
    chameleon=probe.timed("chameleon",chameleon)
    find=probe.timed("find",find)
end
"""


def main(source, target):
    s = Path(source).read_text(encoding="utf-8").replace(CR, "")

    def swap(old, new):
        nonlocal s
        assert s.count(old) == 1, f"anchor found {s.count(old)} times: {old[:70]}"
        s = s.replace(old, new)

    find = "local function find(s) return StaticFindObject(s) end" + NL
    swap(find, find + RUNTIME)
    swap("""    local t=os.clock()
    local ok,err=pcall(fn,...)
    local ms=(os.clock()-t)*1000
""", """    local outer=probe.open()
    local t=probe.now()
    local ok,err=pcall(fn,...)
    local ms=(probe.now()-t)*1000
    probe.close(label,ms,outer)
""")
    swap("cost %s calls=%d total=%.0f worst=%.0f ms", "cost %s calls=%d total=%.2f worst=%.2f ms")
    for name in ("owner", "restore", "reset", "state", "repair", "refreshGear", "refresh", "followEquipment"):
        found = re.search(rf"^local function {name}\(.*?^end$", s, re.S | re.M)
        if found:
            s = s[:found.end()] + f'{NL}{name}=probe.timed("{name}",{name})' + s[found.end():]
        else:
            assert name in ("restore", "refreshGear"), f"function {name} is missing"
    Path(target).write_text(s, encoding="utf-8", newline=NL)
    print("measuring copy:", target)


if __name__ == "__main__":
    main(*sys.argv[1:3])
