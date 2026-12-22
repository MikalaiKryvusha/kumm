-- Offline check of KrinikHeroMarks.lua with the real model finder:
--   lua komp_ssr_marks.lua <Scripts folder of KrinikOblivionTweaks> [mutants] [recording.hpp of KrinikOblivionSSRFix]
-- With the word mutants it breaks the module on purpose and every broken variant has to fail.
--
-- @guard komp_ssr_marks
-- THREAT:         a part of the hero without a mark blocks the reflections, or a foreign model keeps a mark
-- PROVED-AGAINST: the variants in the table `broken` below
-- GAP:            real Unreal objects, the moment of each event, the picture. The model follows the disassembly and the
--                 blueprints read on 22 December, researches/132_instances.md of OblivionRemastered.
-- ON-REAL-PATH:   NOT YET
local folder, mutants, header = arg[1], false, nil
for i = 2, #arg do if arg[i] == "mutants" then mutants = true else header = arg[i] end end
local function read(file) local f = assert(io.open(file, "rb")) local s = f:read("a") f:close() return (s:gsub("\r\n", "\n")) end
local source, finder = read(folder .. "/KrinikHeroMarks.lua"), read(folder .. "/KrinikPlayerMeshes.lua")
local MARK = 243

local worlds = {}
local function world(text, plugin)
    local w = {hooks = {}, frames = {}, log = {}, registry = {}, walks = 0, looked = 0, plugin = plugin or "works", next = 0}
    local none = setmetatable({}, {__index = function(_, k) assert(k == "IsValid", "read of a null object: " .. tostring(k))
        return function() return false end end})
    -- An unknown name is an error, so the module cannot rely on something the game was not seen to have.
    function w.object(name, props, methods)
        w.next = w.next + 1
        local raw = {name = name, id = w.next, props = props or {}, methods = methods or {}, alive = true}
        local o
        local common = {
            IsValid = function() return raw.alive end,
            GetAddress = function() return raw.id end,
            GetFName = function() return {ToString = function() return name:match("[^.]+$") end} end,
            GetFullName = function() return "Class " .. name end}
        o = setmetatable({raw = raw}, {__index = function(_, k)
            if k == "IsValid" then return common.IsValid end
            assert(raw.alive, "dead object " .. name .. " asked for " .. tostring(k))
            local v = raw.methods[k] or common[k]
            if v ~= nil then return v end
            v = raw.props[k]
            assert(v ~= nil, "unknown " .. tostring(k) .. " of " .. name)
            return v
        end, __newindex = function(_, k) error("write of " .. tostring(k)) end})
        w.registry[name] = o
        return o
    end
    local classes = {Mesh = w.object("/Script/Engine.MeshComponent"), Part = w.object("/Script/Altar.VModularBodyPartBase")}

    function w.component(name, owner, parent, shown)
        local c
        c = w.object(owner.raw.name .. "." .. name, {CustomDepthStencilValue = 0, bRenderCustomDepth = false,
            bHiddenInGame = false, bRenderInMainPass = true, shown = shown ~= false, asset = name}, {
            IsVisible = function() return c.raw.props.shown end,
            GetOwner = function() return owner end,
            GetAttachParent = function() return c.raw.parent or none end,
            SetCustomDepthStencilValue = function(_, v) c.raw.props.CustomDepthStencilValue = v end,
            SetRenderCustomDepth = function(_, v) assert(type(v) == "boolean") c.raw.props.bRenderCustomDepth = v end})
        c.raw.parent = parent
        table.insert(owner.raw.parts, c)
        return c
    end
    function w.actor(name, props, methods)
        local a
        a = w.object(name, props, {
            GetAttachParentActor = function() return a.raw.holder or none end,
            IsA = function(_, class) return a.raw.kind == class end,
            GetComponentByClass = function() return a.raw.parts[1] or none end,
            K2_GetComponentsByClass = function() w.walks = w.walks + 1
                local list = {} for i, c in ipairs(a.raw.parts) do list[i] = {get = function() return c end} end return list end,
            GetAttachedActors = function(_, out) for _, x in ipairs(a.raw.children or {}) do
                if x.raw.alive then out[#out + 1] = {get = function() return x end} end end end})
        for k, v in pairs(methods or {}) do a.raw.methods[k] = v end
        a.raw.parts = {}
        return a
    end

    function w.pawn(name, controlled)
        local p
        local body = w.object(name .. ".StatusEffect", {MaterialSwitchIsFading = false, MaterialSwitch_EffectIsStarting = false})
        local pairing = w.object(name .. ".Pairing", {WeaponActor = none, ShieldActor = none, QuiverActor = none, TorchActor = none})
        p = w.actor(name, {WeaponsPairingComponent = pairing, StatusEffectComponent = body, HighestPriorityStatusEffect = none}, {
            IsPlayerControlled = function() return controlled end,
            GetAllVisibleMeshComponents = function() local list = {}
                for _, c in ipairs({p.raw.body}) do list[1] = {get = function() return c end} end return list end})
        p.raw.pairing, p.raw.children, p.raw.first = pairing, {}, true
        local base = w.component("CharacterMesh0", p, nil)
        p.raw.body = base
        p.raw.root = w.component("First Person Root", p, base)
        p.raw.root.raw.props.bRenderInMainPass = false
        p.raw.hands = w.component("First Person Skeletal Mesh", p, p.raw.root)
        p.raw.arrow = w.component("DrawnArrow", p, p.raw.hands, false)
        -- Only the class of the hero has this property.
        if controlled then p.raw.props.FirstPersonSkeletalMeshComponent = p.raw.hands end
        p.raw.props.kept = {}
        return p
    end
    local function wear(p, name, mesh)
        local a = w.actor(name)
        a.raw.kind, a.raw.holder = classes.Part, p
        w.component("RootSkeletalMesh", a, mesh)
        table.insert(p.raw.children, a)
        return a
    end
    local function raise(event, ...)
        local h = w.hooks[event]
        if not h then return end
        local boxed = {}
        for i, v in ipairs({...}) do boxed[i] = {get = function() return v end} end
        h(table.unpack(boxed))
    end
    local ATTACH = "/Script/Altar.VWeapon:OnAttachmentUpdate"
    local TORCH = "/Script/Altar.VPairedPawn:OnTorchVisibilityChanged"
    local DRESS = "/Script/Altar.VPairedCharacter:OnBodyPartPropertiesChanged"
    local function mesh(p) return p.raw.first and p.raw.hands or p.raw.body end
    local function hang(p, slot)
        local a = p.raw.pairing.raw.props[slot]
        if a == none or not a.raw.alive then return end
        for _, c in ipairs(a.raw.parts) do c.raw.parent = mesh(p) end
        if slot == "TorchActor" then raise(TORCH, p, a, true) else raise(ATTACH, a, mesh(p), true) end
    end
    function w.equip(p, slot, name, parts)
        local a = w.actor(name)
        a.raw.holder = p
        for i = 1, parts or 1 do w.component("Mesh" .. i, a, mesh(p)) end
        p.raw.pairing.raw.props[slot] = a
        table.insert(p.raw.children, a)
        hang(p, slot)
        return a
    end
    function w.kill(a) a.raw.alive = false w.registry[a.raw.name] = nil
        for _, c in ipairs(a.raw.parts or {}) do c.raw.alive = false w.registry[c.raw.name] = nil end end
    function w.unequip(p, slot) local a = p.raw.pairing.raw.props[slot] p.raw.pairing.raw.props[slot] = none return a end
    function w.dress(p, name, on) local a = wear(p, name, on or p.raw.hands) raise(DRESS, p, 1) return a end
    -- The native order: the view is stored, then weapon, shield, quiver and torch are hung on the other mesh.
    function w.view(p, first)
        p.raw.first = first
        p.raw.hands.raw.props.shown = first
        for _, slot in ipairs({"WeaponActor", "ShieldActor", "QuiverActor", "TorchActor"}) do hang(p, slot) end
    end
    function w.draw(p) for _, slot in ipairs({"WeaponActor", "QuiverActor"}) do hang(p, slot) end end
    function w.run() local list = w.frames w.frames = {} for _, f in ipairs(list) do f() end end

    local function all(p)
        local list = {}
        for _, c in ipairs(p.raw.parts) do list[#list + 1] = c end
        for _, a in ipairs(p.raw.children) do if a.raw.alive and a.raw.holder == p then
            for _, c in ipairs(a.raw.parts) do list[#list + 1] = c end end end
        return list
    end
    -- BPC_StatusEffect: custom depth on, the kept value read after that, written back at the end. `before` is the other
    -- order, so that the module does not depend on which of the two the game has.
    function w.effect(p, order)
        for _, c in ipairs(all(p)) do
            local kept, key = p.raw.props.kept, c.raw.name
            if order == "before" and kept[key] == nil then kept[key] = c.raw.props.bRenderCustomDepth end
            c.raw.props.bRenderCustomDepth = true
            if kept[key] == nil then kept[key] = true end
        end
        p.raw.props.HighestPriorityStatusEffect = w.object("effect" .. w.next)
        w.settle(p)
    end
    function w.finish(p)
        p.raw.props.HighestPriorityStatusEffect = none
        p.raw.props.StatusEffectComponent.raw.props.MaterialSwitchIsFading = true
        w.settle(p)
        for _, c in ipairs(all(p)) do
            local v = p.raw.props.kept[c.raw.name]
            if v ~= nil then c.raw.props.bRenderCustomDepth = v end
        end
        p.raw.props.StatusEffectComponent.raw.props.MaterialSwitchIsFading = false
        w.settle(p)
    end
    function w.settle(p) w.module(p) w.run() end

    function w.possess(p)
        local pc = w.object("controller" .. w.next, {}, {IsLocalPlayerController = function() return true end, K2_GetPawn = function() return p end})
        raise("/Script/Engine.PlayerController:ClientRestart", pc)
        w.run()
    end
    -- What the plugin sees: a model that is drawn into custom depth with the reserved value.
    function w.seen(c) local p = c.raw.props return p.bRenderCustomDepth and p.CustomDepthStencilValue == MARK end
    function w.clean(c) local p = c.raw.props return p.CustomDepthStencilValue ~= MARK end
    function w.errors() for _, line in ipairs(w.log) do if line:find(" error ", 1, true) then return line end end end

    local env
    env = setmetatable({
        print = function(s) w.log[#w.log + 1] = s end,
        package = {loadlib = function(name, fn)
            assert(name == "KrinikOblivionSSRFix.dll" and fn == "firstPersonMarks", "another plugin is asked")
            if w.plugin == "missing" then return nil, "not found", "open" end
            return function(...) if w.plugin == "works" then return ... end end
        end},
        StaticFindObject = function(n)
            if n:sub(1, 8) ~= "/Script/" then w.looked = w.looked + 1 end
            return w.registry[n] or none end,
        RegisterHook = function(n, f) assert(not w.hooks[n], "hooked twice") w.hooks[n] = f end,
        ExecuteInGameThreadAfterFrames = function(_, f) w.frames[#w.frames + 1] = f end,
        require = function(n) assert(n == "KrinikPlayerMeshes", n) return assert(load(finder, "finder", "t", env))() end}, {__index = _G})
    w.module = assert(load(text, "module", "t", env))()
    w.wear = wear
    worlds[#worlds + 1] = w
    return w
end

-- The hero of most cases: sleeves and gauntlets of the first person, clothes of the third, a bow and a quiver.
local function archer(text, plugin)
    local w = world(text, plugin)
    local h = w.pawn("Hero", true)
    w.gloves = w.wear(h, "FirstHands", h.raw.hands)
    w.sleeves = w.wear(h, "FirstUpper", h.raw.hands)
    w.boots = w.wear(h, "Boots", h.raw.body)
    w.bow, w.quiver = w.equip(h, "WeaponActor", "Bow", 1), w.equip(h, "QuiverActor", "Quiver", 7)
    w.possess(h)
    return w, h
end
local function every(list, test, what) for _, c in ipairs(list) do assert(test(c), what .. ": " .. c.raw.name) end end
-- Everything of the hero that takes part in the picture, in the first or in the third person.
local function whole(w, h)
    return {h.raw.body, h.raw.hands, h.raw.arrow, w.gloves.raw.parts[1], w.sleeves.raw.parts[1], w.boots.raw.parts[1],
        w.bow.raw.parts[1], w.quiver.raw.parts[1], w.quiver.raw.parts[7]}
end

local cases = {
    {"smoke: body, clothes, hands, bow and quiver are marked", function(t)
        local w, h = archer(t)
        every(whole(w, h), w.seen, "no mark")
        assert(w.clean(h.raw.root), "a model outside of the picture has a mark")
    end},
    {"an arrow that is nocked later has its mark already", function(t)
        local w, h = archer(t)
        h.raw.arrow.raw.props.shown = true
        assert(w.seen(h.raw.arrow))
    end},
    {"the marks stay in both views and a change of the view walks nothing", function(t)
        local w, h = archer(t)
        w.walks = 0
        for i = 1, 4 do w.view(h, i % 2 == 0) w.run() every(whole(w, h), w.seen, "no mark after change " .. i) end
        assert(w.walks == 0, "walks " .. w.walks)
    end},
    {"drawing and sheathing walk nothing", function(t)
        local w, h = archer(t)
        w.walks = 0
        for _ = 1, 5 do w.draw(h) w.run() end
        assert(w.walks == 0, "walks " .. w.walks)
    end},
    {"a sword and a shield instead of the bow, one walk for both", function(t)
        local w, h = archer(t)
        w.walks = 0 w.module(h) local one = w.walks
        w.kill(w.unequip(h, "WeaponActor"))
        w.walks = 0
        local sword, shield = w.equip(h, "WeaponActor", "Sword", 2), w.equip(h, "ShieldActor", "Shield", 1)
        w.run()
        every({sword.raw.parts[1], sword.raw.parts[2], shield.raw.parts[1]}, w.seen, "no mark")
        assert(w.walks <= one + 1, "walks " .. w.walks .. " instead of " .. one)
    end},
    {"a new weapon behind the hero is marked as well", function(t)
        local w, h = archer(t)
        w.view(h, false) w.run()
        local sword = w.equip(h, "WeaponActor", "Sword", 1) w.run()
        assert(w.seen(sword.raw.parts[1]))
    end},
    {"a dropped weapon loses its mark and is forgotten", function(t)
        local w, h = archer(t)
        local bow = w.unequip(h, "WeaponActor")
        bow.raw.holder = nil bow.raw.parts[1].raw.parent = nil
        w.equip(h, "WeaponActor", "Sword", 1) w.run()
        local c = bow.raw.parts[1]
        assert(w.clean(c) and not c.raw.props.bRenderCustomDepth, "the dropped bow keeps its mark")
        -- The outline of the item under the crosshair uses the same switch and must stay.
        c.raw.props.bRenderCustomDepth = true
        w.dress(h, "Hood") w.run()
        assert(c.raw.props.bRenderCustomDepth, "the outline of a foreign item is switched off")
    end},
    {"a weapon dropped during an effect loses its mark as well", function(t)
        local w, h = archer(t)
        w.effect(h)
        local bow = w.unequip(h, "WeaponActor")
        bow.raw.holder = nil bow.raw.parts[1].raw.parent = nil
        w.equip(h, "WeaponActor", "Sword", 1) w.run()
        assert(w.clean(bow.raw.parts[1]) and not bow.raw.parts[1].raw.props.bRenderCustomDepth)
    end},
    {"new gauntlets and a new cuirass are marked", function(t)
        local w, h = archer(t)
        w.kill(w.gloves)
        local new = w.dress(h, "Gauntlets") w.run()
        assert(w.seen(new.raw.parts[1]))
        w.view(h, false) w.run()
        local steel = w.dress(h, "Cuirass", h.raw.body) w.run()
        assert(w.seen(steel.raw.parts[1]))
    end},
    {"a torch alone is marked, the view walks nothing", function(t)
        local w = world(t)
        local h = w.pawn("Hero", true)
        w.possess(h)
        local torch = w.equip(h, "TorchActor", "Torch", 1) w.run()
        assert(w.seen(torch.raw.parts[1]), "no mark on the torch")
        w.walks = 0
        w.view(h, false) w.run() w.view(h, true) w.run()
        assert(w.seen(torch.raw.parts[1]) and w.walks == 0, "walks " .. w.walks)
    end},
    {"a guard with the same bow is never touched", function(t)
        local w = archer(t)
        local guard = w.pawn("Guard", false)
        w.walks = 0
        local bow = w.equip(guard, "WeaponActor", "GuardBow", 1)
        w.equip(guard, "TorchActor", "GuardTorch", 1) w.dress(guard, "GuardGloves") w.draw(guard) w.view(guard, false)
        assert(#w.frames == 0, "a pass is waiting for a stranger")
        w.run() w.module(guard)
        assert(w.clean(bow.raw.parts[1]) and w.clean(guard.raw.body) and w.walks == 0, "work for a stranger: " .. w.walks)
    end},
    {"an effect keeps the marks from its start to after its end, in both views", function(t)
        for _, order in ipairs({"after", "before"}) do for _, first in ipairs({true, false}) do
            local w, h = archer(t)
            w.view(h, first) w.run()
            w.effect(h, order) every(whole(w, h), w.seen, "no mark in the effect, " .. order)
            w.finish(h) every(whole(w, h), w.seen, "no mark after the effect, " .. order)
        end end
    end},
    {"an effect that knew custom depth as off does not take the marks with it", function(t)
        local w, h = archer(t)
        for _, c in ipairs(whole(w, h)) do h.raw.props.kept[c.raw.name] = false end
        w.effect(h) w.finish(h)
        every(whole(w, h), w.seen, "the end of the effect took the mark")
    end},
    {"values of the game itself come back", function(t)
        local w = world(t)
        local h = w.pawn("Hero", true)
        w.possess(h)
        local staff = w.equip(h, "WeaponActor", "Staff", 1)
        local p = staff.raw.parts[1].raw.props
        p.CustomDepthStencilValue, p.bRenderCustomDepth = 7, true
        w.run()
        assert(w.seen(staff.raw.parts[1]))
        w.unequip(h, "WeaponActor") staff.raw.holder = nil
        w.dress(h, "Hood") w.run()
        assert(p.CustomDepthStencilValue == 7 and p.bRenderCustomDepth, "not the values of the game")
    end},
    {"without the plugin nothing is hooked, walked or written", function(t)
        for _, plugin in ipairs({"missing", "idle"}) do
            local w, h = archer(t, plugin)
            w.effect(h) w.view(h, false) w.run() w.view(h, true) w.run() w.finish(h) w.possess(h)
            local n = 0 for _ in pairs(w.hooks) do n = n + 1 end
            assert(n == 1 and w.walks == 0 and w.looked == 0, plugin .. ": hooks " .. n .. " walks " .. w.walks)
            every(whole(w, h), w.clean, "marked without the plugin")
        end
    end},
    {"a loaded game brings a new hero, the old one is forgotten", function(t)
        local w, old = archer(t)
        for _, a in ipairs(old.raw.children) do w.kill(a) end
        w.kill(old)
        local h = w.pawn("Hero2", true)
        local bow = w.equip(h, "WeaponActor", "Bow2", 1)
        w.possess(h)
        assert(w.seen(h.raw.hands) and w.seen(h.raw.body) and w.seen(bow.raw.parts[1]))
        w.looked = 0 w.module(h)
        assert(w.looked == 0, "still asks for " .. w.looked .. " dead models")
    end},
    {"the hero dies between the event and the next frame, the next hero works", function(t)
        local w, old = archer(t)
        w.dress(old, "Hood")
        for _, a in ipairs(old.raw.children) do w.kill(a) end
        w.kill(old) w.run()
        local h = w.pawn("Hero2", true)
        w.possess(h)
        assert(w.seen(h.raw.hands))
    end},
    {"an error in one pass is logged and does not stop the next", function(t)
        local w, h = archer(t)
        local real = h.raw.methods.GetAllVisibleMeshComponents
        h.raw.methods.GetAllVisibleMeshComponents = function() error("game says no") end
        local hood = w.dress(h, "Hood") w.run()
        assert(w.errors(), "the error is not in the log")
        h.raw.methods.GetAllVisibleMeshComponents = real
        w.dress(h, "Cape") w.run()
        assert(w.seen(hood.raw.parts[1]), "no mark after the error")
        w.expected = true
    end},
    {"the mark is the one the plugin looks for", function(t)
        if not header then return end
        assert(read(header):match("constexpr UINT marker=(%d+);") == t:match("local MARK = (%d+)"), "two different values")
    end},
}

-- An error in the log fails a case as well, except where the case provoked it.
local function try(case, text)
    worlds = {}
    local ok, err = pcall(case[2], text)
    for _, w in ipairs(worlds) do
        if ok and not w.expected and w.errors() then ok, err = false, w.errors() end
    end
    return ok, err
end
local function check(text)
    for i, case in ipairs(cases) do
        if not try(case, text) then return i end
    end
end

local failed = 0
for _, case in ipairs(cases) do
    local ok, err = try(case, source)
    print((ok and "pass " or "FAIL ") .. case[1] .. (ok and "" or "\n     " .. tostring(err)))
    if not ok then failed = failed + 1 end
end

if mutants then
    local broken = {
        {"hidden parts are left out", "collect(pawn, false, true)", "collect(pawn, false)"},
        {"only the first person is marked", "collect(pawn, false, true)", "collect(pawn, true, true)"},
        {"custom depth is not switched on", "c:SetRenderCustomDepth(true)", ""},
        {"custom depth is not switched off", "c:SetRenderCustomDepth(false)", ""},
        {"the old value is lost", "before.stencil = c.CustomDepthStencilValue\n", "\n"},
        {"every switched-on model counts as ours", "before.ours = true\n", "\n        end\n        before.ours = true\n        do\n"},
        {"a dropped item keeps its stencil value", "if c.CustomDepthStencilValue == MARK then c:SetCustomDepthStencilValue(before.stencil) end", ""},
        {"nothing is released", "if live(c) then release(c, before) end", ""},
        {"a released model is never forgotten", "            known[key] = nil\n", ""},
        {"no event for the gear", "timed(gear, ...)", ""},
        {"no event for the torch", "timed(function() item(context:get(), torch:get()) end)", ""},
        {"no event for clothes", "timed(dressed, ...)", ""},
        {"every sheathing walks the models", "if not live(c) or c.CustomDepthStencilValue ~= MARK then queue(pawn) end", "queue(pawn)"},
        {"a new item is taken for a marked one", "if not live(c) or c.CustomDepthStencilValue ~= MARK then queue(pawn) end", "if not live(c) then queue(pawn) end"},
        {"an event of a stranger starts a pass", "not live(actor) or not pawn:IsPlayerControlled() then", "not live(actor) then"},
        {"clothes of a stranger start a pass", "if live(pawn) and pawn:IsPlayerControlled() then queue(pawn) end", "if live(pawn) then queue(pawn) end"},
        {"one pass for every item", "if waiting then return end", ""},
        {"the queue stays blocked", "        waiting = false\n", ""},
        {"works without the plugin", "return works ~= nil and works(true) == true", "return true"},
        {"an idle plugin counts as working", "works(true) == true", "true"},
        {"the call after an effect does nothing", "if armed then timed(update, pawn) end", ""},
        {"the new hero is not marked", "if live(pawn) then queue(pawn) end\n    end)", "end)"},
        {"another mark", "local MARK = 243", "local MARK = 242"},
    }
    for _, m in ipairs(broken) do
        local a, b = source:find(m[2], 1, true)
        assert(a and not source:find(m[2], b + 1, true), "the text of the variant is not unique: " .. m[1])
        local text = source:sub(1, a - 1) .. m[3] .. source:sub(b + 1)
        local case = 0
        if load(text) then case = check(text) end
        if case == 0 then print("BAD VARIANT " .. m[1]) failed = failed + 1
        elseif case then print(("caught   %s (case %d)"):format(m[1], case))
        else print("SURVIVED " .. m[1]) failed = failed + 1 end
    end
    local whole = finder
    for _, m in ipairs({{"the finder leaves the torch out", "if everything then collect(pairing.TorchActor) end", ""},
                        {"the finder leaves the clothes of the other view out", "if firstOnly or everything then", "if firstOnly then"}}) do
        local a, b = whole:find(m[2], 1, true)
        assert(a, m[1])
        finder = whole:sub(1, a - 1) .. m[3] .. whole:sub(b + 1)
        local case = check(source)
        print(case and ("caught   %s (case %d)"):format(m[1], case) or "SURVIVED " .. m[1])
        if not case then failed = failed + 1 end
    end
    finder = whole
end
print(failed == 0 and "OK" or "FAILED " .. failed)
os.exit(failed == 0)
