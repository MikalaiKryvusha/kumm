-- The stand of KrinikAmulet.lua, never shipped. run.py appends it to main.lua of KrinikOblivionTweaks for one start of the game. [NOT-TESTED]
-- Writes one line for every appearance event of the hero: the number in use, the number the shirt wants, at once and 1, 3 and 10 frames later.
-- With AMULET_FIX the module runs too, its callbacks are timed by the exact clock of the engine and summed up every 500 calls.
local library = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local function precise()
    local whole, part = {}, {}
    library:GetAccurateRealTime(whole, part)
    return select(2, next(whole)) + select(2, next(part))
end
local function valid(o) return o and o:IsValid() end
local function say(s) print("[AmuletWatch] " .. s .. "\n") end

local function numbers()
    local pc = require("UEHelpers").GetPlayerController()
    local p = valid(pc) and pc.Pawn
    if not valid(p) or not valid(p.AmuletChildActorComponent) then return "no hero" end
    local a, u = p.AmuletChildActorComponent.ChildActor, p.UpperBodyChildActorComponent.ChildActor
    if not valid(a) then return "no amulet", p:GetAddress() end
    if not valid(u) then return "no shirt", p:GetAddress() end
    local anim = valid(a.RootSkeletalMeshComponent) and a.RootSkeletalMeshComponent:GetAnimInstance()
    if not valid(anim) then return "no animation", p:GetAddress() end
    return ("%.3f of %.3f%s first=%s"):format(anim.ChestSnappingAlpha, p:GetSex() == 1 and u.AmuletFemaleChestSnappingAlpha or u.AmuletChestSnappingAlpha,
        u.bShouldHideAmulet and " hidden" or "", tostring(p.bIsUsingFirstPersonMesh)), p:GetAddress()
end

local turn = 0
local function event(name)
    return function(context)
        local ok, err = pcall(function()
            local now, hero = numbers()
            local o = context:get()
            if not hero or not valid(o) then return end
            if name ~= "SwitchPOV" and o:GetAddress() ~= hero then
                local parent = o:GetAttachParentActor()
                if not valid(parent) or parent:GetAddress() ~= hero then return end
            end
            turn = turn + 1
            local id = turn
            say(("%d %s %s at once %s"):format(id, name, o:GetClass():GetFName():ToString(), now))
            for _, frames in ipairs({1, 3, 10}) do
                ExecuteInGameThreadAfterFrames(frames, function() say(("%d after %d: %s"):format(id, frames, (numbers()))) end)
            end
        end)
        if not ok then say(name .. " failed " .. tostring(err)) end
    end
end

if AMULET_FIX then
    local real, n, sum, worst, since = RegisterHook, 0, 0, 0, precise()
    RegisterHook = function(path, before, after)
        local function timed(fn)
            return fn and function(...)
                local t = precise()
                fn(...)
                local d = precise() - t
                n, sum, worst = n + 1, sum + d, math.max(worst, d)
                if n % 500 == 0 then
                    say(("cost: %d calls in %.0f s, sum %.3f ms, worst %.3f ms"):format(n, precise() - since, sum * 1000, worst * 1000))
                    n, sum, worst, since = 0, 0, 0, precise()
                end
            end
        end
        return real(path, timed(before), timed(after))
    end
    require("KrinikAmulet")
    RegisterHook = real
end
-- After the module, so its two frames have begun before the first look of this file.
for name, path in pairs({changed = "/Script/Altar.VPairedCharacter:OnBodyPartPropertiesChanged", leader = "/Script/Altar.VModularBodyPartBase:OnAttachToLeaderComponent",
    phenotype = "/Script/Altar.VModularBodyPartBase:OnAttachedToPhenotype", firstPerson = "/Script/Altar.VModularBodyPartBase:OnAttachedInFirstPerson",
    SwitchPOV = "/Script/Altar.VAltarPlayerController:SwitchPOV"}) do
    local ok, err = pcall(RegisterHook, path, function() end, event(name))
    say(name .. (ok and " watched" or " NOT watched " .. tostring(err)))
end
say(AMULET_FIX and "with the module" or "WITHOUT the module, the control")
