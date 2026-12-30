-- One in-memory fade observation. Do not query or drive the world during the hold.
local function probe()
    local op,key = arg:match("^(%a+) ([0-9a-f]+)$")
    assert(op and key and #key == 32)
    local event = "/Script/Altar.VLevelChangeData:OnFadeToGameBeginEventReceived"
    if op == "arm" then
        assert(not Pair47Arrival and valid(StaticFindObject(event)))
        local row = {key=key, count=0}
        local i,j = RegisterHook(event,function()
            row.count = row.count + 1
            row.at = os.time()
        end)
        assert(i and j)
        row.i,row.j = i,j
        Pair47Arrival = row
        return "armed "..key
    end
    local row = Pair47Arrival
    assert(op=="read" and row and row.key==key and not row.closed)
    if row.count==0 then return "pending "..key end
    assert(row.count==1 and KompLastTravel and row.at>=KompLastTravel)
    local now = os.time()
    local remain = math.max(31-(now-row.at),46-(now-KompLastTravel))
    if remain>0 then return "remaining "..key.." "..remain end
    row.closed = true
    UnregisterHook(event,row.i,row.j)
    return "settled "..key
end
local ok,result = pcall(probe)
if not ok then return "arrival unavailable" end
return result
