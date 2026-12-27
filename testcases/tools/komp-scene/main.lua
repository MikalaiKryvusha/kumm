-- Developer remote. A new process has a distinct inbox. Stale requests and
-- legacy request.txt files cannot run against a newly loaded game.
local here = assert(debug.getinfo(1, "S").source:sub(2):match("^(.*[/\\])"))
local session = ("%08x%08x"):format(os.time(), math.random(0,0x7fffffff))
local inbox = here .. "request-" .. session .. ".txt"
local busy, checked = false, false
print("[KompScene] boot " .. session .. "\n")

local function trace(id, stage)
    print("[KompScene] " .. id .. " " .. stage .. "\n")
end

local function reply(id, ok, value, started)
    local tmp = here .. id .. ".tmp"
    local out = io.open(tmp, "wb")
    if not out then trace(id, "reply-open-failed"); return end
    local status = ok and " OK " or (started and " ERROR " or " REJECTED ")
    local written = out:write(id, status, tostring(value))
    if not out:close() or not written or not os.rename(tmp, here .. id .. ".reply") then
        trace(id, "reply-publication-failed")
        return
    end
    busy = false
end

-- All callbacks share one Lua state with the action hooks. Keep the poll,
-- dispatch and reply on one thread (bugs 281 and 320). Never spin for work.
LoopInGameThreadWithDelay(350, function()
    if busy then return end
    local input = io.open(inbox, "rb")
    if not input then return end
    local request = input:read("*l") or ""
    input:close()
    if not os.remove(inbox) then return end
    local id, deadline, action, selector = request:match("^(%x+) (%d+) (%a+) (.*)$")
    if not id or #id ~= 32 then return end
    busy = true
    trace(id, "received")
    deadline = tonumber(deadline)
    if os.time() >= deadline then return reply(id, false, "expired before queue") end
    if not checked and action ~= "selftest" then return reply(id, false, "self-test required") end
    trace(id, "loading")
    local chunk, problem = loadfile(here .. "actions.lua")
    if not chunk then return reply(id, false, problem) end
    trace(id, "queueing")
    ExecuteInGameThreadAfterFrames(1, function()
        trace(id, "entered")
        if os.time() >= deadline then
            trace(id, "expired on game thread")
            reply(id, false, "expired on game thread")
            return
        end
        -- Only an explicit refusal before the handler runs is safe to retry.
        -- An unexpected error, including one in a local overlay, remains fatal.
        local rejected = false
        local ok, value = pcall(function()
            trace(id, "initializing")
            local actions = chunk()
            trace(id, "checking")
            if action == "selftest" then
                trace(id, "started")
                local system = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
                assert(system and system:IsValid() and type(actions.widgets) == "function", "remote unavailable")
                checked = true
                return "selftest " .. session
            end
            local handler = actions[action]
            local reason
            if type(handler) ~= "function" then
                reason = "Unknown scene action"
            elseif actions._check then
                reason = actions._check(action, selector)
            end
            if reason then
                rejected = true
                return reason
            end
            trace(id, "started")
            return handler(selector)
        end)
        if rejected then
            trace(id, "rejected")
            reply(id, false, value, false)
            return
        end
        trace(id, ok and "returned" or "action-error")
        local result = tostring(value or action)
        reply(id, ok, result, true)
    end)
end)
